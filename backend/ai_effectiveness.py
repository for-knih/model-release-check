"""AI-draft CAPA effectiveness. Server clock, frozen criteria and request-level QA units."""
import copy
from datetime import datetime,timezone
from typing import Literal
from fastapi import APIRouter,Header,HTTPException
from pydantic import Field,model_validator
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,rollout,ai_incidents as incidents,ai_versions as versions,qa_feedback as qa,ivd_impact_reviews as impact,ivd_pms as pms
from .ivd_pms_models import Capa,CapaAction,CapaEvent
from .ivd_impact_review_models import ImpactReview
from .specs import fingerprint
WATERMARK='합성 데이터 · 내부 검토 기준 예시'
ERRORS=Literal['missing_impact','extra_impact','evidence_scope','unsupported_explanation']
class AIPlan(Base):
    __tablename__='ivd_ai_effectiveness_plans'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    capa_id:Mapped[str]=mapped_column(ForeignKey('ivd_capas.id'))
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    evaluation_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_version_evaluations.id'))
    family_id:Mapped[str]
    revision:Mapped[int]
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_effectiveness_plans.id'),nullable=True)
    status:Mapped[str]
    definition:Mapped[dict]=mapped_column(JSON)
    confirmation:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('capa_id','revision'),)
class AIResult(Base):
    __tablename__='ivd_ai_effectiveness_results'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_effectiveness_plans.id'))
    status:Mapped[str]
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Recurrence(Base):
    __tablename__='ivd_ai_effectiveness_recurrences'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_effectiveness_plans.id'))
    family_id:Mapped[str]
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    unit_id:Mapped[str]
    error_type:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('family_id','unit_id','error_type'),)
class Closure(Base):
    __tablename__='ivd_ai_effectiveness_closures'
    id:Mapped[str]=mapped_column(primary_key=True)
    capa_id:Mapped[str]=mapped_column(ForeignKey('ivd_capas.id'),unique=True)
    result_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_effectiveness_results.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
router=APIRouter(prefix='/ivd',tags=['AI CAPA 효과성 · 재발 감시'])
def now():return datetime.now(timezone.utc)
def stamp():return now().isoformat()
def dt(value):return datetime.fromisoformat(value.replace('Z','+00:00')).astimezone(timezone.utc)
def latest_plan(s,capa_id):return s.scalar(select(AIPlan).where(AIPlan.capa_id==capa_id).order_by(AIPlan.revision.desc()).limit(1))
def audit(s,c,who,kind,data):
    pms.capa_event(s,c,who,'ai_'+kind,copy.deepcopy(data));security.audit(s,'ai_effectiveness_'+kind,c.id)
class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
class PlanInput(Reason):
    incident_id:str
    version_id:str
    evaluation_id:str
    parent_id:str|None=None
    error_type:ERRORS='missing_impact'
    observation_start:datetime
    observation_end:datetime
    minimum_reviews:int=Field(default=5,ge=1,le=100000)
    maximum_recurrence_rate:float=Field(default=0,ge=0,le=1)
    owner:str=Field(min_length=1,max_length=100)
    @model_validator(mode='after')
    def times(self):
        if self.observation_start.utcoffset() is None or self.observation_end.utcoffset() is None:raise ValueError('시간대가 포함된 관찰 시각 필요')
        if self.observation_start>=self.observation_end:raise ValueError('관찰 시작은 종료 전이어야 합니다')
        self.observation_start=self.observation_start.astimezone(timezone.utc);self.observation_end=self.observation_end.astimezone(timezone.utc);return self
