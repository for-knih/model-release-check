"""Local synthetic migration sandboxes, row reconciliation and actual recovery proof."""
import copy,json,hashlib,sqlite3,subprocess,sys,os
from pathlib import Path
from uuid import uuid4
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from pydantic import Field
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,event
from sqlalchemy.orm import Mapped,mapped_column,Session as ORMSession
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,ivd_impact_reviews as impact,qms_software as qms
from . import migration_v0026 as frozen
from .ivd_reporting_models import ReportingDeadline,ReportingCase,ReportingRule,ReportingBasis
from .ivd_models import Evidence
ROOT=Path('reports/migration-sandboxes').resolve()
WATERMARK='가상 제품 · 데이터 전환 검증 예시'
class DeadlineProvenance(Base):
    __tablename__='ivd_deadline_provenance'
    id:Mapped[str]=mapped_column(primary_key=True)
    deadline_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_deadlines.id'),unique=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    rule_revision_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_rules.id'),nullable=True)
    basis_revision_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_bases.id'),nullable=True)
    evidence_revisions:Mapped[list]=mapped_column(JSON)
    review_status:Mapped[str]
    reason:Mapped[str]
    source_revision:Mapped[str]
class Sandbox(Base):
    __tablename__='ivd_migration_sandboxes'
    id:Mapped[str]=mapped_column(primary_key=True)
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'))
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    creator:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
class Inspection(Base):
    __tablename__='ivd_migration_inspections'
    id:Mapped[str]=mapped_column(primary_key=True)
    sandbox_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_sandboxes.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Reconciliation(Base):
    __tablename__='ivd_migration_reconciliations'
    id:Mapped[str]=mapped_column(primary_key=True)
    sandbox_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_sandboxes.id'))
    inspection_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_inspections.id'))
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Recovery(Base):
    __tablename__='ivd_migration_recoveries'
    id:Mapped[str]=mapped_column(primary_key=True)
    sandbox_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_sandboxes.id'))
    reconciliation_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_reconciliations.id'))
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class TransitionDecision(Base):
    __tablename__='ivd_migration_decisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    sandbox_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_sandboxes.id'))
    reconciliation_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_reconciliations.id'))
    recovery_id:Mapped[str]=mapped_column(ForeignKey('ivd_migration_recoveries.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
router=APIRouter(prefix='/ivd',tags=['데이터 전환 사전 검증·SQL 대사·복구'])
def safe(p):
    path=p.resolve()
    if not path.is_relative_to(ROOT):raise HTTPException(403,'등록된 합성 테스트 저장소 밖 접근 거부')
    return path
def digest_file(p):return hashlib.sha256(safe(p).read_bytes()).hexdigest()
def code_hash():return hashlib.sha256(Path(__file__).read_bytes()+Path(frozen.__file__).read_bytes()+Path('migrations/versions/0026_deadline_provenance.py').read_bytes()+Path('scripts/probe_migration_api.py').read_bytes()).hexdigest()
def files(a):
    try:key=str(uuid4()) if a is None else str(__import__('uuid').UUID(a.id))
    except ValueError:raise HTTPException(422,'허용된 샌드박스 ID 필요')
    root=(ROOT/key).resolve()
    if not root.is_relative_to(ROOT):raise HTTPException(403,'테스트 저장소 밖 접근 거부')
    return root
def connect(p):
    c=sqlite3.connect(safe(p).as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('PRAGMA query_only=ON');return c
def load(c,table,where='',args=()):return [dict(r) for r in c.execute('SELECT * FROM '+table+(' WHERE '+where if where else '')+' ORDER BY id',args)]
def decode(v):
    if isinstance(v,str):
        try:return json.loads(v)
        except json.JSONDecodeError:return v
    return v

def manifest(path,pid,market):
    with connect(path) as c:
        if c.execute('SELECT count(*) FROM ivd_products WHERE fictional=0').fetchone()[0]:raise HTTPException(409,'합성 제품만 있는 별도 테스트 DB 필요')
        head=c.execute('SELECT version_num FROM alembic_version').fetchone()[0];case_rows=load(c,'ivd_reporting_cases','product_id=? AND market=?',(pid,market));cases={r['id']:r for r in case_rows};deadlines=load(c,'ivd_reporting_deadlines');rules={r['id']:r for r in load(c,'ivd_reporting_rules')};bases={r['id']:r for r in load(c,'ivd_reporting_bases')};evidence={r['id']:r for r in load(c,'ivd_evidence')};decisions=load(c,'ivd_reporting_decisions');reports=load(c,'ivd_internal_reports');submissions=load(c,'ivd_reporting_submissions');has_prov=c.execute("SELECT count(*) FROM sqlite_master WHERE type='table' AND name='ivd_deadline_provenance'").fetchone()[0];prov={r['deadline_id']:r for r in load(c,'ivd_deadline_provenance')} if has_prov else {};rows=[];broken=[]
        sources={kind:{r['id']:r for r in load(c,table)} for kind,table in [('complaint','ivd_complaints'),('signal','ivd_quality_signals'),('recall','ivd_recalls')]}
        known_dec={r['id']:r for r in decisions};known_reports={r['id']:r for r in reports};known_dead={r['id']:r for r in deadlines}
        def broken_ref(target,field,ref,collection,case_id=None):
            row=collection.get(ref)
            if ref is not None and (not row or case_id and row.get('case_id')!=case_id):broken.append({'target_id':target,'field':field,'reference_id':ref,'reason':'끊어졌거나 다른 건의 승인·근거 참조'})
        settings=load(c,'ivd_sw_settings','product_id=? AND market=?',(pid,market));setting_ids={x['id'] for x in settings};apps=[x for x in load(c,'ivd_sw_applications') if x['setting_id'] in setting_ids];change_ids={x['change_id'] for x in apps};software_changes=[x for x in load(c,'ivd_sw_changes') if x['id'] in change_ids and x['product_id']==pid and x['market']==market];software_decisions=[x for x in load(c,'ivd_sw_decisions') if x['change_id'] in change_ids];run_ids={x['run_id'] for x in software_decisions};software_runs=[x for x in load(c,'ivd_sw_validation_runs') if x['id'] in run_ids];dec_map={x['id']:x for x in software_decisions};run_map={x['id']:x for x in software_runs}
        for app in apps:broken_ref(app['id'],'software_decision_id',app['decision_id'],dec_map)
        for dec in software_decisions:
            broken_ref(dec['id'],'software_run_id',dec['run_id'],run_map)
            if dec['run_id'] in run_map and run_map[dec['run_id']]['change_id']!=dec['change_id']:broken.append({'target_id':dec['id'],'field':'software_run_id','reference_id':dec['run_id'],'reason':'다른 후보의 검증 실행 참조'})
        software_links={'settings':settings,'changes':software_changes,'applications':apps,'decisions':software_decisions,'runs':software_runs}
        for values in software_links.values():
            for value in values:
                if 'snapshot' in value:value['snapshot']=decode(value['snapshot'])
        for d in deadlines:
            case=cases.get(d['case_id'])
            if not case:continue
            d=copy.deepcopy(d);d['snapshot']=decode(d['snapshot']);case=copy.deepcopy(case);case['source_snapshot']=decode(case['source_snapshot']);case['evidence_ids']=decode(case['evidence_ids']);related_d=[r for r in decisions if r['case_id']==case['id']];related_r=[r for r in reports if r['case_id']==case['id']];related_s=[r for r in submissions if r['case_id']==case['id']]
            for row in related_d+related_r+related_s:
                if 'snapshot' in row:row['snapshot']=decode(row['snapshot'])
                if 'internal_review' in row:row['internal_review']=decode(row['internal_review'])
            broken_ref(d['id'],'rule_id',d['rule_id'],rules)
            broken_ref(case['id'],'source_id',case['source_id'],sources.get(case['source_kind'],{}))
            broken_ref(d['id'],'calculation_decision_id',d['snapshot'].get('calculation_decision_id'),known_dec,case['id'])
            for eid in case['evidence_ids']:
                broken_ref(case['id'],'evidence_ids',eid,evidence)
                if eid in evidence and evidence[eid]['product_id']!=pid:broken.append({'target_id':case['id'],'field':'evidence_ids','reference_id':eid,'reason':'다른 제품의 증빙 참조'})
            for ref in d['snapshot'].get('calculation_evidence_refs',[]):
                broken_ref(d['id'],'calculation_evidence_refs',ref.get('id'),evidence)
                e=evidence.get(ref.get('id'))
                if e and (e['product_id']!=pid or e['revision']!=ref.get('revision')):broken.append({'target_id':d['id'],'field':'evidence_revision','reference_id':e['id'],'reason':'증빙 제품·개정본 불일치'})
            for r in related_d:
                broken_ref(r['id'],'basis_id',r['basis_id'],bases)
                if r['basis_id'] in bases and bases[r['basis_id']]['market']!=market:broken.append({'target_id':r['id'],'field':'basis_id','reference_id':r['basis_id'],'reason':'다른 시장의 검토 근거 참조'})
            for r in related_r:
                broken_ref(r['id'],'decision_id',r['decision_id'],known_dec,case['id']);broken_ref(r['id'],'deadline_id',r['deadline_id'],known_dead,case['id'])
            for r in related_s:broken_ref(r['id'],'report_id',r['report_id'],known_reports,case['id'])
            p=copy.deepcopy(prov.get(d['id']))
            if p:
                p['evidence_revisions']=decode(p['evidence_revisions']);broken_ref(p['id'],'rule_revision_id',p['rule_revision_id'],rules);broken_ref(p['id'],'basis_revision_id',p['basis_revision_id'],bases)
            expected=frozen.derive(d,case,rules,bases,evidence)
            ref_ids=set(case['evidence_ids'])|{ref.get('id') for ref in d['snapshot'].get('calculation_evidence_refs',[])}
            evidence_catalog=[copy.deepcopy(evidence[eid]) if eid in evidence and evidence[eid]['product_id']==pid else {'id':eid,'missing_or_invalid_scope':True} for eid in sorted(ref_ids)]
            rule_catalog=copy.deepcopy(rules.get(d['rule_id']))
            if rule_catalog:rule_catalog['snapshot']=decode(rule_catalog['snapshot'])
            rows.append({'evidence_catalog':evidence_catalog,'rule_catalog':rule_catalog,'deadline_id':d['id'],'case_id':case['id'],'market':market,'deadline':d,'case':case,'decisions':copy.deepcopy(related_d),'reports':copy.deepcopy(related_r),'submissions':copy.deepcopy(related_s),'expected_provenance':expected,'provenance':p})
        return {'software_links':software_links,'schema_version':head,'rows':sorted(rows,key=lambda r:r['deadline_id']),'market_counts':{market:len(rows)},'case_ids':sorted(cases),'case_count':len(cases),'deadline_count':len(rows),'confirmed_count':sum(r['deadline']['snapshot'].get('status')=='confirmed' for r in rows),'broken_references':broken,'watermark':WATERMARK}

def differences(expected,actual,historical_projection=True):
    out=[]
    def walk(a,b,path,target):
        if type(a)!=type(b):out.append({'target_id':target,'field':path,'expected':a,'actual':b});return
        if isinstance(a,dict):
            for k in sorted(set(a)|set(b)):
                if k not in a or k not in b:out.append({'target_id':target,'field':path+'.'+k,'expected':a.get(k),'actual':b.get(k)})
                else:walk(a[k],b[k],path+'.'+k,target)
        elif isinstance(a,list):
            if a!=b:out.append({'target_id':target,'field':path,'expected':a,'actual':b})
        elif a!=b:out.append({'target_id':target,'field':path,'expected':a,'actual':b})
    walk(expected.get('software_links',{}),actual.get('software_links',{}),'software_approval_references','software-scope')
    before={r['deadline_id']:r for r in expected['rows']};after={r['deadline_id']:r for r in actual['rows']};classified=[]
    for id in sorted(set(before)|set(after)):
        start=len(out);a=before.get(id);b=after.get(id)
        if not a or not b:out.append({'target_id':id,'field':'record','expected':'존재' if a else None,'actual':'존재' if b else None})
        else:
            for field in ('deadline','case','decisions','reports','submissions','evidence_catalog','rule_catalog'):walk(a[field],b[field],field,id)
            if historical_projection:
                walk(a['expected_provenance'],b['provenance'],'provenance',id)
                walk(b['expected_provenance'],b['provenance'],'current_reference_validation',id)
        state='불일치' if len(out)>start else '보존' if not historical_projection else '확인 필요' if a['expected_provenance']['review_status']=='review_needed' else '보존' if a['provenance']==b['provenance'] else '예상된 변경'
        classified.append({'target_id':id,'case_id':a['case_id'] if a else b['case_id'],'category':state,'reason':a['expected_provenance']['reason'] if a else '사전 목록에 없던 기록'})
    for cid in sorted(set(expected.get('case_ids',[]))^set(actual.get('case_ids',[]))):out.append({'target_id':cid,'field':'case_record','expected':'존재' if cid in expected['case_ids'] else None,'actual':'존재' if cid in actual['case_ids'] else None})
    for r in actual['broken_references']:out.append({'target_id':r['target_id'],'field':r['field'],'expected':'유효한 동일 건·범위의 참조','actual':r.get('reference_id'),'reason':r['reason']})
    return {'classifications':classified,'mismatches':out,'counts':{k:sum(r['category']==k for r in classified) for k in ('보존','예상된 변경','확인 필요','불일치')},'mismatch_count':len(out)}
class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
def last(s,cls,id):return s.scalar(select(cls).where(cls.sandbox_id==id).order_by(cls.created_at.desc()).limit(1))
@router.post('/migration-sandboxes/{id}/preflight',status_code=201)
def preflight(id:str,body:Reason):
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Sandbox,id);path=files(a)/'source.db';before=digest_file(path);data=manifest(path,a.product_id,a.market);after=digest_file(path)
        if before!=after:raise HTTPException(409,'사전 점검 중 원본 변경')
        snap={'manifest':data,'source_sha256':before,'source_unchanged':before==after,'planned_reference_count':len(data['rows']),'review_needed_ids':[r['deadline_id'] for r in data['rows'] if r['expected_provenance']['review_status']=='review_needed'],'code_commit':qms.provenance()['commit_sha'],'validation_code_sha256':code_hash(),'migration_revision':'0026','reason':body.reason,'reviewer':security.actor() or body.reviewer};old=last(s,Inspection,id)
        if old and old.snapshot==snap:return qa.serialized(old)
        row=Inspection(id=ivd.uid(),sandbox_id=id,snapshot=snap,created_at=ivd.now());s.add(row);security.audit(s,'migration_preflight',id);s.commit();return qa.serialized(row)

def upgrade_target(path):
    from alembic.config import Config
    from alembic import command
    from sqlalchemy import create_engine
    engine=create_engine('sqlite:///'+safe(path).as_posix());cfg=Config('alembic.ini')
    try:
        with engine.begin() as conn:cfg.attributes['connection']=conn;command.upgrade(cfg,'0026')
    finally:engine.dispose()
@router.post('/migration-sandboxes/{id}/migrate')
def migrate(id:str,body:Reason):
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Sandbox,id);inspection=last(s,Inspection,id)
        if not inspection:raise HTTPException(409,'읽기 전용 사전 점검부터 실행하세요')
        root=files(a);source=root/'source.db';target=root/'target.db'
        if digest_file(source)!=inspection.snapshot['source_sha256']:raise HTTPException(409,'사전 점검 이후 원본 변경: 다시 점검하세요')
        if not target.exists():
            with connect(source) as before,sqlite3.connect(target) as after:before.backup(after)
        upgrade_target(target);security.audit(s,'migration_applied_test_db',id);s.commit();return {'sandbox_id':id,'target_schema':manifest(target,a.product_id,a.market)['schema_version'],'migration_revision':'0026','scope':'합성 로컬 테스트 DB만'}

def probe(a,target,run_id):
    root=files(a);path=root/('probe-'+run_id+'.db')
    with connect(target) as src,sqlite3.connect(path) as dest:src.backup(dest)
    env={k:v for k,v in os.environ.items() if k in ('PATH','SYSTEMROOT','WINDIR','TEMP','TMP','PYTHONPATH')};env.update(APP_ENV='test',SECURITY_MODE='enforce',DATABASE_URL='sqlite:///'+path.resolve().as_posix(),PYTHONIOENCODING='utf-8')
    result=subprocess.run([sys.executable,'scripts/probe_migration_api.py',str(path),a.product_id,a.market],capture_output=True,text=True,encoding='utf-8',timeout=90,env=env)
    try:data=json.loads(result.stdout)
    except json.JSONDecodeError:data={'passed':False,'reason':'API 검증 프로세스 실행 오류'}
    return {**data,'process_exit_code':result.returncode,'database_file':path.name,'database_sha256':digest_file(path)}
@router.post('/migration-sandboxes/{id}/reconcile',status_code=201)
def reconcile(id:str,body:Reason):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Sandbox,id);before=last(s,Inspection,id)
        if not before or not (files(a)/'target.db').exists():raise HTTPException(409,'사전 점검·테스트 DB 전환 필요')
        actual=manifest(files(a)/'target.db',a.product_id,a.market);diff=differences(before.snapshot['manifest'],actual);signature=qms.fingerprint({'sandbox_id':id,'inspection_id':before.id,'actual':actual,'code':code_hash()});old=s.scalar(select(Reconciliation).where(Reconciliation.signature==signature))
        if old:return qa.serialized(old)
        rid=ivd.uid();api=probe(a,files(a)/'target.db',rid);row=Reconciliation(id=rid,sandbox_id=id,inspection_id=before.id,signature=signature,snapshot={'before_schema':before.snapshot['manifest']['schema_version'],'after_schema':actual['schema_version'],'migration_revision':'0026','before':before.snapshot['manifest'],'after':actual,**diff,'new_case_api':api,'code_commit':qms.provenance()['commit_sha'],'validation_code_sha256':code_hash(),'reviewer':who,'executed_at':ivd.now(),'watermark':WATERMARK},created_at=ivd.now());s.add(row);security.audit(s,'migration_reconciled',id);s.commit();return qa.serialized(row)
