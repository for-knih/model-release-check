"""QA-governed limited rollout: immutable routing, atomic stop and draft reassessment."""
import copy,hashlib
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from pydantic import Field,model_validator
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func,case,and_,or_,false
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,ai_versions as versions,shadow,ivd_impact_reviews as impact
from .ivd_impact_review_models import ImpactReview,ImpactDraft,ImpactReviewFinal
from .specs import fingerprint

class ReviewerGroup(Base):
    __tablename__='ivd_rollout_groups'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    name:Mapped[str]
class GroupMember(Base):
    __tablename__='ivd_rollout_group_members'
    group_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_groups.id'),primary_key=True)
    account_id:Mapped[str]=mapped_column(ForeignKey('security_accounts.id'),primary_key=True)
class QualityCriteria(Base):
    __tablename__='ivd_rollout_criteria'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    version:Mapped[int]
    config:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('product_id','market','version'),)
class RolloutPlan(Base):
    __tablename__='ivd_rollout_plans'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    work_scope:Mapped[str]
    baseline_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    candidate_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    approval_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_release_decisions.id'))
    shadow_report_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_reports.id'))
    state:Mapped[str]
    current_revision:Mapped[int]
    creator:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class PlanRevision(Base):
    __tablename__='ivd_rollout_revisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_plans.id'))
    version:Mapped[int]
    config:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('plan_id','version'),)
class RolloutSlot(Base):
    __tablename__='ivd_rollout_slots'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    work_scope:Mapped[str]
    plan_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rollout_plans.id'),nullable=True)
    epoch:Mapped[int]
    __table_args__=(UniqueConstraint('product_id','market','work_scope'),)
class Assignment(Base):
    __tablename__='ivd_rollout_assignments'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    plan_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rollout_plans.id'),nullable=True)
    revision_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rollout_revisions.id'),nullable=True)
    account_id:Mapped[str]=mapped_column(ForeignKey('security_accounts.id'))
    review_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_reviews.id'))
    job_id:Mapped[str]=mapped_column(ForeignKey('security_ai_jobs.id'),unique=True)
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    group_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rollout_groups.id'),nullable=True)
    reviewer_id:Mapped[str|None]=mapped_column(ForeignKey('security_accounts.id'),nullable=True)
    treatment:Mapped[str]
    disposition:Mapped[str]
    draft_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_impact_drafts.id'),nullable=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('account_id','request_key'),)
class RolloutReview(Base):
    __tablename__='ivd_rollout_reviews'
    id:Mapped[str]=mapped_column(primary_key=True)
    assignment_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_assignments.id'))
    version:Mapped[int]
    outcome:Mapped[str]
    has_errors:Mapped[bool]
    mandatory_count:Mapped[int]
    evidence_count:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('assignment_id','version'),)
class RolloutEvent(Base):
    __tablename__='ivd_rollout_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_plans.id'))
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
class RolloutComparison(Base):
    __tablename__='ivd_rollout_comparisons'
    id:Mapped[str]=mapped_column(primary_key=True)
    assignment_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_assignments.id'),unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Regeneration(Base):
    __tablename__='ivd_rollout_regenerations'
    id:Mapped[str]=mapped_column(primary_key=True)
    source_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_assignments.id'))
    target_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_assignments.id'),unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
class RolloutIssue(Base):
    __tablename__='ivd_rollout_issues'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_rollout_plans.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    state:Mapped[str]
    created_at:Mapped[str]
router=APIRouter(prefix='/ivd',tags=['AI 제한 적용 · 중단 · 재검토'])

def slot_for(s,pid,market):return s.scalar(select(RolloutSlot).where(RolloutSlot.product_id==pid,RolloutSlot.market==market,RolloutSlot.work_scope=='impact_draft'))
def revision(s,p):return s.scalar(select(PlanRevision).where(PlanRevision.plan_id==p.id,PlanRevision.version==p.current_revision))
def actor(body):return security.actor() or body.reviewer
def emit(s,kind,id):security.audit(s,kind,id)
def pin(v):return {'mode':'managed','version_id':v.id,'config_hash':v.config_hash,'config':copy.deepcopy(v.config)}
def independent(s,p,body):
    user=qa.qa(body.reviewer)
    if user==ivd.get(s,versions.AIVersion,p.candidate_id).creator:raise HTTPException(403,'후보 등록자는 제한 적용 시작·확대를 승인할 수 없습니다')
    return user
class GroupInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    name:str=Field(min_length=1,max_length=100)
@router.post('/rollout-groups',status_code=201)
def group_create(body:GroupInput):
    qa.qa(body.reviewer)
    with Session() as s:
        ivd.get(s,versions.Product,body.product_id);g=ReviewerGroup(id=ivd.uid(),product_id=body.product_id,market=body.market,name=body.name);s.add(g);emit(s,'rollout_group_created',g.id);s.commit();return qa.serialized(g)
class MemberInput(ivd.Actor):account_id:str
@router.post('/rollout-groups/{id}/members',status_code=201)
def member_add(id:str,body:MemberInput):
    qa.qa(body.reviewer)
    with Session() as s:
        g=ivd.get(s,ReviewerGroup,id);user=s.get(security.Account,body.account_id)
        if not user or not user.active or 'qa' not in user.roles:raise HTTPException(422,'활성 QA 계정 필요')
        security.scope(user,g.product_id,g.market)
        if not s.get(GroupMember,(id,user.id)):s.add(GroupMember(group_id=id,account_id=user.id));emit(s,'rollout_group_member_added',id);s.commit()
        return {'group_id':id,'account_id':user.id}
class CriteriaInput(GroupInput):
    maximum_failure_rate:float=Field(default=.2,ge=0,le=1)
    maximum_qa_error_rate:float=Field(default=.1,ge=0,le=1)
    required_kinds:list[Literal['document','distribution_plan','lot_application']]=Field(default_factory=lambda:['lot_application'],min_length=1,max_length=3)
@router.post('/rollout-criteria',status_code=201)
def criteria_create(body:CriteriaInput):
    qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);ivd.get(s,versions.Product,body.product_id);n=(s.scalar(select(func.max(QualityCriteria.version)).where(QualityCriteria.product_id==body.product_id,QualityCriteria.market==body.market)) or 0)+1
        c=QualityCriteria(id=ivd.uid(),product_id=body.product_id,market=body.market,version=n,config=body.model_dump(exclude={'reviewer'}));s.add(c);emit(s,'rollout_criteria_created',c.id);s.commit();return qa.serialized(c)
class PlanInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    baseline_id:str
    candidate_id:str
    approval_id:str
    shadow_report_id:str
    criteria_id:str
    group_ids:list[str]=Field(min_length=1,max_length=30)
    rate_basis_points:int=Field(default=1000,ge=1,le=10000)
    minimum_reviews:int=Field(default=5,ge=1,le=10000)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/rollout-plans',status_code=201)
def create_plan(body:PlanInput):
    with Session() as s:
        impact.guard(s);base=ivd.get(s,versions.AIVersion,body.baseline_id);candidate=ivd.get(s,versions.AIVersion,body.candidate_id);criteria=ivd.get(s,QualityCriteria,body.criteria_id)
        for value in (base,candidate,criteria):
            if (value.product_id,value.market)!=(body.product_id,body.market):raise HTTPException(422,'계획 제품·시장 불일치')
        for id in body.group_ids:versions.same_scope(candidate,ivd.get(s,ReviewerGroup,id))
        approval=ivd.get(s,versions.ReleaseDecision,body.approval_id);report=ivd.get(s,shadow.ShadowReport,body.shadow_report_id)
        if approval.version_id!=candidate.id:raise HTTPException(422,'다른 후보 승인 근거')
        p=RolloutPlan(id=ivd.uid(),product_id=body.product_id,market=body.market,work_scope='impact_draft',baseline_id=base.id,candidate_id=candidate.id,approval_id=approval.id,shadow_report_id=report.id,state='draft',current_revision=1,creator=actor(body),snapshot={'baseline_settings':pin(base),'candidate_settings':pin(candidate),'criteria':qa.serialized(criteria),'reason':body.reason,'watermark':'합성 데이터 · 모의 평가'},created_at=ivd.now());s.add(p);s.flush()
        r=PlanRevision(id=ivd.uid(),plan_id=p.id,version=1,config={'group_ids':sorted(set(body.group_ids)),'rate_basis_points':body.rate_basis_points,'minimum_reviews':body.minimum_reviews,'criteria_id':criteria.id,'reason':body.reason,'proposed_by':actor(body)},created_at=ivd.now());s.add(r)
        if not slot_for(s,p.product_id,p.market):s.add(RolloutSlot(id=ivd.uid(),product_id=p.product_id,market=p.market,work_scope='impact_draft',plan_id=None,epoch=0))
        emit(s,'rollout_plan_registered',p.id);s.commit();return plan_detail(s,p)