@router.post('/capas/{id}/ai-effectiveness-plans',status_code=201)
def create_plan(id:str,body:PlanInput):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);c=ivd.get(s,Capa,id);i=ivd.get(s,incidents.Incident,body.incident_id);v=ivd.get(s,versions.AIVersion,body.version_id);e=ivd.get(s,versions.VersionEvaluation,body.evaluation_id)
        incidents.same(i,c);incidents.same(i,v)
        if id not in i.snapshot['capa_ids']:raise HTTPException(422,'먼저 품질 사고에 CAPA를 연결하세요')
        if c.status=='closed':raise HTTPException(409,'종결 CAPA의 기준은 변경할 수 없습니다')
        if e.version_id!=v.id:raise HTTPException(422,'다른 수정 버전의 회귀 평가')
        if body.observation_start<=now():raise HTTPException(422,'관찰 시작 전에 계획을 등록하세요')
        previous=latest_plan(s,id)
        if previous and body.parent_id!=previous.id:raise HTTPException(409,'최신 계획을 부모로 하는 새 개정본 필요')
        if not previous and body.parent_id:raise HTTPException(422,'부모 계획 없음')
        actions=list(s.scalars(select(CapaAction).where(CapaAction.capa_id==id,CapaAction.mandatory.is_(True))))
        pending=[a.id for a in actions if not a.execution]
        if not pending:raise HTTPException(409,'필수 조치 또는 재조치 실행 전에 평가 계획을 등록하세요')
        pid=ivd.uid();p=AIPlan(id=pid,product_id=c.product_id,market=c.market,capa_id=id,incident_id=i.id,version_id=v.id,evaluation_id=e.id,family_id=previous.family_id if previous else pid,revision=previous.revision+1 if previous else 1,parent_id=body.parent_id,status='draft',definition={**body.model_dump(mode='json',exclude={'reviewer'}),'covered_action_ids':pending,'previous_definition':copy.deepcopy(previous.definition) if previous else None,'unit_rule_version':'change-market-latest-qa-v1','watermark':WATERMARK},confirmation=None,created_at=stamp());s.add(p);audit(s,c,who,'plan_registered',{'plan_id':p.id,'revision':p.revision,'reason':body.reason});s.commit();return detail(s,p)
def regression(s,p):
    v=ivd.get(s,versions.AIVersion,p.version_id);e=ivd.get(s,versions.VersionEvaluation,p.evaluation_id)
    g=versions.gate(s,v,e,check_active=False)
    required=list(s.scalars(select(incidents.Prevention).where(incidents.Prevention.incident_id==p.incident_id)))
    if not required:g['blockers'].append({'code':'incident_required_cases_missing','reason':'사고 필수 회귀 사례가 등록되지 않았습니다'})
    return {'evaluation_id':e.id,'version_id':v.id,'status':e.status,'passed':not g['blockers'],'blockers':g['blockers'],'basis_judgements':copy.deepcopy(g['judgements']),'activation_history':[qa.serialized(x) for x in s.scalars(select(versions.VersionTransition).where((versions.VersionTransition.to_version_id==v.id)|(versions.VersionTransition.from_version_id==v.id)))],'snapshot':copy.deepcopy(e.snapshot)}
@router.post('/ai-effectiveness-plans/{id}/confirm',status_code=201)
def confirm(id:str,body:Reason,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);spec=body.model_dump()|{'reviewer':who}
    with Session() as s:
        impact.guard(s);p=ivd.get(s,AIPlan,id)
        if p.confirmation:
            if p.confirmation['request_key']!=idempotency_key or p.confirmation['request_hash']!=fingerprint(spec):raise HTTPException(409,'이미 확정된 계획. 기준 변경은 새 개정본으로 등록하세요')
            return detail(s,p)
        if latest_plan(s,p.capa_id).id!=id or now()>=dt(p.definition['observation_start']):raise HTTPException(409,'최신 계획을 관찰 시작 전에 확정해야 합니다')
        reg=regression(s,p)
        if not reg['passed']:raise HTTPException(409,{'message':'필수 회귀 평가 근거 미충족','blockers':reg['blockers']})
        p.status='confirmed';p.confirmation={'reviewer':who,'decided_at':stamp(),'reason':body.reason,'definition_digest':fingerprint(p.definition),'regression':reg,'request_key':idempotency_key,'request_hash':fingerprint(spec)};audit(s,ivd.get(s,Capa,p.capa_id),who,'plan_confirmed',{'plan_id':id,'confirmation':p.confirmation});s.commit();return detail(s,p)