@router.post('/migration-sandboxes/{id}/recover',status_code=201)
def recover(id:str,body:Reason):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Sandbox,id);rec=last(s,Reconciliation,id)
        if not rec:raise HTTPException(409,'전환 후 대사 필요')
        source=files(a)/'target.db';actual=manifest(source,a.product_id,a.market)
        if actual!=rec.snapshot['after']:raise HTTPException(409,'대사 이후 DB 변경: 다시 대사하세요')
        signature=qms.fingerprint({'reconciliation_id':rec.id,'manifest':actual});old=s.scalar(select(Recovery).where(Recovery.signature==signature))
        if old:return qa.serialized(old)
        rid=ivd.uid();backup=files(a)/('backup-'+rid+'.db');restored=files(a)/('restored-'+rid+'.db')
        with connect(source) as src,sqlite3.connect(backup) as dst:src.backup(dst)
        with connect(backup) as src,sqlite3.connect(restored) as dst:src.backup(dst)
        restored_data=manifest(restored,a.product_id,a.market);diff=differences(actual,restored_data);row=Recovery(id=rid,sandbox_id=id,reconciliation_id=rec.id,signature=signature,snapshot={'actually_restored':True,'passed':not diff['mismatches'] and actual==restored_data,'backup_file':backup.name,'backup_sha256':digest_file(backup),'restored_file':restored.name,'restored_sha256':digest_file(restored),'expected':actual,'actual':restored_data,'comparison':diff,'reviewer':who,'executed_at':ivd.now(),'watermark':WATERMARK},created_at=ivd.now());s.add(row);security.audit(s,'migration_backup_restored',id);s.commit();return qa.serialized(row)