def metrics(s,p):
    latest=select(RolloutReview.id).where(RolloutReview.assignment_id==Assignment.id).order_by(RolloutReview.version.desc()).limit(1).correlate(Assignment).scalar_subquery()
    reviewed=and_(RolloutReview.id.is_not(None),RolloutReview.outcome!='hold')
    stmt=select(Assignment.treatment,func.count(Assignment.id),func.sum(case((security.AIJob.status.in_(['succeeded','failed']),1),else_=0)),func.sum(case((security.AIJob.status=='failed',1),else_=0)),func.sum(case((reviewed,1),else_=0)),func.sum(case((and_(reviewed,RolloutReview.has_errors),1),else_=0)),func.sum(case((reviewed,RolloutReview.mandatory_count),else_=0)),func.sum(case((reviewed,RolloutReview.evidence_count),else_=0)),func.sum(case((security.AIJob.status=='cancelled',1),else_=0))).select_from(Assignment).join(security.AIJob,security.AIJob.id==Assignment.job_id).outerjoin(RolloutReview,RolloutReview.id==latest).where(Assignment.plan_id==p.id).group_by(Assignment.treatment)
    rows=[]
    for treatment,n,executed,failed,qa_n,errors,mandatory,evidence,cancelled in s.execute(stmt):rows.append({'treatment':treatment,'assigned_count':n,'execution_denominator':int(executed or 0),'execution_failed_count':int(failed or 0),'execution_failure_rate':failed/executed if executed else None,'qa_review_denominator':int(qa_n or 0),'qa_error_count':int(errors or 0),'qa_error_rate':errors/qa_n if qa_n else None,'mandatory_missing_count':int(mandatory or 0),'evidence_error_count':int(evidence or 0),'cancelled_count':int(cancelled or 0)})
    return rows

def preflight(s,p):
    blocks=[]
    def block(code,reason):blocks.append({'code':code,'reason':reason})
    v=ivd.get(s,versions.AIVersion,p.candidate_id);base=ivd.get(s,versions.AIVersion,p.baseline_id);scope=versions.scope_row(s,p.product_id,p.market);decision=ivd.get(s,versions.ReleaseDecision,p.approval_id);e=ivd.get(s,versions.VersionEvaluation,decision.evaluation_id)
    if not scope or scope.active_version_id!=p.baseline_id:block('baseline_not_active','기준 버전이 현재 활성 버전과 다름')
    if p.snapshot['candidate_settings']['config']!=v.config or not versions.config_ok(v) or p.snapshot['baseline_settings']['config']!=base.config or not versions.config_ok(base):block('settings_changed','계획·평가 당시 설정과 다름: 새 후보와 재평가 필요')
    g=versions.gate(s,v,e)
    if decision.decision!='approve' or versions.last_decision(s,v.id).id!=decision.id or not g['can_apply'] or g['review_token']!=decision.snapshot['gate']['review_token']:block('regression_or_approval_pending','필수 회귀 평가·근거 판단·현재 승인 재확인 필요')
    report=ivd.get(s,shadow.ShadowReport,p.shadow_report_id);snapshot=report.snapshot;policy=snapshot['policy']
    if policy['candidate_id']!=v.id or policy['config']['candidate_settings']['config']!=v.config:block('shadow_candidate_mismatch','후보 설정과 섀도 검토 설정 불일치')
    groups=[x for x in snapshot['summary']['groups'] if x['baseline_version_id']==base.id]
    if not groups or any(x['quality_status']!='기준 충족' or x['failure_rate_status']!='기준 충족' for x in groups):block('shadow_quality_pending','확정된 섀도 품질 기준 미충족 또는 표본 부족')
    compares=[x for x in snapshot['comparisons'] if x['baseline_version_id']==base.id and x['selected']]
    approved=[x for x in compares if x['comparison'] and x['qa_review'] and x['qa_review']['verdict'] in ('equal','candidate_preferred')]
    if len(approved)<policy['config']['minimum_samples'] or len(approved)!=len(compares):block('shadow_qa_pending','섀도 QA 검토가 미완료·기준 우세·판단 보류임')
    for x in compares:shadow.check_input(s,ivd.get(s,shadow.ShadowRequest,x['id']))
    return blocks

