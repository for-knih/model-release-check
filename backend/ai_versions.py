"""Scoped immutable impact-AI settings, evidence-based release decisions and CAS rollback."""
import copy,hashlib,json
from pathlib import Path
from typing import Literal
from fastapi import APIRouter,Header,HTTPException
from pydantic import Field
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func,update
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,ivd_impact_reviews as impact
from .ivd_models import Product
from .specs import fingerprint

SCHEMA='impact-draft-v1'
class AIVersion(Base):
    __tablename__='ivd_ai_versions'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    version:Mapped[int]
    name:Mapped[str]
    baseline_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_versions.id'),nullable=True)
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_versions.id'),nullable=True)
    config:Mapped[dict]=mapped_column(JSON)
    config_hash:Mapped[str]
    creator:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('product_id','market','version'),)
class ActiveSetting(Base):
    __tablename__='ivd_ai_active_settings'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    schema_version:Mapped[str]
    active_version_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_versions.id'),nullable=True)
    epoch:Mapped[int]
    __table_args__=(UniqueConstraint('product_id','market'),)
class ReleasePolicy(Base):
    __tablename__='ivd_ai_release_policies'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    version:Mapped[int]
    dataset_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_datasets.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('product_id','market','version'),)
class VersionEvaluation(Base):
    __tablename__='ivd_ai_version_evaluations'
    id:Mapped[str]=mapped_column(primary_key=True)
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    policy_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_release_policies.id'))
    regression_run_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_qa_regression_runs.id'),nullable=True)
    status:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
class BasisJudgement(Base):
    __tablename__='ivd_ai_basis_judgements'
    id:Mapped[str]=mapped_column(primary_key=True)
    evaluation_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_version_evaluations.id'))
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_cases.id'))
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('evaluation_id','case_id','version'),)
class ReleaseDecision(Base):
    __tablename__='ivd_ai_release_decisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    evaluation_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_version_evaluations.id'))
    decision:Mapped[str]
    reviewer:Mapped[str]
    reason:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
class VersionIssue(Base):
    __tablename__='ivd_ai_version_issues'
    id:Mapped[str]=mapped_column(primary_key=True)
    scope_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_active_settings.id'))
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class VersionTransition(Base):
    __tablename__='ivd_ai_version_transitions'
    id:Mapped[str]=mapped_column(primary_key=True)
    scope_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_active_settings.id'))
    from_version_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_versions.id'),nullable=True)
    to_version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    decision_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_release_decisions.id'))
    kind:Mapped[str]
    epoch:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('scope_id','epoch'),)
router=APIRouter(prefix='/ivd',tags=['영향평가 AI 후보 승인·복귀'])

class Inference(ivd.Strict):
    provider:Literal['mock']='mock'
    variant:Literal['complete','only_lot','omit_lot','extra','invalid_evidence','malformed','conditional_omit_lot']='complete'
    mock_delay_ms:int=Field(default=0,ge=0,le=5000)
    temperature:float=Field(default=0,ge=0,le=2)
    max_tokens:int=Field(default=1000,ge=1,le=4000)
class SettingConfig(ivd.Strict):
    model_id:str=Field(min_length=1,max_length=200)
    prompt_revision:str=Field(min_length=1,max_length=100)
    prompt_text:str=Field(min_length=1,max_length=800)
    response_schema_version:str=Field(default=SCHEMA,min_length=1,max_length=100)
    inference:Inference=Field(default_factory=Inference)
