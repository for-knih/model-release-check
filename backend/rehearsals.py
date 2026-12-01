"""Local cutover rehearsal with an explicitly versioned schema-25 recovery app."""
import copy,json,sqlite3,subprocess,sys,os,time,hashlib
from pathlib import Path
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from pydantic import Field
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,qms_software as qms,migration_validation as mv,ivd_impact_reviews as impact
BASELINE_VERSION='reporting-baseline-0025.1'
WATERMARK='합성 데이터 · 로컬 전환 리허설 측정값'
NORMAL=['baseline_version','pre_transition_backup','candidate_schema','sql_reconciliation','candidate_api','qa_review']
class Rehearsal(Base):
    __tablename__='ivd_rehearsals'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'))
    sandbox_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_sandboxes.id'))
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rehearsals.id'),nullable=True)
    creator:Mapped[str]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Attempt(Base):
    __tablename__='ivd_rehearsal_attempts'
    id:Mapped[str]=mapped_column(primary_key=True)
    rehearsal_id:Mapped[str]=mapped_column(ForeignKey('ivd_rehearsals.id'))
    version:Mapped[int]
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rehearsal_attempts.id'),nullable=True)
    state:Mapped[str]
    transition_status:Mapped[str]
    recovery_status:Mapped[str]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('rehearsal_id','version'),)
class Step(Base):
    __tablename__='ivd_rehearsal_steps'
    id:Mapped[str]=mapped_column(primary_key=True)
    attempt_id:Mapped[str]=mapped_column(ForeignKey('ivd_rehearsal_attempts.id'))
    name:Mapped[str]
    status:Mapped[str]
    started_at:Mapped[str|None]=mapped_column(nullable=True)
    ended_at:Mapped[str|None]=mapped_column(nullable=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('attempt_id','name'),)
class Review(Base):
    __tablename__='ivd_rehearsal_reviews'
    id:Mapped[str]=mapped_column(primary_key=True)
    attempt_id:Mapped[str]=mapped_column(ForeignKey('ivd_rehearsal_attempts.id'),unique=True)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
router=APIRouter(prefix='/ivd',tags=['전환 리허설 · 실제 업무 복구'])
def hash_files(paths):return hashlib.sha256(b''.join(Path(p).read_bytes() for p in paths)).hexdigest()
def baseline_hash():return hash_files(['backend/baseline_reporting_v0025.py','scripts/probe_baseline_recovery.py'])
def candidate_hash():return hash_files(['backend/main.py','backend/security.py','backend/ivd_reporting.py','backend/qms_software.py','backend/migration_v0026.py','scripts/probe_migration_api.py'])
def orchestrator_hash():return hash_files([__file__,'backend/migration_validation.py','migrations/versions/0026_deadline_provenance.py'])
def root_for(r,a):
    sandbox=type('Scope',(),{'id':r.sandbox_id})();p=mv.safe(mv.files(sandbox)/'rehearsals'/r.id/a.id);p.mkdir(parents=True,exist_ok=True);return p
def clone(src,dst):
    mv.safe(dst)
    with mv.connect(src) as a,sqlite3.connect(dst) as b:a.backup(b)
def child_env(path,fault=False):
    env={k:v for k,v in os.environ.items() if k in ('PATH','SYSTEMROOT','WINDIR','TEMP','TMP','PYTHONPATH')};env.update(APP_ENV='test',SECURITY_MODE='enforce',PYTHONIOENCODING='utf-8',REHEARSAL_DATABASE_PATH=str(path.resolve()),DATABASE_URL='sqlite:///'+path.resolve().as_posix(),REHEARSAL_BASELINE_FAIL_EVIDENCE='1' if fault else '0');return env
class Failure(Exception):
    def __init__(self,name,result):self.name=name;self.result=result;self.detected_at=ivd.now();self.detected_monotonic=time.perf_counter();super().__init__(result.get('reason','필수 단계 실패'))
def baseline_spec(manifest,r):
    rows=[row for row in manifest['rows'] if row['deadline']['snapshot'].get('status')=='confirmed' and row['case']['evidence_ids']]
    if not rows:raise RuntimeError('기존 확정 건·증빙 연결 사례 없음')
    row=rows[0];eid=row['case']['evidence_ids'][0];e=next(e for e in row['evidence_catalog'] if e['id']==eid)
    return {'case_id':row['case_id'],'deadline_id':row['deadline_id'],'deadline_snapshot':row['deadline']['snapshot'],'evidence_id':eid,'evidence_revision':e['revision'],'product_id':r.product_id,'market':r.market}