def assessment(s,p):
    r=revision(s,p);counts=metrics(s,p);candidate=next((x for x in counts if x['treatment']=='candidate'),None);blocks=preflight(s,p)
    if not candidate or candidate['qa_review_denominator']<r.config['minimum_reviews']:blocks.append({'code':'insufficient_reviews','reason':'후보 QA 최소 검토 '+str(r.config['minimum_reviews'])+'건 미달'})
    if candidate:
        criteria=p.snapshot['criteria']['config']
        if candidate['execution_failure_rate'] is not None and candidate['execution_failure_rate']>criteria['maximum_failure_rate']:blocks.append({'code':'execution_failure_rate','reason':'실행 실패율 기준 초과'})
        if candidate['qa_error_rate'] is not None and candidate['qa_error_rate']>criteria['maximum_qa_error_rate']:blocks.append({'code':'qa_error_rate','reason':'QA 오류율 기준 초과'})
        if candidate['mandatory_missing_count']:blocks.append({'code':'mandatory_missing','reason':'QA가 필수 영향 항목 누락을 확정함'})
    if p.state!='active':blocks.append({'code':'plan_not_active','reason':'활성 계획이 아님'})
    return {'can_expand':not blocks,'status':'확대 검토 가능' if not blocks else '확대 판단 보류','blockers':blocks,'metrics':counts}
def plan_detail(s,p):
    revisions=[qa.serialized(x) for x in s.scalars(select(PlanRevision).where(PlanRevision.plan_id==p.id).order_by(PlanRevision.version))];a=assessment(s,p);slot=slot_for(s,p.product_id,p.market)
    data={**qa.serialized(p),'revisions':revisions,'assessment':a,'slot':qa.serialized(slot) if slot else None,'events':[qa.serialized(x) for x in s.scalars(select(RolloutEvent).where(RolloutEvent.plan_id==p.id).order_by(RolloutEvent.created_at))]};data['review_token']=fingerprint({'state':p.state,'revision':p.current_revision,'assessment':a,'slot':data['slot'],'settings':p.snapshot});return data
@router.get('/rollout-plans/{id}')
def get_plan(id:str):
    with Session() as s:return plan_detail(s,ivd.get(s,RolloutPlan,id))
@router.get('/rollout-plans')
def plans():
    with Session() as s:return [plan_detail(s,p) for p in s.scalars(select(RolloutPlan).order_by(RolloutPlan.created_at))]

class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
class StartInput(Reason):expected_token:str
class ExpandInput(StartInput):
    rate_basis_points:int=Field(ge=1,le=10000)
    group_ids:list[str]|None=Field(default=None,max_length=30)
def old_event(s,key,digest):
    old=s.scalar(select(RolloutEvent).where(RolloutEvent.request_key==key))
    if old and old.request_hash!=digest:raise HTTPException(409,'계획 이벤트 멱등 키 충돌')
    return old
def event(s,p,kind,key,spec):
    row=RolloutEvent(id=ivd.uid(),plan_id=p.id,kind=kind,snapshot=copy.deepcopy(spec),request_key=key,request_hash=fingerprint(spec),created_at=ivd.now());s.add(row);emit(s,'rollout_'+kind,row.id);return row