def aggregate(s,p):
    definition=p.definition;start=dt(definition['observation_start']);end=dt(definition['observation_end']);asof=now();groups={}
    assignments=list(s.scalars(select(rollout.Assignment).where(rollout.Assignment.product_id==p.product_id,rollout.Assignment.market==p.market,rollout.Assignment.version_id==p.version_id,rollout.Assignment.draft_id.is_not(None))))
    ids=[a.id for a in assignments];reviews={}
    for r in s.scalars(select(rollout.RolloutReview).where(rollout.RolloutReview.assignment_id.in_(ids))):
        if dt(r.created_at)<=asof:reviews.setdefault(r.assignment_id,[]).append(r)
    for a in assignments:
        if not start<=dt(a.created_at)<end or dt(a.created_at)>asof:continue
        r=ivd.get(s,ImpactReview,a.review_id);key=r.change_id+'|'+a.market;g=groups.setdefault(key,{'unit_id':key,'change_request_id':r.change_id,'assignment_ids':[],'draft_ids':[],'representative_qa':None,'qa_sort':None})
        g['assignment_ids'].append(a.id);g['draft_ids'].append(a.draft_id)
        for q in reviews.get(a.id,[]):
            rank=(dt(q.created_at),q.version,q.id)
            if g['qa_sort'] is None or rank>g['qa_sort']:
                errors=set(q.snapshot.get('error_types',[]))
                if q.mandatory_count:errors.add('missing_impact')
                if q.evidence_count:errors.add('evidence_scope')
                g['qa_sort']=rank;g['representative_qa']={'id':q.id,'revision':q.version,'assignment_id':a.id,'outcome':q.outcome,'error_types':sorted(errors),'mandatory_missing_ids':q.snapshot.get('mandatory_missing_ids',[]),'evidence_ids':q.snapshot.get('evidence_ids',[]),'reviewer':q.snapshot.get('reviewer'),'decided_at':q.created_at,'reason':q.snapshot.get('reason'),'references':copy.deepcopy(q.snapshot.get('references',{}))}
    units=[]
    for key,g in sorted(groups.items()):
        g.pop('qa_sort');g['assignment_ids'].sort();g['draft_ids'].sort();units.append(g)
    completed=[u for u in units if u['representative_qa'] and u['representative_qa']['outcome']!='hold'];errors=[u for u in completed if u['representative_qa']['outcome']=='error' and definition['error_type'] in u['representative_qa']['error_types']];n=len(completed);rate=len(errors)/n if n else None
    pending=[]
    if p.status!='confirmed':pending.append('QA 계획 미확정')
    if asof<end:pending.append('관찰 기간 미종료')
    if n<definition['minimum_reviews']:pending.append('최소 QA 검토 건수 '+str(definition['minimum_reviews'])+'건 미달')
    status='pending' if pending else 'passed' if rate is not None and rate<=definition['maximum_recurrence_rate'] else 'failed'
    return {'watermark':WATERMARK,'plan_id':p.id,'plan_revision':p.revision,'product_id':p.product_id,'market':p.market,'version_id':p.version_id,'observation_start':start.isoformat(),'observation_end':end.isoformat(),'period_ended':asof>=end,'target_request_count':len(units),'qa_completed_count':n,'unreviewed_count':len(units)-n,'recurrence_count':len(errors),'recurrence_denominator':n,'recurrence_rate':rate,'rate_label':'산출 불가' if rate is None else str(round(rate*100,2))+'%','status':status,'status_label':{'pending':'평가 대기','passed':'기준 충족','failed':'기준 미달'}[status],'pending_reasons':pending,'units':units,'unit_rule_version':definition['unit_rule_version']}