class Register(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    name:str=Field(min_length=1,max_length=200)
    baseline_id:str|None=None
    parent_id:str|None=None
    config:SettingConfig

def actor(body):return security.actor() or body.reviewer

def scope_row(s,pid,market):return s.scalar(select(ActiveSetting).where(ActiveSetting.product_id==pid,ActiveSetting.market==market))
def same_scope(a,b):
    if (a.product_id,a.market)!=(b.product_id,b.market):raise HTTPException(422,'다른 제품·시장 설정 또는 평가 근거')
def emit(s,kind,id):security.audit(s,kind,id)
def code_hash():return hashlib.sha256(Path(qa.__file__).read_bytes()+Path(impact.__file__).read_bytes()).hexdigest()
def config_ok(v):return fingerprint(v.config)==v.config_hash

@router.post('/ai-versions',status_code=201)
def register(body:Register):
    with Session() as s:
        impact.guard(s);ivd.get(s,Product,body.product_id);scope=scope_row(s,body.product_id,body.market)
        if not scope:scope=ActiveSetting(id=ivd.uid(),product_id=body.product_id,market=body.market,schema_version=SCHEMA,active_version_id=None,epoch=0);s.add(scope);s.flush()
        if scope.active_version_id and not body.baseline_id:raise HTTPException(422,'활성 설정 이후 후보에는 기준 버전을 지정해야 합니다')
        for id in (body.baseline_id,body.parent_id):
            if id:same_scope(scope,ivd.get(s,AIVersion,id))
        v=body.config.model_dump();n=(s.scalar(select(func.max(AIVersion.version)).where(AIVersion.product_id==body.product_id,AIVersion.market==body.market)) or 0)+1
        record=AIVersion(id=ivd.uid(),product_id=body.product_id,market=body.market,version=n,name=body.name,baseline_id=body.baseline_id,parent_id=body.parent_id,config=v,config_hash=fingerprint(v),creator=actor(body),created_at=ivd.now());s.add(record);emit(s,'ai_candidate_registered',record.id);s.commit();return qa.serialized(record)

class PolicyInput(ivd.Actor):
    dataset_id:str
    mandatory_case_ids:list[str]=Field(min_length=1,max_length=100)
    judgement_case_ids:list[str]|None=Field(default=None,max_length=100)
    min_pass_cases:int=Field(default=1,ge=0,le=100)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/ai-release-policies',status_code=201)
def create_policy(body:PolicyInput):
    reviewer=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);d=ivd.get(s,qa.RegressionDataset,body.dataset_id)
        if d.status!='frozen':raise HTTPException(409,'확정 데이터셋 필요')
        ids={x['case_id'] for x in d.snapshot['cases']};required=set(body.mandatory_case_ids);judgements=set(body.judgement_case_ids if body.judgement_case_ids is not None else ids)
        if not required<=ids or not required<=judgements or not judgements<=ids or body.min_pass_cases>len(ids):raise HTTPException(422,'필수·판단 사례 범위 또는 최소 통과 수 오류')
        n=(s.scalar(select(func.max(ReleasePolicy.version)).where(ReleasePolicy.product_id==d.product_id,ReleasePolicy.market==d.market)) or 0)+1
        p=ReleasePolicy(id=ivd.uid(),product_id=d.product_id,market=d.market,version=n,dataset_id=d.id,snapshot={'mandatory_case_ids':sorted(required),'judgement_case_ids':sorted(judgements),'min_pass_cases':body.min_pass_cases,'dataset_digest':d.snapshot['digest'],'reason':body.reason,'reviewer':reviewer},created_at=ivd.now());s.add(p);emit(s,'ai_release_policy_registered',p.id);s.commit();return qa.serialized(p)

def mock_config(config):return qa.MockConfig(variant=config['inference']['variant'],model_version=config['model_id'],prompt_version=config['prompt_revision'])
def mock_response(snap,config):
    import time
    time.sleep(config['inference'].get('mock_delay_ms',0)/1000)
    raw=qa.mock_provider(snap,mock_config(config))
    if isinstance(raw.get('items'),list):
        for row in raw['items']:row['reason']=config['prompt_text']+' · '+row['reason']
    return raw
