"""QMS software validation for reporting-rule cutovers: actual contract execution + QA evidence."""
import copy,hashlib,subprocess
from pathlib import Path
from types import SimpleNamespace
from datetime import date,datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from typing import Literal
from fastapi import APIRouter,Header,HTTPException
from pydantic import Field
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,ivd_impact_reviews as impact,ivd_reporting as reporting
from .ivd_reporting_models import ReportingRule,ReportingCase,ReportingDeadline
from .specs import fingerprint
WATERMARK='가상 제품 · 내부 검증 예시'
REQUIREMENTS=[{'identifier':'REQ-SW-DUE-001','version':1,'title':'신규 건 적용 시작일 경계','condition':'적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.','mandatory':True},{'identifier':'REQ-SW-DUE-002','version':1,'title':'기존 확정 기한 보존','condition':'기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.','mandatory':True},{'identifier':'REQ-SW-DUE-003','version':1,'title':'기산 정보 누락 시 미확정','condition':'규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.','mandatory':True}]
CASE_IDS=['CUTOVER-BEFORE','CUTOVER-ON','WEEKEND-HOLIDAY','PRESERVE-CONFIRMED','MISSING-RULE','MISSING-ANCHOR']
class SWRequirement(Base):
    __tablename__='ivd_sw_requirements'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    identifier:Mapped[str]
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('product_id','market','identifier','version'),)
class SWChange(Base):
    __tablename__='ivd_sw_changes'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    family_id:Mapped[str]
    revision:Mapped[int]
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_sw_changes.id'),nullable=True)
    baseline_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_rules.id'))
    candidate_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_rules.id'))
    effective_from:Mapped[str]
    creator:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('family_id','revision'),)
class SWRun(Base):
    __tablename__='ivd_sw_validation_runs'
    id:Mapped[str]=mapped_column(primary_key=True)
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class SWManual(Base):
    __tablename__='ivd_sw_manual_reviews'
    id:Mapped[str]=mapped_column(primary_key=True)
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
class SWDecision(Base):
    __tablename__='ivd_sw_decisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'))
    run_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_validation_runs.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
class SWSetting(Base):
    __tablename__='ivd_sw_settings'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    active_change_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_sw_changes.id'),nullable=True)
    epoch:Mapped[int]
    __table_args__=(UniqueConstraint('product_id','market'),)