def signal(s,p,data,who):
    for u in data['units']:
        q=u['representative_qa']
        if not q or q['outcome']!='error' or not q['mandatory_missing_ids']:continue
        old=s.scalar(select(Recurrence).where(Recurrence.family_id==p.family_id,Recurrence.unit_id==u['unit_id'],Recurrence.error_type=='missing_impact'))
        if old:continue
        a=ivd.get(s,rollout.Assignment,q['assignment_id']);stop=None
        if a.plan_id and a.treatment=='candidate':
            plan=ivd.get(s,rollout.RolloutPlan,a.plan_id)
            if plan.state=='active':stop=rollout.stop_plan(s,plan,'효과성 감시 중 QA 필수 누락 재발','effect-stop-'+p.family_id+'-'+fingerprint(u['unit_id']),q['mandatory_missing_ids']).id
        rec=Recurrence(id=ivd.uid(),plan_id=p.id,family_id=p.family_id,incident_id=p.incident_id,unit_id=u['unit_id'],error_type='missing_impact',snapshot={'unit':copy.deepcopy(u),'stop_event_id':stop,'reviewer':who,'action':'사고 재검토 필요','status':'open'},created_at=stamp());s.add(rec)
        i=ivd.get(s,incidents.Incident,p.incident_id);incidents.event(s,i,'effectiveness_recurrence','effect-recurrence-'+rec.id,{'recurrence_id':rec.id,'plan_id':p.id,'unit_id':u['unit_id'],'qa_review_id':q['id'],'stop_event_id':stop})
class Evaluate(Reason):pass
@router.post('/ai-effectiveness-plans/{id}/evaluate',status_code=201)
def evaluate(id:str,body:Evaluate):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);p=ivd.get(s,AIPlan,id)
        if p.status!='confirmed':raise HTTPException(409,'관찰 시작 전 QA 계획 확정 필요')
        data=aggregate(s,p);signal(s,p,data,who);c=ivd.get(s,Capa,p.capa_id)
        actions=[qa.serialized(a) for a in s.scalars(select(CapaAction).where(CapaAction.capa_id==c.id))];reg=regression(s,p)
        snapshot={'metrics':data,'plan':qa.serialized(p),'actions':actions,'regression':reg,'reviewer':who,'reason':body.reason,'decision_at':stamp(),'watermark':WATERMARK}
        signature=fingerprint({'metrics':data,'plan':qa.serialized(p),'actions':actions,'regression':reg,'reason':body.reason,'reviewer':who})
        old=s.scalar(select(AIResult).where(AIResult.signature==signature))
        if old:s.commit();return qa.serialized(old)
        row=AIResult(id=ivd.uid(),plan_id=id,status=data['status'],signature=signature,snapshot=snapshot,created_at=stamp());s.add(row);audit(s,c,who,'evaluated',{'result_id':row.id,'plan_id':id,'status':row.status});s.commit();return qa.serialized(row)

def closure_blockers(s,c):
    p=latest_plan(s,c.id)
    if not p:return []
    data=aggregate(s,p);blocks=[]
    if data['status']!='passed':blocks.append({'id':p.id,'reason':data['status_label'],'details':data['pending_reasons']})
    reg=regression(s,p)
    if not reg['passed']:blocks.append({'id':p.evaluation_id,'reason':'수정 버전 필수 회귀 평가 미충족','details':reg['blockers']})
    result=s.scalar(select(AIResult).where(AIResult.plan_id==p.id).order_by(AIResult.created_at.desc()).limit(1))
    if not result or result.status!='passed' or result.snapshot['metrics']!=data:blocks.append({'id':result.id if result else p.id,'reason':'현재 QA 판정을 반영한 통과 평가 확정 필요'})
    if result and result.snapshot['regression']!=reg:blocks.append({'id':result.id,'reason':'회귀·근거 판단·버전 적용 이력 변경: 새 평가 확정 필요'})
    return blocks