@router.post('/rollout-plans/{id}/start',status_code=201)
def start(id:str,body:StartInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    with Session() as s:
        impact.guard(s);p=ivd.get(s,RolloutPlan,id);reviewer=independent(s,p,body);spec={'plan_id':id,**body.model_dump(),'reviewer':reviewer};old=old_event(s,idempotency_key,fingerprint(spec))
        if old:return qa.serialized(old)
        detail=plan_detail(s,p);slot=slot_for(s,p.product_id,p.market)
        if detail['review_token']!=body.expected_token:raise HTTPException(409,'계획 또는 평가 근거가 변경됨')
        blocks=preflight(s,p)
        if p.state!='draft' or slot.plan_id is not None:blocks.append({'code':'scope_conflict','reason':'동일 범위의 계획이 진행·중단 후 재검토 중','plan_id':slot.plan_id})
        if blocks:raise HTTPException(409,{'message':'제한 적용 시작 차단','blockers':blocks})
        p.state='active';slot.plan_id=p.id;slot.epoch+=1;row=event(s,p,'started',idempotency_key,spec);s.commit();return qa.serialized(row)
@router.post('/rollout-plans/{id}/expand',status_code=201)
def expand(id:str,body:ExpandInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    with Session() as s:
        impact.guard(s);p=ivd.get(s,RolloutPlan,id);reviewer=independent(s,p,body);spec={'plan_id':id,**body.model_dump(),'reviewer':reviewer};old=old_event(s,idempotency_key,fingerprint(spec))
        if old:return qa.serialized(old)
        detail=plan_detail(s,p)
        if detail['review_token']!=body.expected_token:raise HTTPException(409,'확대 판단 근거 변경: 새로 조회하세요')
        if not detail['assessment']['can_expand']:raise HTTPException(409,detail['assessment'])
        previous=revision(s,p)
        if body.rate_basis_points<=previous.config['rate_basis_points']:raise HTTPException(422,'비율 확대만 허용합니다. 축소 대신 중단 검토를 사용하세요')
        groups=body.group_ids if body.group_ids is not None else previous.config['group_ids']
        if not set(previous.config['group_ids'])<=set(groups):raise HTTPException(422,'기존 대상 그룹을 제거할 수 없습니다')
        for gid in groups:versions.same_scope(p,ivd.get(s,ReviewerGroup,gid))
        p.current_revision+=1;new=PlanRevision(id=ivd.uid(),plan_id=id,version=p.current_revision,config={**copy.deepcopy(previous.config),'rate_basis_points':body.rate_basis_points,'group_ids':sorted(set(groups)),'approved_by':reviewer,'reason':body.reason,'approval_metrics':detail['assessment']},created_at=ivd.now());s.add(new);row=event(s,p,'expanded',idempotency_key,spec);s.commit();return {**qa.serialized(row),'revision':qa.serialized(new)}
class JobInput(ivd.Actor):
    request_id:str=Field(min_length=1,max_length=150)
    group_id:str|None=None
    assigned_reviewer_id:str|None=None

def assign(s,user,r,key,group_id=None,reviewer_id=None,force_settings=None):
    spec={'review_id':r.id,'group_id':group_id,'reviewer_id':reviewer_id,'force_settings':force_settings};digest=fingerprint(spec)
    old=s.scalar(select(Assignment).where(Assignment.account_id==user.id,Assignment.request_key==key))
    if old:
        if old.request_hash!=digest:raise HTTPException(409,'배정 멱등 키 충돌')
        return old
    slot=slot_for(s,r.snapshot['product_id'],r.market);p=s.get(RolloutPlan,slot.plan_id) if slot and slot.plan_id else None
    rev=revision(s,p) if p else None;settings=force_settings or versions.pin_active(s,r.snapshot['product_id'],r.market);treatment='baseline'
    if p and not force_settings:
        settings=copy.deepcopy(p.snapshot['baseline_settings'])
        if group_id:
            group=ivd.get(s,ReviewerGroup,group_id);versions.same_scope(p,group)
            member=s.get(GroupMember,(group_id,reviewer_id or ''));reviewer=s.get(security.Account,reviewer_id or '')
            if not member or not reviewer or not reviewer.active or 'qa' not in reviewer.roles:raise HTTPException(422,'대상 그룹의 활성 QA 담당자 필요')
            security.scope(reviewer,p.product_id,p.market)
        bucket=int(hashlib.sha256((key+rev.id).encode()).hexdigest()[:8],16)%10000
        if p.state=='active' and group_id in rev.config['group_ids'] and bucket<rev.config['rate_basis_points']:settings=copy.deepcopy(p.snapshot['candidate_settings']);treatment='candidate'
    job=security.AIJob(id=ivd.uid(),account_id=user.id,review_id=r.id,version_id=settings['version_id'],settings_snapshot=settings,status='queued',result=None);s.add(job);s.flush()
    a=Assignment(id=ivd.uid(),product_id=r.snapshot['product_id'],market=r.market,plan_id=p.id if p else None,revision_id=rev.id if rev else None,account_id=user.id,review_id=r.id,job_id=job.id,version_id=settings['version_id'],group_id=group_id,reviewer_id=reviewer_id,treatment=treatment,disposition='queued',draft_id=None,snapshot={'input':copy.deepcopy(r.snapshot),'settings':copy.deepcopy(settings),'watermark':'합성 데이터 · 모의 평가'},request_key=key,request_hash=digest,created_at=ivd.now());s.add(a);emit(s,'rollout_assigned',a.id);return a
@router.post('/impact-reviews/{id}/rollout-jobs',status_code=202)
def enqueue(id:str,body:JobInput):
    user=security.principal.get()
    if not user:raise HTTPException(401,'인증 필요')
    security.permission(user,'author')
    with Session() as s:
        impact.guard(s);a=assign(s,user,ivd.get(s,ImpactReview,id),body.request_id,body.group_id,body.assigned_reviewer_id);s.commit();return qa.serialized(a)
def for_job(s,id):return s.scalar(select(Assignment).where(Assignment.job_id==id))
def frozen_for_job(s,id):
    a=for_job(s,id);return copy.deepcopy(a.snapshot['input']) if a else None

def store_result(s,job_id,result):
    a=for_job(s,job_id) if job_id else None
    if not a:return None
    p=s.get(RolloutPlan,a.plan_id) if a.plan_id else None
    if a.treatment=='candidate' and p.state!='active':
        if not s.scalar(select(RolloutComparison.id).where(RolloutComparison.assignment_id==a.id)):s.add(RolloutComparison(id=ivd.uid(),assignment_id=a.id,snapshot=copy.deepcopy(result),created_at=ivd.now()))
        a.disposition='comparison_only';job=s.get(security.AIJob,job_id);job.status='succeeded';job.result={**result,'comparison_only':True};emit(s,'rollout_result_quarantined',a.id);return {'assignment_id':a.id,**job.result}
    return None

def completed(s,job_id,d):
    a=for_job(s,job_id) if job_id else None
    if a:
        a.draft_id=d.id;a.disposition='generated';job=s.get(security.AIJob,job_id);job.status='failed' if d.snapshot['status']=='failed' else 'succeeded';job.result={'id':d.id,**d.snapshot}

def stop_plan(s,p,reason,key,case_ids):
    spec={'plan_id':p.id,'reason':reason,'case_ids':sorted(case_ids)};old=old_event(s,key,fingerprint(spec))
    if old:return old
    if p.state not in ('active','stopped'):raise HTTPException(409,'진행 중인 계획만 중단 가능')
    p.state='stopped';affected=[]
    for a in s.scalars(select(Assignment).where(Assignment.plan_id==p.id,Assignment.treatment=='candidate')):
        job=s.get(security.AIJob,a.job_id)
        if job.status=='queued':job.status='cancelled';a.disposition='cancelled_before_start'
        elif job.status=='running':a.disposition='comparison_only_pending'
        elif a.draft_id:
            final=s.scalar(select(ImpactReviewFinal).where(ImpactReviewFinal.review_id==a.review_id))
            linked=final and any(x.get('draft_id')==a.draft_id for x in final.snapshot.get('decisions',{}).values())
            a.disposition='finalized_before_stop' if linked else 'needs_review'
        affected.append({'assignment_id':a.id,'draft_id':a.draft_id,'disposition':a.disposition,'decisions':copy.deepcopy(s.get(ImpactReview,a.review_id).decisions)})
    issue=RolloutIssue(id=ivd.uid(),plan_id=p.id,state='open',snapshot={'reason':reason,'case_ids':case_ids,'affected':affected},created_at=ivd.now());s.add(issue)
    return event(s,p,'stopped',key,spec|{'affected':affected})
@router.post('/rollout-plans/{id}/stop',status_code=201)
def stop(id:str,body:Reason,idempotency_key:str=Header(min_length=1)):
    qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);p=ivd.get(s,RolloutPlan,id)
        old=s.scalar(select(RolloutEvent).where(RolloutEvent.request_key==idempotency_key))
        if old:
            if old.plan_id!=id or old.snapshot['reason']!=body.reason:raise HTTPException(409,'중단 키 충돌')
            return qa.serialized(old)
        row=stop_plan(s,p,body.reason,idempotency_key,[]);s.commit();return qa.serialized(row)
class ReviewInput(Reason):
    error_types:list[Literal['missing_impact','extra_impact','evidence_scope','unsupported_explanation']]=Field(default_factory=list,max_length=4)
    outcome:Literal['pass','error','hold']
    mandatory_missing_ids:list[str]=Field(default_factory=list)
    evidence_error_ids:list[str]=Field(default_factory=list)
    evidence_ids:list[str]=Field(min_length=1)
@router.post('/rollout-assignments/{id}/reviews',status_code=201)
def review_assignment(id:str,body:ReviewInput,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer);spec={'assignment_id':id,**body.model_dump(),'reviewer':who}
    if not body.error_types:spec.pop('error_types')
    if body.outcome=='error' and not (body.error_types or body.mandatory_missing_ids or body.evidence_error_ids):raise HTTPException(422,'확인한 오류 유형을 지정하세요')
    if (body.error_types or body.mandatory_missing_ids or body.evidence_error_ids) and body.outcome!='error':raise HTTPException(422,'확인한 오류는 error 판정과 함께 등록하세요')
    digest=fingerprint(spec)
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Assignment,id);old=s.scalar(select(RolloutReview).where(RolloutReview.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'검토 키 충돌')
            return qa.serialized(old)
        if not a.draft_id:raise HTTPException(409,'업무 초안 완료 후 검토 가능')
        snap=a.snapshot['input'];allowed=set(snap['allowed_evidence']);universe=qa.universe(snap)
        if not set(body.evidence_ids)<=allowed or not set(body.mandatory_missing_ids)<=set(universe):raise HTTPException(422,'검토 범위 밖 근거·항목')
        required={rec['id'] for doc in snap['candidates'] for rec in doc['linked_records'] if rec['kind'] in (ivd.get(s,RolloutPlan,a.plan_id).snapshot['criteria']['config']['required_kinds'] if a.plan_id else [])}
        if a.plan_id and 'document' in ivd.get(s,RolloutPlan,a.plan_id).snapshot['criteria']['config']['required_kinds']:required|={doc['document_revision_id'] for doc in snap['candidates']}
        if not a.plan_id:required=qa.universe(snap)
        if not set(body.mandatory_missing_ids)<=required:raise HTTPException(422,'정책 필수 항목만 필수 누락으로 판정 가능')
        n=(s.scalar(select(func.max(RolloutReview.version)).where(RolloutReview.assignment_id==id)) or 0)+1
        row=RolloutReview(id=ivd.uid(),assignment_id=id,version=n,outcome=body.outcome,has_errors=body.outcome=='error',mandatory_count=len(body.mandatory_missing_ids),evidence_count=len(body.evidence_error_ids),snapshot=spec|{'references':copy.deepcopy(snap['allowed_evidence'])},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(row)
        if a.treatment=='candidate' and body.mandatory_missing_ids:stop_plan(s,ivd.get(s,RolloutPlan,a.plan_id),body.reason,'qa-stop-'+row.id,body.mandatory_missing_ids)
        s.flush()
        from . import ai_effectiveness
        for monitor in s.scalars(select(ai_effectiveness.AIPlan).where(ai_effectiveness.AIPlan.product_id==a.product_id,ai_effectiveness.AIPlan.market==a.market,ai_effectiveness.AIPlan.version_id==a.version_id,ai_effectiveness.AIPlan.status=='confirmed')):
            ai_effectiveness.signal(s,monitor,ai_effectiveness.aggregate(s,monitor),who)
        emit(s,'rollout_qa_reviewed',row.id);s.commit();return qa.serialized(row)
@router.get('/rollout-assignments')
def assignments(product_id:str,market:Literal['KR','EU'],version_id:str|None=None):
    with Session() as s:
        stmt=select(Assignment).where(Assignment.product_id==product_id,Assignment.market==market)
        if version_id:stmt=stmt.where(Assignment.version_id==version_id)
        return [assignment_detail(s,a) for a in s.scalars(stmt)]
def assignment_detail(s,a):
    return {**qa.serialized(a),'draft':qa.serialized(s.get(ImpactDraft,a.draft_id)) if a.draft_id else None,'qa_reviews':[qa.serialized(x) for x in s.scalars(select(RolloutReview).where(RolloutReview.assignment_id==a.id))],'regenerations':[qa.serialized(x) for x in s.scalars(select(Regeneration).where(Regeneration.source_id==a.id))]}
@router.get('/rollout-assignments/{id}')
def assignment_get(id:str):
    with Session() as s:return assignment_detail(s,ivd.get(s,Assignment,id))
@router.post('/rollout-assignments/{id}/regenerate',status_code=202)
def regenerate(id:str,body:JobInput):
    with Session() as s:
        impact.guard(s);a=ivd.get(s,Assignment,id);p=ivd.get(s,RolloutPlan,a.plan_id);r=ivd.get(s,ImpactReview,a.review_id)
        final=s.scalar(select(ImpactReviewFinal).where(ImpactReviewFinal.review_id==r.id))
        prior=s.scalar(select(Assignment).where(Assignment.account_id==security.principal.get().id,Assignment.request_key==body.request_id))
        if prior:
            link=s.scalar(select(Regeneration).where(Regeneration.source_id==a.id,Regeneration.target_id==prior.id))
            if not link:raise HTTPException(409,'재생성 요청 키가 다른 원본에 사용됨')
            return qa.serialized(prior)
        if final:
            r=ImpactReview(id=ivd.uid(),change_id=r.change_id,market=r.market,version=(s.scalar(select(func.max(ImpactReview.version)).where(ImpactReview.change_id==r.change_id,ImpactReview.market==r.market)) or 0)+1,snapshot=copy.deepcopy(r.snapshot),token=r.token,decisions={},created_at=ivd.now());s.add(r);s.flush()
        target=assign(s,security.principal.get(),r,body.request_id,force_settings=p.snapshot['baseline_settings']);s.flush();s.add(Regeneration(id=ivd.uid(),source_id=a.id,target_id=target.id,snapshot={'reason':'중단 후보 기준 버전 재생성','original_review_id':a.review_id,'new_review_id':r.id}));emit(s,'rollout_regenerated',target.id);s.commit();return qa.serialized(target)
def track_existing(s,user,job,r,input_snapshot=None):
    """Give all managed office drafts a stable assignment, including non-rollout jobs."""
    old=for_job(s,job.id)
    if old or not job.version_id:return old
    a=Assignment(id=ivd.uid(),product_id=r.snapshot['product_id'],market=r.market,plan_id=None,revision_id=None,account_id=user.id,review_id=r.id,job_id=job.id,version_id=job.version_id,group_id=None,reviewer_id=None,treatment='baseline',disposition=job.status,draft_id=None,snapshot={'input':copy.deepcopy(input_snapshot or r.snapshot),'settings':copy.deepcopy(job.settings_snapshot),'watermark':'합성 데이터 · 모의 평가'},request_key='registered-job:'+job.id,request_hash=fingerprint({'job_id':job.id}),created_at=ivd.now());s.add(a);security.audit_as(s,user,'ai_assignment_registered',a.id);return a