def gate(s,a):
    rec=last(s,Reconciliation,a.id);recovery=last(s,Recovery,a.id);blocks=[]
    if not rec:blocks.append({'target_id':a.id,'reason':'전환 후 대사 미실행'})
    else:
        if rec.snapshot['mismatches']:blocks+=rec.snapshot['mismatches']
        if rec.snapshot['after_schema']!='0026':blocks.append({'target_id':rec.id,'reason':'대상 스키마 불일치'})
        if rec.snapshot['validation_code_sha256']!=code_hash():blocks.append({'target_id':rec.id,'reason':'검증 코드 변경: 대사 재실행 필요'})
        if not (files(a)/'target.db').exists() or manifest(files(a)/'target.db',a.product_id,a.market)!=rec.snapshot['after']:blocks.append({'target_id':rec.id,'reason':'대사 이후 테스트 DB 변경'})
        if not rec.snapshot['new_case_api'].get('passed'):blocks.append({'target_id':rec.id,'reason':'신규 건 실제 API 규칙 적용 검증 실패'})
    if not recovery or not recovery.snapshot['passed'] or not rec or recovery.reconciliation_id!=rec.id:blocks.append({'target_id':recovery.id if recovery else a.id,'reason':'최신 대사에 대한 실제 백업 복원 검증 필요'})
    elif not (files(a)/recovery.snapshot['backup_file']).exists() or not (files(a)/recovery.snapshot['restored_file']).exists():blocks.append({'target_id':recovery.id,'reason':'보존한 백업/복원 DB 파일 누락'})
    elif digest_file(files(a)/recovery.snapshot['backup_file'])!=recovery.snapshot['backup_sha256'] or digest_file(files(a)/recovery.snapshot['restored_file'])!=recovery.snapshot['restored_sha256']:blocks.append({'target_id':recovery.id,'reason':'보존한 복구 DB 파일 변경'})
    change=ivd.get(s,qms.SWChange,a.change_id);software_run=qms.latest_run(s,change);software_gate=qms.gate(s,change,software_run)
    if not software_gate['can_approve']:blocks.append({'target_id':a.change_id,'reason':'현재 코드의 기존 QMS 필수 자동 검증 미충족','details':software_gate['blockers']})
    return {'software_test_run_id':software_run.id if software_run else None,'can_approve':not blocks,'blockers':blocks,'reconciliation_id':rec.id if rec else None,'recovery_id':recovery.id if recovery else None,'acknowledgement_required':[r['target_id'] for r in rec.snapshot['classifications'] if r['category']=='확인 필요'] if rec else []}