def baseline_probe(path,spec,folder,label,fault=False):
    spec_file=folder/(label+'-spec.json');spec_file.write_text(json.dumps(spec,ensure_ascii=False),encoding='utf-8');process=subprocess.run([sys.executable,'scripts/probe_baseline_recovery.py',str(spec_file)],capture_output=True,text=True,encoding='utf-8',timeout=90,env=child_env(path,fault))
    try:data=json.loads(process.stdout)
    except json.JSONDecodeError:data={'passed':False,'reason':'기준 앱 프로세스 실행 오류'}
    return {**data,'process_exit_code':process.returncode,'database_file':path.name,'database_sha256':mv.digest_file(path)}
def steps(s,id):return list(s.scalars(select(Step).where(Step.attempt_id==id)))
def step_result(id,name):
    with Session() as s:
        row=s.scalar(select(Step).where(Step.attempt_id==id,Step.name==name));return copy.deepcopy(row.snapshot)
def stage(id,name,action):
    with Session() as s:
        row=s.scalar(select(Step).where(Step.attempt_id==id,Step.name==name))
        if row and row.status=='failed':raise Failure(name,copy.deepcopy(row.snapshot))
        if row and row.status=='passed':return copy.deepcopy(row.snapshot)
        row=Step(id=ivd.uid(),attempt_id=id,name=name,status='running',started_at=ivd.now(),ended_at=None,snapshot={});s.add(row);security.audit(s,'rehearsal_step_started',row.id);s.commit();sid=row.id
    start=time.perf_counter();failure=None
    try:
        result=action()
        if not result.get('passed',True):raise Failure(name,result)
    except Failure as exc:failure=exc;result=exc.result
    except Exception as exc:failure=Failure(name,{'passed':False,'reason':type(exc).__name__});result=failure.result
    with Session() as s:
        row=ivd.get(s,Step,sid);row.status='failed' if failure else 'passed';row.ended_at=ivd.now();row.snapshot={**result,'elapsed_seconds':time.perf_counter()-start,'watermark':WATERMARK};security.audit(s,'rehearsal_step_'+row.status,row.id);s.commit()
    if failure:raise failure
    return result

def display(a):
    if a.transition_status=='failed':return '전환 실패 · 복구 완료' if a.recovery_status=='complete' else '전환 실패 · 업무 복구 실패' if a.recovery_status=='failed' else '전환 실패 · 복구 진행/미완료'
    return 'QA 승인 완료' if a.state=='approved' else '필수 검증 통과 · QA 검토 대기' if a.transition_status=='passed' else '리허설 실행 중' if a.state=='running' else '실행 대기'
def detail(s,a):
    r=ivd.get(s,Rehearsal,a.rehearsal_id);return {**qa.serialized(a),'display_status':display(a),'rehearsal':qa.serialized(r),'steps':[qa.serialized(row) for row in steps(s,a.id)],'qa_review':qa.serialized(s.scalar(select(Review).where(Review.attempt_id==a.id))) if s.scalar(select(Review.id).where(Review.attempt_id==a.id)) else None,'watermark':WATERMARK}
class RunInput(ivd.Actor):
    sandbox_id:str
    baseline_app_version:Literal['reporting-baseline-0025.1']=BASELINE_VERSION
    candidate_app_version:str=Field(min_length=1,max_length=100)
    previous_schema:Literal['0025']='0025'
    candidate_schema:Literal['0026']='0026'
    migration_revision:Literal['0026']='0026'
    fault:Literal['none','missing_evidence','restored_evidence_api_outage']='none'
    parent_id:str|None=None
    reason:str=Field(min_length=1)