class SWApplication(Base):
    __tablename__='ivd_sw_applications'
    id:Mapped[str]=mapped_column(primary_key=True)
    setting_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_settings.id'))
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_changes.id'),unique=True)
    decision_id:Mapped[str]=mapped_column(ForeignKey('ivd_sw_decisions.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
router=APIRouter(prefix='/ivd',tags=['QMS 소프트웨어 변경 검증'])
def code_hash():return hashlib.sha256(Path(__file__).read_bytes()+Path(reporting.__file__).read_bytes()).hexdigest()
def provenance():
    try:commit=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,timeout=5).stdout.strip()
    except (OSError,subprocess.TimeoutExpired):commit='unavailable'
    return {'commit_sha':commit or 'unavailable','code_sha256':code_hash(),'working_tree_note':'검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.','executor':'server-contract-tests-v1','watermark':WATERMARK}
def frozen_rule(row):return {'id':row.id,'code':row.code,'version':row.version,'market':row.market,'snapshot':copy.deepcopy(row.snapshot)}
def rule_object(row):return SimpleNamespace(id=row['id'],snapshot=copy.deepcopy(row['snapshot'])) if row else None
def setting(s,pid,market):return s.scalar(select(SWSetting).where(SWSetting.product_id==pid,SWSetting.market==market))
def current_config(s,c):return {'baseline':frozen_rule(ivd.get(s,ReportingRule,c.baseline_id)),'candidate':frozen_rule(ivd.get(s,ReportingRule,c.candidate_id)),'effective_from':c.effective_from}
def case_date(c,config):return datetime.fromisoformat(c.created_at).astimezone(ZoneInfo(config['candidate']['snapshot']['definition']['timezone'])).date().isoformat()
def choose(c,config):
    # A real candidate effective-date error is observable here, not an injected test result.
    cutover=max(config['effective_from'],config['candidate']['snapshot']['definition']['effective_from'])
    return config['candidate'] if case_date(c,config)>=cutover else config['baseline']
def latest_deadline(s,c):return reporting.latest(s,ReportingDeadline,c.id,'initial')
def preview(c,config,preserved=None):
    if preserved and preserved.snapshot.get('status')=='confirmed':return {'id':preserved.id,'version':preserved.version,**copy.deepcopy(preserved.snapshot),'preserved':True}
    selected=choose(c,config) if config else None
    return {**reporting.calculate_deadline(c,rule_object(selected),None),'selected_rule_id':selected['id'] if selected else None,'preserved':False}
def deployed(s,c):
    row=setting(s,c.product_id,c.market)
    if not row or not row.active_change_id:return None
    applications=list(s.scalars(select(SWApplication).where(SWApplication.setting_id==row.id)))
    if not applications:return None
    applications.sort(key=lambda x:x.snapshot['configuration']['effective_from'])
    valid=[a for a in applications if case_date(c,a.snapshot['configuration'])>=a.snapshot['configuration']['effective_from']]
    return valid[-1] if valid else applications[0]
def apply_to_case(s,c,reviewer,reason,application=None):
    old=latest_deadline(s,c)
    if old and old.snapshot.get('status')=='confirmed':return old
    application=application or deployed(s,c);config=application.snapshot['configuration'] if application else None;record=preview(c,config)
    record.update(reviewer=reviewer,change_reason=reason,approved_at=ivd.now(),software_application_id=application.id if application else None,software_change_id=application.change_id if application else None)
    row=ReportingDeadline(id=ivd.uid(),case_id=c.id,version=reporting.version(s,ReportingDeadline,c.id),phase='initial',rule_id=record.get('selected_rule_id'),snapshot=record);s.add(row);reporting.event(s,c,reviewer,'validated_software_deadline',{'deadline_id':row.id,**copy.deepcopy(record)});return row
class ChangeInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    baseline_rule_id:str
    candidate_rule_id:str
    effective_from:date
    reason:str=Field(min_length=1,max_length=3000)
    feature:Literal['reporting_initial_deadline']='reporting_initial_deadline'
    requirement_ids:list[str]=Field(default_factory=lambda:[r['identifier'] for r in REQUIREMENTS],min_length=3,max_length=3)
    preservation_case_ids:list[str]=Field(min_length=1,max_length=20)
@router.post('/software-changes',status_code=201)
def create(body:ChangeInput):
    with Session() as s:
        impact.guard(s);return register(s,body)
def register(s,body,parent=None):
    product=ivd.get(s,ivd.Product,body.product_id);base=ivd.get(s,ReportingRule,body.baseline_rule_id);candidate=ivd.get(s,ReportingRule,body.candidate_rule_id)
    if not product.fictional or not base.snapshot['definition']['fictional'] or not candidate.snapshot['definition']['fictional']:raise HTTPException(422,'이번 검증 흐름은 가상 제품·가상 내부 규칙에 한정합니다')
    if base.market!=body.market or candidate.market!=body.market or base.id==candidate.id:raise HTTPException(422,'서로 다른 동일 시장 기준·후보 개정본 필요')
    if set(body.requirement_ids)!={r['identifier'] for r in REQUIREMENTS}:raise HTTPException(422,'필수 요구사항 세 가지를 모두 연결하세요')
    preserved=[]
    for cid in sorted(set(body.preservation_case_ids)):
        case=ivd.get(s,ReportingCase,cid);old=latest_deadline(s,case)
        if (case.product_id,case.market)!=(body.product_id,body.market) or not old or old.snapshot['status']!='confirmed':raise HTTPException(422,'동일 범위의 기존 확정 기한 사례 필요')
        preserved.append({'case_id':cid,'deadline_id':old.id,'deadline_version':old.version,'snapshot':copy.deepcopy(old.snapshot)})
    reqs=[]
    for r in REQUIREMENTS:
        row=s.scalar(select(SWRequirement).where(SWRequirement.product_id==body.product_id,SWRequirement.market==body.market,SWRequirement.identifier==r['identifier'],SWRequirement.version==r['version']))
        if not row:row=SWRequirement(id=ivd.uid(),product_id=body.product_id,market=body.market,identifier=r['identifier'],version=r['version'],snapshot=copy.deepcopy(r));s.add(row)
        reqs.append({'id':row.id,**copy.deepcopy(row.snapshot)})
    id=ivd.uid();c=SWChange(id=id,product_id=body.product_id,market=body.market,family_id=parent.family_id if parent else id,revision=parent.revision+1 if parent else 1,parent_id=parent.id if parent else None,baseline_id=base.id,candidate_id=candidate.id,effective_from=body.effective_from.isoformat(),creator=security.actor() or body.reviewer,snapshot={'request':body.model_dump(mode='json'),'requirements':reqs,'preservation_cases':preserved,'configuration':{'baseline':frozen_rule(base),'candidate':frozen_rule(candidate),'effective_from':body.effective_from.isoformat()},'watermark':WATERMARK},created_at=ivd.now());s.add(c)
    if not setting(s,c.product_id,c.market):s.add(SWSetting(id=ivd.uid(),product_id=c.product_id,market=c.market,active_change_id=None,epoch=0))
    security.audit(s,'software_change_registered',c.id);s.commit();return detail(s,c)
class RevisionInput(ivd.Actor):
    candidate_rule_id:str
    reason:str=Field(min_length=1)
@router.post('/software-changes/{id}/versions',status_code=201)
def revise(id:str,body:RevisionInput):
    with Session() as s:
        impact.guard(s);old=ivd.get(s,SWChange,id);latest=s.scalar(select(SWChange).where(SWChange.family_id==old.family_id).order_by(SWChange.revision.desc()).limit(1))
        if latest.id!=id:raise HTTPException(409,'최신 변경 개정본에서 새 후보를 등록하세요')
        request={**old.snapshot['request'],'candidate_rule_id':body.candidate_rule_id,'reason':body.reason,'reviewer':security.actor() or body.reviewer};return register(s,ChangeInput.model_validate(request),old)

def execute_suite(s,c,selected):
    config=current_config(s,c);start=date.fromisoformat(c.effective_from);zone=ZoneInfo(config['candidate']['snapshot']['definition']['timezone']);results=[]
    def check(cid,req,inputs,expected,actual):
        passed=expected==actual;results.append({'case_id':cid,'requirement_id':req,'input':inputs,'expected':expected,'actual':actual,'passed':passed,'failure_reason':None if passed else '기대값과 실제 기한 서비스 결과가 다릅니다'})
    def synthetic(d):return SimpleNamespace(id='SYNTHETIC-'+d.isoformat(),product_id=c.product_id,market=c.market,created_at=datetime.combine(d,datetime.min.time(),zone).isoformat(),received_on=d.isoformat(),awareness_at=datetime.combine(d,datetime.min.time(),zone).replace(hour=10).isoformat())
    for cid,day in [('CUTOVER-BEFORE',start-timedelta(days=1)),('CUTOVER-ON',start)]:
        if cid not in selected:continue
        case=synthetic(day);actual=preview(case,config);expected_rule=config['baseline'] if cid=='CUTOVER-BEFORE' else config['candidate'];expected_config=copy.deepcopy(expected_rule)
        if cid=='CUTOVER-ON':expected_config['snapshot']['definition']['effective_from']=c.effective_from
        expected_deadline=reporting.calculate_deadline(case,rule_object(expected_config),None)
        check(cid,'REQ-SW-DUE-001',{'created_at':case.created_at,'awareness_at':case.awareness_at}, {'selected_rule_id':expected_rule['id'],'due_at':expected_deadline['due_at']},{'selected_rule_id':actual['selected_rule_id'],'due_at':actual['due_at']})
    if 'WEEKEND-HOLIDAY' in selected:
        # Fixed Friday, synthetic Monday holiday; candidate's actual service counts business days.
        case=synthetic(date(2026,11,27));actual=preview(case,config);check('WEEKEND-HOLIDAY','REQ-SW-DUE-001',{'created_at':case.created_at,'awareness_at':case.awareness_at,'calendar':config['candidate']['snapshot']['calendar']},{'due_at':'2026-12-02T10:00:00+09:00','status':'confirmed'},{'due_at':actual['due_at'],'status':actual['status']})
    if 'PRESERVE-CONFIRMED' in selected:
        for preserved in c.snapshot['preservation_cases']:
            case=ivd.get(s,ReportingCase,preserved['case_id']);old=ivd.get(s,ReportingDeadline,preserved['deadline_id']);actual=preview(case,config,old);check('PRESERVE-CONFIRMED','REQ-SW-DUE-002',{'case_id':case.id,'deadline_id':old.id}, {'id':preserved['deadline_id'],'version':preserved['deadline_version'],'snapshot':preserved['snapshot']},{'id':actual['id'],'version':actual['version'],'snapshot':{k:v for k,v in actual.items() if k not in ('id','version','preserved')}})
    if 'MISSING-RULE' in selected:
        actual=preview(synthetic(start),None);check('MISSING-RULE','REQ-SW-DUE-003',{'rule':None},{'status':'unconfirmed','due_at':None},{'status':actual['status'],'due_at':actual['due_at']})
    if 'MISSING-ANCHOR' in selected:
        case=synthetic(start);case.awareness_at=None;actual=preview(case,config);check('MISSING-ANCHOR','REQ-SW-DUE-003',{'awareness_at':None},{'status':'unconfirmed','due_at':None},{'status':actual['status'],'due_at':actual['due_at']})
    return results
class RunInput(ivd.Actor):case_ids:list[str]=Field(default_factory=lambda:CASE_IDS.copy(),max_length=6)
@router.post('/software-changes/{id}/runs',status_code=201)
def run(id:str,body:RunInput,idempotency_key:str=Header(min_length=1)):
    spec={'change_id':id,'case_ids':sorted(set(body.case_ids))};digest=fingerprint(spec)
    with Session() as s:
        impact.guard(s);c=ivd.get(s,SWChange,id);old=s.scalar(select(SWRun).where(SWRun.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'검증 실행 키 충돌')
            return qa.serialized(old)
        if not set(body.case_ids)<=set(CASE_IDS):raise HTTPException(422,'등록된 자동 테스트 사례만 실행할 수 있습니다')
        try:results=execute_suite(s,c,body.case_ids)
        except Exception as exc:results=[{'case_id':cid,'requirement_id':{'PRESERVE-CONFIRMED':'REQ-SW-DUE-002','MISSING-RULE':'REQ-SW-DUE-003','MISSING-ANCHOR':'REQ-SW-DUE-003'}.get(cid,'REQ-SW-DUE-001'),'input':{},'expected':'정상 실행','actual':{'execution_error':type(exc).__name__},'passed':False,'failure_reason':'자동 테스트 실행 오류'} for cid in sorted(set(body.case_ids))]
        snapshot={'change_id':id,'configuration':current_config(s,c),'requirements':copy.deepcopy(c.snapshot['requirements']),'results':results,'provenance':provenance(),'executed_at':ivd.now(),'executor_account':security.actor() or body.reviewer,'watermark':WATERMARK};r=SWRun(id=ivd.uid(),change_id=id,request_key=idempotency_key,request_hash=digest,snapshot=snapshot,created_at=ivd.now());s.add(r);security.audit(s,'software_validation_executed',r.id);s.commit();return qa.serialized(r)

def gate(s,c,r):
    blocks=[];config=current_config(s,c)
    def block(req,reason,case=None):blocks.append({'requirement_id':req,'case_id':case,'reason':reason})
    latest=s.scalar(select(SWChange).where(SWChange.family_id==c.family_id).order_by(SWChange.revision.desc()).limit(1))
    if latest.id!=c.id:
        for req in REQUIREMENTS:block(req['identifier'],'새 후보 개정본이 등록됨: 최신 후보를 재검증하세요')
    expected={'REQ-SW-DUE-001':{'CUTOVER-BEFORE','CUTOVER-ON','WEEKEND-HOLIDAY'},'REQ-SW-DUE-002':{'PRESERVE-CONFIRMED'},'REQ-SW-DUE-003':{'MISSING-RULE','MISSING-ANCHOR'}}
    if not r or r.change_id!=c.id:
        for req in expected:block(req,'현재 후보 개정본의 자동 검증 실행 없음')
    else:
        if r.snapshot['configuration']!=config or r.snapshot['provenance']['code_sha256']!=code_hash():
            for req in expected:block(req,'후보 규칙·달력 또는 실행 코드 변경: 재검증 필요')
        for req,cases in expected.items():
            for cid in cases:
                records=[x for x in r.snapshot['results'] if x['case_id']==cid]
                if not records:block(req,'필수 테스트 미실행',cid)
                elif any(not x['passed'] for x in records):block(req,'필수 테스트 실패',cid)
        for frozen in c.snapshot['preservation_cases']:
            actual=ivd.get(s,ReportingDeadline,frozen['deadline_id'])
            if actual.snapshot!=frozen['snapshot']:block('REQ-SW-DUE-002','기존 확정 기한 스냅샷이 변경됨','PRESERVE-CONFIRMED')
    row=setting(s,c.product_id,c.market);manual=[qa.serialized(m) for m in s.scalars(select(SWManual).where(SWManual.change_id==c.id))]
    token=fingerprint({'config':config,'run':qa.serialized(r) if r else None,'manual':manual,'setting':qa.serialized(row),'blocks':blocks})
    return {'can_approve':not blocks,'blockers':blocks,'review_token':token,'setting':qa.serialized(row)}
def latest_run(s,c):return s.scalar(select(SWRun).where(SWRun.change_id==c.id).order_by(SWRun.created_at.desc(),SWRun.id.desc()).limit(1))
def detail(s,c):
    from . import migration_validation as mv,rehearsals
    rehearsals_list=[{'id':r.id,'candidate_app_version':r.snapshot['candidate_app_version'],'attempts':[{'id':a.id,'status':rehearsals.display(a)} for a in s.scalars(select(rehearsals.Attempt).where(rehearsals.Attempt.rehearsal_id==r.id))]} for r in s.scalars(select(rehearsals.Rehearsal).where(rehearsals.Rehearsal.change_id==c.id))]
    packages=[{'id':a.id,'gate':mv.gate(s,a)} for a in s.scalars(select(mv.Sandbox).where(mv.Sandbox.change_id==c.id))]
    r=latest_run(s,c);return {**qa.serialized(c),'migration_packages':packages,'rehearsals':rehearsals_list,'gate':gate(s,c,r),'runs':[qa.serialized(x) for x in s.scalars(select(SWRun).where(SWRun.change_id==c.id).order_by(SWRun.created_at))],'manual_reviews':[qa.serialized(x) for x in s.scalars(select(SWManual).where(SWManual.change_id==c.id))],'decisions':[qa.serialized(x) for x in s.scalars(select(SWDecision).where(SWDecision.change_id==c.id))],'applications':[qa.serialized(x) for x in s.scalars(select(SWApplication).where(SWApplication.change_id==c.id))]}
@router.get('/software-changes')
def listing():
    with Session() as s:return [detail(s,c) for c in s.scalars(select(SWChange))]
@router.get('/software-changes/{id}')
def get(id:str):
    with Session() as s:return detail(s,ivd.get(s,SWChange,id))
class ManualInput(ivd.Actor):
    case_ids:list[str]=Field(min_length=1)
    evidence_rule_ids:list[str]=Field(min_length=1)
    reason:str=Field(min_length=1)
@router.post('/software-changes/{id}/manual-reviews',status_code=201)
def manual(id:str,body:ManualInput):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);c=ivd.get(s,SWChange,id)
        if not set(body.case_ids)<=set(CASE_IDS) or not set(body.evidence_rule_ids)<={c.baseline_id,c.candidate_id}:raise HTTPException(422,'현재 검증 범위의 사례·근거만 연결할 수 있습니다')
        m=SWManual(id=ivd.uid(),change_id=id,snapshot={**body.model_dump(),'reviewer':who,'recorded_at':ivd.now()});s.add(m);security.audit(s,'software_manual_review',m.id);s.commit();return qa.serialized(m)
class Decide(ivd.Actor):
    run_id:str
    expected_token:str
    choice:Literal['approve','hold']
    reason:str=Field(min_length=1)
@router.post('/software-changes/{id}/decisions',status_code=201)
def decide(id:str,body:Decide,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);digest=fingerprint({'change_id':id,**body.model_dump(),'reviewer':who})
    with Session() as s:
        impact.guard(s);c=ivd.get(s,SWChange,id)
        if who==c.creator:raise HTTPException(403,'변경 작성자는 자신의 변경을 승인할 수 없습니다')
        old=s.scalar(select(SWDecision).where(SWDecision.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'승인 요청 키 충돌')
            return qa.serialized(old)
        r=ivd.get(s,SWRun,body.run_id)
        if r.change_id!=id:raise HTTPException(409,'이전/다른 후보의 테스트 증빙은 재사용할 수 없습니다')
        g=gate(s,c,r)
        if body.expected_token!=g['review_token']:raise HTTPException(409,{'message':'후보 또는 검증 근거 변경: 새로 조회하고 재검증하세요','blockers':g['blockers']})
        if body.choice=='approve' and not g['can_approve']:raise HTTPException(409,g)
        d=SWDecision(id=ivd.uid(),change_id=id,run_id=r.id,request_key=idempotency_key,request_hash=digest,snapshot={'reviewer':who,'decided_at':ivd.now(),'choice':body.choice,'reason':body.reason,'gate':g,'change':qa.serialized(c),'run':qa.serialized(r),'unresolved':g['blockers'],'watermark':WATERMARK});s.add(d);security.audit(s,'software_'+body.choice,d.id);s.commit();return qa.serialized(d)
class ApplyInput(ivd.Actor):
    decision_id:str
    expected_epoch:int
    reason:str=Field(min_length=1)
@router.post('/software-changes/{id}/apply',status_code=201)
def apply(id:str,body:ApplyInput,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);digest=fingerprint({'change_id':id,**body.model_dump(),'reviewer':who})
    with Session() as s:
        impact.guard(s);c=ivd.get(s,SWChange,id);old=s.scalar(select(SWApplication).where(SWApplication.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'적용 요청 키 충돌')
            return qa.serialized(old)
        d=ivd.get(s,SWDecision,body.decision_id)
        if d.change_id!=id:raise HTTPException(409,'다른 변경/후보의 승인 증빙은 적용할 수 없습니다')
        r=ivd.get(s,SWRun,d.run_id);g=gate(s,c,r);setting_row=setting(s,c.product_id,c.market)
        if who==c.creator:raise HTTPException(403,'작성자는 자신의 변경 적용을 승인할 수 없습니다')
        decisions=list(s.scalars(select(SWDecision).where(SWDecision.change_id==id)));latest_decision=max(decisions,key=lambda x:(x.snapshot['decided_at'],x.id))
        if latest_decision.id!=d.id:raise HTTPException(409,'최신 QA 결정이 아니므로 다시 검토하세요')
        if d.change_id!=id or d.snapshot['choice']!='approve' or not g['can_approve'] or g['review_token']!=d.snapshot['gate']['review_token'] or setting_row.epoch!=body.expected_epoch:raise HTTPException(409,{'message':'승인 근거·후보·현재 적용 버전 충돌: 재검토 필요','blockers':g['blockers']})
        if setting_row.active_change_id:
            prior=ivd.get(s,SWChange,setting_row.active_change_id)
            if c.effective_from<=prior.effective_from or c.baseline_id!=prior.candidate_id:raise HTTPException(409,'현재 적용 규칙을 기준으로 더 늦은 적용 시작일의 변경을 검증하세요')
        a=SWApplication(id=ivd.uid(),setting_id=setting_row.id,change_id=id,decision_id=d.id,request_key=idempotency_key,request_hash=digest,snapshot={'configuration':current_config(s,c),'reviewer':who,'applied_at':ivd.now(),'reason':body.reason,'decision':qa.serialized(d),'previous_active_change_id':setting_row.active_change_id,'watermark':WATERMARK});s.add(a);setting_row.active_change_id=id;setting_row.epoch+=1;security.audit(s,'software_rule_applied',a.id);s.commit();return qa.serialized(a)
@router.post('/reporting-cases/{id}/validated-deadline',status_code=201)
def calculate(id:str,body:qa.Reason):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);c=reporting.lock(s,id);row=apply_to_case(s,c,who,body.reason);s.commit();return {'id':row.id,'version':row.version,**copy.deepcopy(row.snapshot)}
@router.get('/software-decisions/{id}/export')
def decision_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=copy.deepcopy(ivd.get(s,SWDecision,id).snapshot)
    return qa.export(data,format,'QMS 소프트웨어 변경 검증 · '+WATERMARK)
@router.get('/software-changes/{id}/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=detail(s,ivd.get(s,SWChange,id))
    return qa.export(data,format,'QMS 소프트웨어 변경 검증 · '+WATERMARK)