class Approve(Reason):
    reconciliation_id:str
    recovery_id:str
    acknowledged_ids:list[str]=Field(default_factory=list)
@router.post('/migration-sandboxes/{id}/approve',status_code=201)
def approve(id:str,body:Approve,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);digest=qms.fingerprint({'sandbox_id':id,**body.model_dump(),'reviewer':who})
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Sandbox,id)
        if a.creator==who:raise HTTPException(403,'전환 준비 작성자의 자기 승인 거부')
        old=s.scalar(select(TransitionDecision).where(TransitionDecision.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'전환 승인 키 충돌')
            return qa.serialized(old)
        g=gate(s,a)
        if not g['can_approve'] or body.reconciliation_id!=g['reconciliation_id'] or body.recovery_id!=g['recovery_id'] or set(body.acknowledged_ids)!=set(g['acknowledgement_required']):raise HTTPException(409,{'message':'데이터 전환 승인 제한','gate':g})
        rec=ivd.get(s,Reconciliation,body.reconciliation_id);recovery=ivd.get(s,Recovery,body.recovery_id);row=TransitionDecision(id=ivd.uid(),sandbox_id=id,reconciliation_id=rec.id,recovery_id=recovery.id,request_key=idempotency_key,request_hash=digest,snapshot={'sandbox':qa.serialized(a),'reconciliation':qa.serialized(rec),'recovery':qa.serialized(recovery),'reviewer':who,'decided_at':ivd.now(),'reason':body.reason,'software_test_run_id':g['software_test_run_id'],'acknowledged_ids':body.acknowledged_ids,'watermark':WATERMARK});s.add(row);security.audit(s,'migration_transition_approved',id);s.commit();return qa.serialized(row)
def detail(s,a):return {**qa.serialized(a),'gate':gate(s,a),'inspections':[qa.serialized(r) for r in s.scalars(select(Inspection).where(Inspection.sandbox_id==a.id))],'reconciliations':[qa.serialized(r) for r in s.scalars(select(Reconciliation).where(Reconciliation.sandbox_id==a.id))],'recoveries':[qa.serialized(r) for r in s.scalars(select(Recovery).where(Recovery.sandbox_id==a.id))],'decisions':[qa.serialized(r) for r in s.scalars(select(TransitionDecision).where(TransitionDecision.sandbox_id==a.id))]}
@router.get('/migration-sandboxes')
def listing():
    with Session() as s:return [detail(s,a) for a in s.scalars(select(Sandbox))]
@router.get('/migration-sandboxes/{id}')
def get(id:str):
    with Session() as s:return detail(s,ivd.get(s,Sandbox,id))
@router.get('/migration-sandboxes/{id}/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=detail(s,ivd.get(s,Sandbox,id))
    return qa.export(data,format,'데이터 전환 검증 · '+WATERMARK)
@router.get('/migration-decisions/{id}/export')
def frozen_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=copy.deepcopy(ivd.get(s,TransitionDecision,id).snapshot)
    return qa.export(data,format,'데이터 전환 QA 승인 · '+WATERMARK)
@router.get('/reporting-deadlines/{id}/provenance')
def provenance(id:str):
    with Session() as s:
        ivd.get(s,ReportingDeadline,id);row=s.scalar(select(DeadlineProvenance).where(DeadlineProvenance.deadline_id==id));return qa.serialized(row) if row else {'status':'review_needed','reason':'과거 산정 근거 확인 필요'}

@event.listens_for(ORMSession,'before_flush')
def collect_new_deadlines(s,context,instances):
    pending=[d for d in s.new if isinstance(d,ReportingDeadline)]
    if pending:s.info.setdefault('provenance_pending',[]).extend(pending)
@event.listens_for(ORMSession,'after_flush_postexec')
def new_deadline_provenance(s,context):
    for d in s.info.pop('provenance_pending',[]):
        if s.scalar(select(DeadlineProvenance.id).where(DeadlineProvenance.deadline_id==d.id)):continue
        case=s.get(ReportingCase,d.case_id)
        if not case:continue
        rules={r.id:qa.serialized(r) for r in s.scalars(select(ReportingRule))};bases={r.id:qa.serialized(r) for r in s.scalars(select(ReportingBasis))};evidence={r.id:qa.serialized(r) for r in s.scalars(select(Evidence).where(Evidence.product_id==case.product_id))}
        data=frozen.derive(qa.serialized(d),qa.serialized(case),rules,bases,evidence);s.add(DeadlineProvenance(**data))