class EvaluationInput(ivd.Actor):policy_id:str
@router.post('/ai-versions/{id}/evaluations',status_code=201)
def evaluate(id:str,body:EvaluationInput,idempotency_key:str|None=Header(default=None,max_length=200)):
    qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);v=ivd.get(s,AIVersion,id);p=ivd.get(s,ReleasePolicy,body.policy_id);same_scope(v,p);d=ivd.get(s,qa.RegressionDataset,p.dataset_id);base=ivd.get(s,AIVersion,v.baseline_id) if v.baseline_id else v
        if not config_ok(v) or not config_ok(base):raise HTTPException(409,'등록 설정 변경 감지: 새 후보 버전 필요')
        if v.config['response_schema_version']!=SCHEMA or base.config['response_schema_version']!=SCHEMA:raise HTTPException(409,'현재 평가 코드에서 지원하지 않는 응답 스키마')
        spec={'version_id':id,'config_hash':v.config_hash,'baseline_hash':base.config_hash,'policy_id':p.id,'policy':p.snapshot,'code_hash':code_hash()};digest=fingerprint(spec);key=idempotency_key or digest;old=s.scalar(select(VersionEvaluation).where(VersionEvaluation.request_key==key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'평가 멱등 키 충돌')
            return qa.serialized(old)
        ev=VersionEvaluation(id=ivd.uid(),version_id=id,policy_id=p.id,regression_run_id=None,status='running',snapshot={**spec,'candidate_config':copy.deepcopy(v.config),'baseline_config':copy.deepcopy(base.config),'dataset_snapshot':copy.deepcopy(d.snapshot),'policy_version':p.version,'baseline_version_id':v.baseline_id,'created_by':actor(body)},request_key=key,request_hash=digest,created_at=ivd.now());s.add(ev);eid=ev.id;config=copy.deepcopy(v.config);baseline=copy.deepcopy(base.config);dataset_id=d.id;s.commit()
    try:
        run=qa.run_evaluation(dataset_id,qa.RunInput(reviewer=body.reviewer,baseline=mock_config(baseline),candidate=mock_config(config)))
        error=None
    except Exception as exc:run=None;error=type(exc).__name__
    with Session() as s:
        impact.guard(s);ev=ivd.get(s,VersionEvaluation,eid)
        ev.status='succeeded' if run else 'failed';ev.regression_run_id=run['id'] if run else None;ev.snapshot={**ev.snapshot,'error_type':error,'run_snapshot':copy.deepcopy(run['snapshot']) if run else None,'candidate_responses':{c['case_id']:mock_response(c['source']['input'],config) for c in ev.snapshot['dataset_snapshot']['cases']},'method':'mock','actual_external_calls':0,'watermark':'가상 제품 · 검토용 예시'};emit(s,'ai_candidate_evaluated',eid);s.commit();return qa.serialized(ev)

def latest_judgements(s,eid):
    rows={}
    for r in s.scalars(select(BasisJudgement).where(BasisJudgement.evaluation_id==eid).order_by(BasisJudgement.version,BasisJudgement.created_at)):rows[r.case_id]=qa.serialized(r)
    return rows

def gate(s,v,ev,check_active=True):
    scope=scope_row(s,v.product_id,v.market);blocks=[]
    def block(code,reason,case_id=None):blocks.append({'code':code,'reason':reason,'case_id':case_id})
    if not config_ok(v):block('config_changed','등록 이후 실제 설정이 변경됨: 새 후보와 재평가 필요')
    if v.config['response_schema_version']!=scope.schema_version or v.config['response_schema_version']!=SCHEMA:block('schema_incompatible','현재 적용 범위의 응답 스키마와 맞지 않음')
    if check_active and v.baseline_id!=scope.active_version_id:block('active_changed','평가 기준 버전과 현재 활성 버전이 다름: 새 기준으로 재평가 필요')
    judgments={}
    if not ev or ev.status!='succeeded':block('evaluation_incomplete','평가가 완료되지 않음')
    else:
        if ev.version_id!=v.id:raise HTTPException(422,'다른 후보의 평가 실행')
        snap=ev.snapshot;p=ivd.get(s,ReleasePolicy,ev.policy_id);d=ivd.get(s,qa.RegressionDataset,p.dataset_id)
        if snap['candidate_config']!=v.config or snap['config_hash']!=fingerprint(v.config):block('evaluation_config_changed','평가한 후보 설정과 실제 설정이 다름: 재평가 필요')
        if snap['baseline_version_id']!=v.baseline_id:block('baseline_changed','기준 버전 불일치')
        if v.baseline_id:
            base=ivd.get(s,AIVersion,v.baseline_id)
            if snap['baseline_config']!=base.config or not config_ok(base):block('baseline_config_changed','기준 설정이 평가 당시와 다름')
        if d.status!='frozen' or d.snapshot['digest']!=snap['dataset_snapshot']['digest']:block('dataset_changed','평가 데이터셋이 확정 근거와 다름')
        if snap['policy']!=p.snapshot:block('policy_changed','평가 규칙이 변경됨')
        if snap['code_hash']!=code_hash():block('evaluation_code_changed','평가 코드가 변경되어 재평가 필요')
        run=snap['run_snapshot'];results=run['candidate']['cases'];by_id={x['case_id']:x for x in results};expected={c['case_id'] for c in snap['dataset_snapshot']['cases']}
        if set(by_id)!=expected or len(results)!=len(expected):block('cases_incomplete','일부 사례만 처리되었거나 중복 결과가 있음')
        for id in snap['policy']['mandatory_case_ids']:
            if id not in by_id or not by_id[id]['structural_pass']:block('mandatory_case_failed','QA 필수 사례 실패',id)
            if id in run['regressed_case_ids']:block('mandatory_regression','기준 통과 후 후보에서 필수 사례가 실패함',id)
        if sum(x['structural_pass'] for x in results)<snap['policy']['min_pass_cases']:block('pass_count_below_policy','최소 통과 건수 미달')
        judgments=latest_judgements(s,ev.id)
        for id in snap['policy']['judgement_case_ids']:
            if id not in judgments:block('basis_review_pending','새 응답의 근거 부합 판단 대기',id)
        for id,j in judgments.items():
            if j['snapshot']['verdict']!='supports':block('basis_review_insufficient','근거 판단이 미충족으로 남아 있음',id)
    from . import ai_incidents
    blocks.extend(ai_incidents.gate_blocks(s,v,ev))
    token=fingerprint({'version_config':v.config,'evaluation':qa.serialized(ev) if ev else None,'judgements':judgments,'scope':qa.serialized(scope),'blocks':blocks})
    return {'can_apply':not blocks,'blockers':blocks,'review_token':token,'active_version_id':scope.active_version_id,'active_epoch':scope.epoch,'judgements':judgments}

@router.get('/ai-versions/{id}')
def version_detail(id:str,evaluation_id:str|None=None):
    with Session() as s:
        v=ivd.get(s,AIVersion,id);rows=list(s.scalars(select(VersionEvaluation).where(VersionEvaluation.version_id==id).order_by(VersionEvaluation.created_at)));ev=ivd.get(s,VersionEvaluation,evaluation_id) if evaluation_id else (rows[-1] if rows else None)
        return {**qa.serialized(v),'gate':gate(s,v,ev),'evaluations':[qa.serialized(r) for r in rows],'decisions':[qa.serialized(r) for r in s.scalars(select(ReleaseDecision).where(ReleaseDecision.version_id==id).order_by(ReleaseDecision.created_at))],'scope':qa.serialized(scope_row(s,v.product_id,v.market))}
@router.get('/ai-versions')
def list_versions():
    with Session() as s:return [qa.serialized(v) for v in s.scalars(select(AIVersion).order_by(AIVersion.created_at))]
@router.get('/ai-version-evaluations/{id}')
def evaluation_detail(id:str):
    with Session() as s:
        e=ivd.get(s,VersionEvaluation,id);return {**qa.serialized(e),'gate':gate(s,ivd.get(s,AIVersion,e.version_id),e)}

class JudgementInput(ivd.Actor):
    case_id:str
    verdict:Literal['supports','insufficient']
    evidence_ids:list[str]=Field(min_length=1,max_length=100)
    reason:str=Field(min_length=1,max_length=3000)
    expected_token:str
@router.post('/ai-version-evaluations/{id}/judgements',status_code=201)
def judge(id:str,body:JudgementInput):
    reviewer=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);e=ivd.get(s,VersionEvaluation,id);v=ivd.get(s,AIVersion,e.version_id)
        if v.creator==reviewer:raise HTTPException(403,'후보 등록자는 자신의 후보 근거를 확정할 수 없습니다')
        if gate(s,v,e)['review_token']!=body.expected_token:raise HTTPException(409,'평가 근거 또는 활성 버전이 변경됨: 새로 조회하세요')
        cases={c['case_id']:c for c in e.snapshot['dataset_snapshot']['cases']}
        if body.case_id not in cases or not set(body.evidence_ids)<=set(cases[body.case_id]['source']['input']['allowed_evidence']):raise HTTPException(422,'현재 사례의 근거 개정본만 판단에 사용할 수 있습니다')
        n=(s.scalar(select(func.max(BasisJudgement.version)).where(BasisJudgement.evaluation_id==id,BasisJudgement.case_id==body.case_id)) or 0)+1
        r=BasisJudgement(id=ivd.uid(),evaluation_id=id,case_id=body.case_id,version=n,snapshot={**body.model_dump(exclude={'expected_token','reviewer'}),'reviewer':reviewer,'decided_at':ivd.now()},created_at=ivd.now());s.add(r);emit(s,'ai_basis_judged',r.id);s.commit();return {**qa.serialized(r),'gate':gate(s,v,e)}