class CloseInput(Reason):result_id:str
@router.post('/capas/{id}/ai-effectiveness-close',status_code=201)
def close(id:str,body:CloseInput,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);digest=fingerprint({'capa_id':id,**body.model_dump(),'reviewer':who})
    with Session() as s:
        impact.guard(s);c=ivd.get(s,Capa,id);s.refresh(c,with_for_update=True)
        owner=s.get(security.Ownership,id)
        if owner and owner.actor==who:raise HTTPException(403,'Self approval is forbidden')
        old=s.scalar(select(Closure).where(Closure.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'종결 요청 키 충돌')
            return qa.serialized(old)
        if c.status=='closed':raise HTTPException(409,'이미 종결한 CAPA')
        pending=pms.capa_blockers(s,c);p=latest_plan(s,id);r=ivd.get(s,AIResult,body.result_id)
        if not p or r.plan_id!=p.id or r.status!='passed':pending.append({'id':body.result_id,'reason':'최신 계획의 통과 평가 근거 필요'})
        if p and r.plan_id==p.id and (r.snapshot['metrics']!=aggregate(s,p) or r.snapshot['regression']!=regression(s,p)):pending.append({'id':r.id,'reason':'선택한 평가 이후 QA 판정 또는 회귀 근거가 변경됨'})
        if pending:raise HTTPException(409,{'message':'AI CAPA 종결 제한','blockers':pending})
        snapshot={'reviewer':who,'reason':body.reason,'decided_at':stamp(),'result_id':r.id,'plan_id':p.id,'plan_revision':p.revision,'incident_id':p.incident_id,'version_id':p.version_id,'metrics':copy.deepcopy(r.snapshot['metrics']),'watermark':WATERMARK};c.status='closed';c.closed_review=snapshot
        row=Closure(id=ivd.uid(),capa_id=id,result_id=r.id,request_key=idempotency_key,request_hash=digest,snapshot=snapshot);s.add(row);audit(s,c,who,'closed',snapshot);s.commit();return qa.serialized(row)

def detail(s,p):
    return {**qa.serialized(p),'live':aggregate(s,p),'results':[qa.serialized(r) for r in s.scalars(select(AIResult).where(AIResult.plan_id==p.id).order_by(AIResult.created_at))],'recurrences':[qa.serialized(r) for r in s.scalars(select(Recurrence).where(Recurrence.family_id==p.family_id))],'watermark':WATERMARK}
@router.get('/ai-effectiveness-plans')
def listing():
    with Session() as s:return [detail(s,p) for p in s.scalars(select(AIPlan).order_by(AIPlan.created_at))]
@router.get('/ai-effectiveness-plans/{id}')
def get(id:str):
    with Session() as s:return detail(s,ivd.get(s,AIPlan,id))
def capa_report(s,c):
    return {'capa_id':c.id,'product_id':c.product_id,'market':c.market,'status':c.status,'closure_decision':c.closed_review,'plans':[detail(s,p) for p in s.scalars(select(AIPlan).where(AIPlan.capa_id==c.id).order_by(AIPlan.revision))],'actions':[qa.serialized(a) for a in s.scalars(select(CapaAction).where(CapaAction.capa_id==c.id))],'watermark':WATERMARK}
@router.get('/capas/{id}/ai-effectiveness/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=capa_report(s,ivd.get(s,Capa,id))
    return qa.export(data,format,'AI CAPA 효과성 · '+WATERMARK)
@router.post('/ai-incidents/{id}/capas',status_code=201)
def create_incident_capa(id:str,body:pms.CapaInput):
    with Session() as s:
        impact.guard(s);i=ivd.get(s,incidents.Incident,id)
        if i.status=='closed':raise HTTPException(409,'종결 사고를 재개한 뒤 CAPA를 등록하세요')
        c=Capa(id=ivd.uid(),product_id=i.product_id,market=i.market,problem_type=i.snapshot['error_type'],title=body.title,owner=body.owner,due_date=body.due_date.isoformat(),status='open',closed_review=None,created_at=stamp());s.add(c);s.flush();i.snapshot={**i.snapshot,'capa_ids':i.snapshot['capa_ids']+[c.id]};audit(s,c,security.actor() or body.reviewer,'created_from_incident',{'incident_id':i.id});s.commit();return pms.capa_detail(s,c)