@router.post('/rehearsals',status_code=201)
def register(body:RunInput,idempotency_key:str=Header(min_length=1)):
    user=security.principal.get()
    if not user:raise HTTPException(401,'인증 필요')
    security.permission(user,'author');spec={**body.model_dump(),'creator':user.id};digest=qms.fingerprint(spec)
    with Session() as s:
        impact.guard(s);old=s.scalar(select(Rehearsal).where(Rehearsal.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'리허설 등록 키 충돌')
            return qa.serialized(old)
        sandbox=ivd.get(s,mv.Sandbox,body.sandbox_id)
        if body.parent_id:
            parent=ivd.get(s,Rehearsal,body.parent_id)
            if parent.sandbox_id!=sandbox.id:raise HTTPException(422,'같은 기준 데이터의 새 후보로 연결하세요')
        source=mv.files(sandbox)/'source.db';manifest=mv.manifest(source,sandbox.product_id,sandbox.market)
        if manifest['schema_version']!='0025':raise HTTPException(409,'기준 스키마 0025 합성 DB 필요')
        r=Rehearsal(id=ivd.uid(),product_id=sandbox.product_id,market=sandbox.market,change_id=sandbox.change_id,sandbox_id=sandbox.id,parent_id=body.parent_id,creator=user.id,request_key=idempotency_key,request_hash=digest,snapshot={**spec,'baseline_code_sha256':baseline_hash(),'candidate_code_sha256':candidate_hash(),'orchestrator_sha256':orchestrator_hash(),'source_sha256':mv.digest_file(source),'code_commit':qms.provenance()['commit_sha'],'baseline_scope':'0025 호환 보고·증빙 기준 앱; 전체 과거 PMS 빌드 아님','watermark':WATERMARK},created_at=ivd.now());s.add(r);security.audit(s,'rehearsal_registered',r.id);s.commit();return qa.serialized(r)
class AttemptInput(ivd.Actor):reason:str=Field(min_length=1)
@router.post('/rehearsals/{id}/attempts',status_code=201)
def new_attempt(id:str,body:AttemptInput,idempotency_key:str=Header(min_length=1)):
    with Session() as s:
        impact.guard(s);r=ivd.get(s,Rehearsal,id);digest=qms.fingerprint({'run_id':id,**body.model_dump(),'actor':security.actor()});old=s.scalar(select(Attempt).where(Attempt.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'시도 키 충돌')
            return detail(s,old)
        previous=s.scalar(select(Attempt).where(Attempt.rehearsal_id==id).order_by(Attempt.version.desc()).limit(1))
        if previous and previous.state=='running':raise HTTPException(409,'기존 시도 실행 중')
        if previous and previous.transition_status=='passed':raise HTTPException(409,'통과한 버전 변경은 새 리허설로 등록하세요')
        row=Attempt(id=ivd.uid(),rehearsal_id=id,version=previous.version+1 if previous else 1,parent_id=previous.id if previous else None,state='queued',transition_status='pending',recovery_status='not_started',request_key=idempotency_key,request_hash=digest,snapshot={'reason':body.reason,'retry_from':previous.snapshot.get('failed_stage') if previous else None,'retry_strategy':'새 격리 DB에서 기준 확인·백업을 다시 수행한 뒤 실패 단계 재실행','watermark':WATERMARK},created_at=ivd.now());s.add(row);security.audit(s,'rehearsal_attempt_created',row.id);s.commit();return detail(s,row)
class ExecuteInput(ivd.Actor):reason:str=Field(min_length=1)
@router.post('/rehearsal-attempts/{id}/execute')
def execute(id:str,body:ExecuteInput):
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Attempt,id);r=ivd.get(s,Rehearsal,a.rehearsal_id)
        if a.state!='queued':return detail(s,a)
        if r.snapshot['baseline_code_sha256']!=baseline_hash() or r.snapshot['candidate_code_sha256']!=candidate_hash() or r.snapshot['orchestrator_sha256']!=orchestrator_hash():raise HTTPException(409,'앱/검증 코드 변경: 새 버전 리허설 필요')
        a.state='running';a.transition_status='running';a.snapshot={**a.snapshot,'started_at':ivd.now()};s.commit();frozen=copy.deepcopy(r.snapshot);source=mv.files(type('Scope',(),{'id':r.sandbox_id})())/'source.db';folder=root_for(r,a);run_obj=r;attempt_id=a.id
    original=None;spec=None;backup=folder/'pre-transition-backup.db';candidate=folder/'failed-or-candidate.db';baseline_copy=folder/'baseline-check.db';restored=folder/'restored-baseline.db'
    def baseline_check():
        nonlocal original,spec
        original=mv.manifest(source,r.product_id,r.market);spec=baseline_spec(original,r)
        if mv.digest_file(source)!=frozen['source_sha256']:return {'passed':False,'reason':'기준 DB 변경'}
        clone(source,baseline_copy);data=baseline_probe(baseline_copy,spec,folder,'baseline-check');return {'passed':data['passed'],'app_version':BASELINE_VERSION,'schema_version':'0025','business_api':data,'baseline_source_sha256':baseline_hash()}
    def backup_action():
        clone(source,backup);copy_manifest=mv.manifest(backup,r.product_id,r.market);diff=mv.differences(original,copy_manifest,historical_projection=False);return {'passed':not diff['mismatches'],'backup_file':backup.name,'backup_sha256':mv.digest_file(backup),'manifest':copy_manifest,'sql':diff,'schema_version':copy_manifest['schema_version']}
    def candidate_action():
        clone(backup,candidate);mv.upgrade_target(candidate)
        if frozen['fault'] in ('missing_evidence','restored_evidence_api_outage'):
            with sqlite3.connect(candidate) as c:c.execute('update ivd_reporting_cases set evidence_ids=? where id=?',('[]',spec['case_id']));c.commit()
        return {'passed':True,'candidate_file':candidate.name,'schema_version':mv.manifest(candidate,r.product_id,r.market)['schema_version'],'candidate_app_version':frozen['candidate_app_version'],'synthetic_fault':frozen['fault']}
    def sql_action():
        after=mv.manifest(candidate,r.product_id,r.market);diff=mv.differences(original,after);return {'passed':not diff['mismatches'] and after['schema_version']=='0026','before':original,'after':after,'comparison':diff,'reason':'전환 후 SQL 대사 불일치' if diff['mismatches'] else None}
    def api_action():
        data=mv.probe(type('Scope',(),{'id':r.sandbox_id,'product_id':r.product_id,'market':r.market})(),candidate,attempt_id);return {'passed':data.get('passed',False),'business_api':data}
    try:
        stage(id,'baseline_version',baseline_check);stage(id,'pre_transition_backup',backup_action);stage(id,'candidate_schema',candidate_action);stage(id,'sql_reconciliation',sql_action);stage(id,'candidate_api',api_action)
        with Session() as s:
            row=ivd.get(s,Attempt,id);row.state='awaiting_qa';row.transition_status='passed';row.recovery_status='not_needed';row.snapshot={**row.snapshot,'finished_at':ivd.now(),'candidate_database':candidate.name};s.add(Step(id=ivd.uid(),attempt_id=id,name='qa_review',status='pending',started_at=None,ended_at=None,snapshot={'reason':'별도 QA 결정 대기'}));security.audit(s,'rehearsal_candidate_checks_passed',id);s.commit();return detail(s,row)
    except Failure as failure:
        with Session() as s:
            row=ivd.get(s,Attempt,id);row.transition_status='failed';row.recovery_status='running';row.snapshot={**row.snapshot,'failed_stage':failure.name,'failure_detected_at':failure.detected_at,'failure_reason':str(failure),'candidate_database':candidate.name,'retry_from':failure.name};existing={x.name for x in steps(s,id)}
            for name in NORMAL:
                if name not in existing:s.add(Step(id=ivd.uid(),attempt_id=id,name=name,status='blocked',started_at=None,ended_at=ivd.now(),snapshot={'reason':'앞 필수 단계 실패: '+failure.name}))
            s.commit()
        try:
            def restore_action():
                proof=step_result(id,'pre_transition_backup')
                if not backup.exists() or proof.get('backup_sha256')!=mv.digest_file(backup):return {'passed':False,'reason':'유효한 전환 직전 백업 없음'}
                clone(backup,restored);return {'passed':True,'actually_restored':True,'restored_file':restored.name,'restored_sha256_before_business':mv.digest_file(restored),'schema_version':mv.manifest(restored,r.product_id,r.market)['schema_version']}
            stage(id,'restore_database',restore_action)
            def restore_sql():
                actual=mv.manifest(restored,r.product_id,r.market);diff=mv.differences(original,actual,historical_projection=False);return {'passed':not diff['mismatches'] and actual['schema_version']=='0025','comparison':diff,'actual':actual}
            stage(id,'restore_sql',restore_sql)
            def recovery_business():
                data=baseline_probe(restored,spec,folder,'recovered-business',frozen['fault']=='restored_evidence_api_outage');return {'passed':data['passed'],'business_api':data,'restored_sha256_after_business':mv.digest_file(restored)}
            stage(id,'baseline_business_api',recovery_business)
            with Session() as s:
                row=ivd.get(s,Attempt,id);row.state='failed';row.recovery_status='complete';row.snapshot={**row.snapshot,'business_recovery_completed_at':ivd.now(),'local_recovery_elapsed_seconds':time.perf_counter()-failure.detected_monotonic,'measurement_label':WATERMARK,'finished_at':ivd.now()};security.audit(s,'rehearsal_business_recovery_completed',id);s.commit();return detail(s,row)
        except Failure as recovery_failure:
            with Session() as s:
                row=ivd.get(s,Attempt,id);row.state='failed';row.recovery_status='failed';row.snapshot={**row.snapshot,'business_recovery_failed_at':ivd.now(),'recovery_failure_stage':recovery_failure.name,'recovery_failure_reason':str(recovery_failure),'elapsed_until_recovery_failure_seconds':time.perf_counter()-failure.detected_monotonic,'local_recovery_elapsed_seconds':None,'measurement_label':WATERMARK,'finished_at':ivd.now()};existing={x.name for x in steps(s,id)}
                for name in ('restore_database','restore_sql','baseline_business_api'):
                    if name not in existing:s.add(Step(id=ivd.uid(),attempt_id=id,name=name,status='blocked',started_at=None,ended_at=ivd.now(),snapshot={'reason':'필수 복구 단계 실패: '+recovery_failure.name}))
                security.audit(s,'rehearsal_business_recovery_failed',id);s.commit();return detail(s,row)
class DecisionInput(ivd.Actor):
    choice:Literal['approve','hold']
    reason:str=Field(min_length=1)
    acknowledged_ids:list[str]=Field(default_factory=list)
@router.post('/rehearsal-attempts/{id}/decisions',status_code=201)
def decision(id:str,body:DecisionInput,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);digest=qms.fingerprint({'attempt_id':id,**body.model_dump(),'reviewer':who})
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Attempt,id);r=ivd.get(s,Rehearsal,a.rehearsal_id)
        if who==r.creator:raise HTTPException(403,'리허설 작성자의 자기 승인 거부')
        old=s.scalar(select(Review).where(Review.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'QA 결정 키 충돌')
            return qa.serialized(old)
        if s.scalar(select(Review.id).where(Review.attempt_id==id)):raise HTTPException(409,'이 시도의 최종 QA 결정은 보존됩니다. 새 시도로 재검토하세요')
        if a.state in ('queued','running'):raise HTTPException(409,'필수 단계 종료 후 검토하세요')
        data=detail(s,a);blockers=[]
        if body.choice=='approve':
            if a.transition_status!='passed':blockers.append({'reason':'실패한 전환은 복구 성공으로 승인할 수 없습니다. 새 실행의 통과 증빙 필요','stage':a.snapshot.get('failed_stage')})
            if any(x.status!='passed' for x in steps(s,id) if x.name in NORMAL[:-1]):blockers.append({'reason':'필수 전환 단계 미통과'})
            if r.snapshot['candidate_code_sha256']!=candidate_hash() or r.snapshot['orchestrator_sha256']!=orchestrator_hash():blockers.append({'reason':'검토 이후 앱/검증 코드 변경'})
            root=root_for(r,a);sql=step_result(id,'sql_reconciliation')
            if a.transition_status=='passed' and mv.manifest(root/'failed-or-candidate.db',r.product_id,r.market)!=sql.get('after'):blockers.append({'reason':'SQL 대사 이후 후보 DB 변경'})
            required={x['target_id'] for x in sql.get('comparison',{}).get('classifications',[]) if x['category']=='확인 필요'}
            if set(body.acknowledged_ids)!=required:blockers.append({'reason':'과거 근거 확인 필요 기록의 ID별 검토 필요','ids':sorted(required)})
        if blockers:raise HTTPException(409,{'message':'전환 QA 승인 제한','blockers':blockers})
        row=Review(id=ivd.uid(),attempt_id=id,request_key=idempotency_key,request_hash=digest,snapshot={**body.model_dump(),'reviewer':who,'decided_at':ivd.now(),'attempt':copy.deepcopy(data),'watermark':WATERMARK});s.add(row)
        if body.choice=='approve':
            a.state='approved';qa_step=s.scalar(select(Step).where(Step.attempt_id==id,Step.name=='qa_review'));qa_step.status='passed';qa_step.started_at=ivd.now();qa_step.ended_at=ivd.now();qa_step.snapshot={'review_id':row.id,'reviewer':who,'reason':body.reason}
        security.audit(s,'rehearsal_qa_'+body.choice,id);s.commit();return qa.serialized(row)
@router.get('/rehearsals')
def listing():
    with Session() as s:return [{**qa.serialized(r),'attempts':[detail(s,a) for a in s.scalars(select(Attempt).where(Attempt.rehearsal_id==r.id).order_by(Attempt.version))]} for r in s.scalars(select(Rehearsal))]
@router.get('/rehearsal-attempts/{id}')
def get(id:str):
    with Session() as s:return detail(s,ivd.get(s,Attempt,id))
@router.get('/rehearsal-attempts/{id}/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=detail(s,ivd.get(s,Attempt,id))
    return qa.export(data,format,'전환 리허설·업무 복구 · '+WATERMARK)
@router.get('/rehearsal-reviews/{id}/export')
def frozen_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=copy.deepcopy(ivd.get(s,Review,id).snapshot)
    return qa.export(data,format,'전환 리허설 QA 고정 증빙 · '+WATERMARK)