class DecisionInput(ivd.Actor):
    evaluation_id:str
    decision:Literal['approve','hold']
    reason:str=Field(min_length=1,max_length=3000)
    expected_token:str
@router.post('/ai-versions/{id}/decisions',status_code=201)
def decide(id:str,body:DecisionInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    reviewer=qa.qa(body.reviewer);digest=fingerprint({'version_id':id,**body.model_dump(),'reviewer':reviewer})
    with Session() as s:
        impact.guard(s);v=ivd.get(s,AIVersion,id)
        if v.creator==reviewer:raise HTTPException(403,'후보 등록자 자기 승인·보류 거부')
        old=s.scalar(select(ReleaseDecision).where(ReleaseDecision.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'검토 멱등 키 충돌')
            return {**qa.serialized(old),'reused':True}
        e=ivd.get(s,VersionEvaluation,body.evaluation_id);g=gate(s,v,e)
        if g['review_token']!=body.expected_token:raise HTTPException(409,'설정·평가·활성 기준 변경: 다시 검토하세요')
        if body.decision=='approve' and not g['can_apply']:raise HTTPException(409,{'message':'활성화 승인 보류','blockers':g['blockers']})
        r=ReleaseDecision(id=ivd.uid(),version_id=id,evaluation_id=e.id,decision=body.decision,reviewer=reviewer,reason=body.reason,snapshot={'gate':g,'version_config':copy.deepcopy(v.config),'evaluation':copy.deepcopy(e.snapshot),'decided_at':ivd.now()},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(r);emit(s,'ai_candidate_'+body.decision,r.id);s.commit();return {**qa.serialized(r),'reused':False}

def last_decision(s,id):return s.scalar(select(ReleaseDecision).where(ReleaseDecision.version_id==id).order_by(ReleaseDecision.created_at.desc(),ReleaseDecision.id.desc()).limit(1))
class ActivateInput(ivd.Actor):
    decision_id:str
    expected_active_version_id:str|None
    expected_epoch:int=Field(ge=0)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/ai-versions/{id}/activate',status_code=201)
def activate(id:str,body:ActivateInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    reviewer=qa.qa(body.reviewer);digest=fingerprint({'to_version_id':id,**body.model_dump(),'reviewer':reviewer})
    with Session() as s:
        impact.guard(s);v=ivd.get(s,AIVersion,id);scope=scope_row(s,v.product_id,v.market)
        old=s.scalar(select(VersionTransition).where(VersionTransition.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'전환 멱등 키 충돌')
            return {**qa.serialized(old),'reused':True}
        decision=ivd.get(s,ReleaseDecision,body.decision_id)
        if decision.version_id!=id or decision.decision!='approve' or not last_decision(s,id) or last_decision(s,id).id!=decision.id:raise HTTPException(409,'현재 유효한 후보 승인 필요')
        if reviewer==v.creator:raise HTTPException(403,'후보 등록자의 직접 활성화 거부')
        e=ivd.get(s,VersionEvaluation,decision.evaluation_id);g=gate(s,v,e)
        if scope.active_version_id!=body.expected_active_version_id or scope.epoch!=body.expected_epoch:raise HTTPException(409,{'message':'다른 전환이 먼저 확정됨: 다시 검토하세요','active_version_id':scope.active_version_id,'epoch':scope.epoch})
        if not g['can_apply'] or g['review_token']!=decision.snapshot['gate']['review_token'] or decision.snapshot['version_config']!=v.config:raise HTTPException(409,{'message':'승인 후 설정·평가·판단 근거 변경: 재평가 또는 재승인 필요','blockers':g['blockers']})
        return transition(s,scope,v,decision,'activate',body.reason,reviewer,idempotency_key,digest,{'approval_id':decision.id,'evaluation_id':e.id,'review_token':g['review_token']})
def transition(s,scope,target,decision,kind,reason,reviewer,key,digest,extra):
    old=scope.active_version_id;epoch=scope.epoch
    changed=s.execute(update(ActiveSetting).where(ActiveSetting.id==scope.id,ActiveSetting.epoch==epoch).values(active_version_id=target.id,epoch=epoch+1))
    if changed.rowcount!=1:raise HTTPException(409,'활성 설정 동시 변경 충돌')
    r=VersionTransition(id=ivd.uid(),scope_id=scope.id,from_version_id=old,to_version_id=target.id,decision_id=decision.id,kind=kind,epoch=epoch+1,snapshot={'from_version_id':old,'to_version_id':target.id,'to_config':copy.deepcopy(target.config),'config_hash':target.config_hash,'reviewer':reviewer,'reason':reason,'decided_at':ivd.now(),'product_id':target.product_id,'market':target.market,**extra},request_key=key,request_hash=digest,created_at=ivd.now());s.add(r);emit(s,'ai_version_'+kind,r.id);s.commit();return {**qa.serialized(r),'reused':False}
class IssueInput(ivd.Actor):
    reason:str=Field(min_length=1,max_length=3000)
    case_ids:list[str]=Field(min_length=1,max_length=100)
@router.post('/ai-active-settings/{id}/issues',status_code=201)
def issue(id:str,body:IssueInput):
    with Session() as s:
        impact.guard(s);scope=ivd.get(s,ActiveSetting,id)
        if not scope.active_version_id:raise HTTPException(409,'활성 버전 없음')
        for id in body.case_ids:same_scope(scope,ivd.get(s,qa.RegressionCase,id))
        r=VersionIssue(id=ivd.uid(),scope_id=scope.id,version_id=scope.active_version_id,snapshot={'reason':body.reason,'case_ids':sorted(set(body.case_ids)),'reporter':actor(body),'watermark':'가상 제품 · 검토용 예시'},created_at=ivd.now());s.add(r);emit(s,'ai_version_issue_reported',r.id);s.commit();return qa.serialized(r)
class RollbackInput(ivd.Actor):
    target_version_id:str
    issue_id:str
    reason:str=Field(min_length=1,max_length=3000)
    expected_active_version_id:str
    expected_epoch:int=Field(ge=0)
@router.post('/ai-active-settings/{id}/rollback',status_code=201)
def rollback(id:str,body:RollbackInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    reviewer=qa.qa(body.reviewer);digest=fingerprint({'scope_id':id,**body.model_dump(),'reviewer':reviewer})
    with Session() as s:
        impact.guard(s);scope=ivd.get(s,ActiveSetting,id);target=ivd.get(s,AIVersion,body.target_version_id);same_scope(scope,target)
        old=s.scalar(select(VersionTransition).where(VersionTransition.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'복귀 멱등 키 충돌')
            return {**qa.serialized(old),'reused':True}
        if scope.active_version_id!=body.expected_active_version_id or scope.epoch!=body.expected_epoch:raise HTTPException(409,'복귀 검토 중 활성 버전 변경')
        issue=ivd.get(s,VersionIssue,body.issue_id)
        if issue.scope_id!=scope.id or issue.version_id!=scope.active_version_id:raise HTTPException(422,'현재 활성 버전의 이슈 필요')
        decision=last_decision(s,target.id)
        if not decision or decision.decision!='approve' or not s.scalar(select(VersionTransition.id).where(VersionTransition.scope_id==scope.id,VersionTransition.to_version_id==target.id)):raise HTTPException(409,'이전에 승인·적용된 버전으로만 복귀 가능')
        e=ivd.get(s,VersionEvaluation,decision.evaluation_id);g=gate(s,target,e,check_active=False)
        if not g['can_apply'] or target.config!=decision.snapshot['version_config']:raise HTTPException(409,{'message':'복귀 대상 호환성 또는 평가 근거 확인 필요','blockers':g['blockers']})
        return transition(s,scope,target,decision,'rollback',body.reason,reviewer,idempotency_key,digest,{'issue_id':issue.id,'issue_case_ids':issue.snapshot['case_ids'],'original_approval_id':decision.id,'evaluation_id':e.id})
@router.get('/ai-active-settings')
def scopes():
    with Session() as s:return [scope_detail(s,r) for r in s.scalars(select(ActiveSetting).order_by(ActiveSetting.id))]
@router.get('/ai-active-settings/{id}')
def get_scope(id:str):
    with Session() as s:return scope_detail(s,ivd.get(s,ActiveSetting,id))
def scope_detail(s,r):return {**qa.serialized(r),'active_version':qa.serialized(ivd.get(s,AIVersion,r.active_version_id)) if r.active_version_id else None,'transitions':[qa.serialized(t) for t in s.scalars(select(VersionTransition).where(VersionTransition.scope_id==r.id).order_by(VersionTransition.epoch))],'issues':[qa.serialized(i) for i in s.scalars(select(VersionIssue).where(VersionIssue.scope_id==r.id).order_by(VersionIssue.created_at))]}
@router.get('/ai-release-policies')
def policies():
    with Session() as s:return [qa.serialized(p) for p in s.scalars(select(ReleasePolicy).order_by(ReleasePolicy.created_at))]
@router.get('/ai-active-settings/{id}/export')
def scope_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=scope_detail(s,ivd.get(s,ActiveSetting,id))
    return qa.export(data,format,'영향평가 AI 승인·활성화·복귀 이력')

def pin_active(s,product_id,market):
    """Called under the shared guard in the same transaction as job registration."""
    scope=scope_row(s,product_id,market)
    if not scope:return {'mode':'legacy-unmanaged','version_id':None,'model_id':'mock-impact-v1','prompt_revision':impact.PROMPT_VERSION}
    if not scope.active_version_id:raise HTTPException(409,'해당 제품·시장에 승인·활성화된 AI 설정이 없습니다')
    v=ivd.get(s,AIVersion,scope.active_version_id)
    if not config_ok(v) or v.config['response_schema_version']!=scope.schema_version:raise HTTPException(409,'활성 AI 설정 무결성·스키마 확인 필요')
    return {'mode':'managed','version_id':v.id,'config_hash':v.config_hash,'config':copy.deepcopy(v.config),'active_epoch_at_registration':scope.epoch}
def validate_pin(s,snap,review):
    if snap.get('mode')!='managed':return
    v=ivd.get(s,AIVersion,snap['version_id'])
    if (v.product_id,v.market)!=(review['product_id'],review['market']) or fingerprint(snap['config'])!=snap['config_hash'] or not config_ok(v) or v.config!=snap['config']:raise HTTPException(409,'작업 등록 당시 AI 설정과 원본 버전이 다름')
def managed_draft(snap,settings):
    raw=mock_response(snap,settings['config'])
    if isinstance(raw.get('items'),list):raw={'items':[{k:v for k,v in row.items() if k!='impact_item_ids'} for row in raw['items']]}
    return raw
