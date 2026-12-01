"""Incident evidence graph: references, frozen scope revisions and independent QA actions."""
import copy
from datetime import date
from typing import Literal
from fastapi import APIRouter,Header,HTTPException
from pydantic import Field
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,security,rollout,qa_feedback as qa,ai_versions as versions,ivd_impact_reviews as impact
from .ivd_impact_review_models import ImpactDraft,ImpactReview,ImpactReviewFinal
from .ivd_pms_models import Capa
from .specs import fingerprint
class Incident(Base):
    __tablename__='ivd_ai_incidents'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    plan_revision_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_rollout_revisions.id'),nullable=True)
    first_draft_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_drafts.id'))
    status:Mapped[str]
    owner:Mapped[str]
    due_date:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class ScopeRevision(Base):
    __tablename__='ivd_ai_incident_scopes'
    id:Mapped[str]=mapped_column(primary_key=True)
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('incident_id','version'),)
class Target(Base):
    __tablename__='ivd_ai_incident_targets'
    id:Mapped[str]=mapped_column(primary_key=True)
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    draft_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_drafts.id'))
    state:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('incident_id','draft_id'),)
class IncidentEvent(Base):
    __tablename__='ivd_ai_incident_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    kind:Mapped[str]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class Prevention(Base):
    __tablename__='ivd_ai_incident_preventions'
    id:Mapped[str]=mapped_column(primary_key=True)
    incident_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incidents.id'))
    target_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_incident_targets.id'),unique=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_cases.id'))
    dataset_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_datasets.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
router=APIRouter(prefix='/ivd',tags=['AI 품질 사고 · 재발 방지'])
def same(i,x):
    if (i.product_id,i.market)!=(x.product_id,x.market):raise HTTPException(422,'다른 제품·시장 자료')
def event(s,i,kind,key,spec):
    digest=fingerprint({'incident_id':i.id,'kind':kind,**spec});old=s.scalar(select(IncidentEvent).where(IncidentEvent.request_key==key))
    if old:
        if old.request_hash!=digest:raise HTTPException(409,'사고 작업 멱등 키 충돌')
        return old,True
    e=IncidentEvent(id=ivd.uid(),incident_id=i.id,kind=kind,request_key=key,request_hash=digest,snapshot=copy.deepcopy(spec),created_at=ivd.now());s.add(e);security.audit(s,'ai_incident_'+kind,i.id);return e,False

def trace(s,i,d):
    r=ivd.get(s,ImpactReview,d.review_id)
    if r.snapshot['product_id']!=i.product_id or r.market!=i.market or d.snapshot.get('used_setting_version_id')!=i.version_id:raise HTTPException(422,'사고 버전·제품·시장 범위 밖 결과')
    a=s.scalar(select(rollout.Assignment).where(rollout.Assignment.draft_id==d.id))
    change=ivd.get(s,impact.ChangeRequest,r.change_id);downstream=None
    if change.result and change.status=='internal_complete':downstream={'change_id':change.id,'product_revision_id':change.result.get('product_revision_id'),'package':copy.deepcopy(change.result.get('packages',{}).get(i.market))}
    finals=[f for f in s.scalars(select(ImpactReviewFinal).where(ImpactReviewFinal.review_id==r.id)) if any(v.get('draft_id')==d.id for v in f.snapshot['decisions'].values())]
    return {**({'downstream_change_result':downstream} if downstream else {}),'draft_id':d.id,'draft_snapshot':copy.deepcopy(d.snapshot),'review_id':r.id,'review_version':r.version,'assignment_id':a.id if a else None,'plan_revision_id':a.revision_id if a else None,'references':copy.deepcopy(r.snapshot['allowed_evidence']),'decisions':{k:copy.deepcopy(v) for k,v in r.decisions.items() if v.get('draft_id')==d.id},'finals':[{'final_id':f.id,'export_id':f.export_id,'snapshot':copy.deepcopy(f.snapshot)} for f in finals],'labels':(['이미 확정된 결정','내보내기 이력이 있는 결과'] if finals else ['검토 전 초안']),'scope_status':'연결됨' if a else '영향 범위 확인 필요'}
def discover(s,i):
    result=[]
    for d in s.scalars(select(ImpactDraft).join(ImpactReview,ImpactReview.id==ImpactDraft.review_id).where(ImpactReview.market==i.market)):
        r=s.get(ImpactReview,d.review_id)
        if r.snapshot['product_id']==i.product_id and d.snapshot.get('used_setting_version_id')==i.version_id:result.append(trace(s,i,d))
    return result

def evaluations(s,i):
    links=list(s.scalars(select(Prevention).where(Prevention.incident_id==i.id)));ids={x.case_id for x in links};rows=[]
    for ev in s.scalars(select(versions.VersionEvaluation).join(versions.AIVersion,versions.AIVersion.id==versions.VersionEvaluation.version_id).where(versions.AIVersion.product_id==i.product_id,versions.AIVersion.market==i.market)):
        if ev.status!='succeeded':continue
        snap=ev.snapshot;cases=snap.get('run_snapshot',{}).get('candidate',{}).get('cases',[]);matched=[copy.deepcopy(c) for c in cases if c['case_id'] in ids]
        if matched:rows.append({'evaluation_id':ev.id,'version_id':ev.version_id,'dataset_id':snap['dataset_snapshot']['dataset_id'],'mandatory_cases':matched,'regressed_case_ids':snap['run_snapshot']['regressed_case_ids'],'incident_blockers':gate_blocks(s,ivd.get(s,versions.AIVersion,ev.version_id),ev)})
    return rows

def detail(s,i):
    from . import ai_effectiveness
    effectiveness=[ai_effectiveness.capa_report(s,ivd.get(s,Capa,cid)) for cid in i.snapshot['capa_ids']]
    targets=list(s.scalars(select(Target).where(Target.incident_id==i.id)));known={x.draft_id:x.snapshot.get('confirmed_current',x.snapshot['original']) for x in targets};found=discover(s,i)
    return {**qa.serialized(i),'watermark':'합성 데이터 · 모의 평가','ai_capa_effectiveness':effectiveness,'corrective_evaluations':evaluations(s,i),'impact_count':len(targets),'targets':[qa.serialized(x) for x in targets],'new_discoveries':[x for x in found if x['draft_id'] not in known or fingerprint(x)!=fingerprint(known[x['draft_id']])],'scope_revisions':[qa.serialized(x) for x in s.scalars(select(ScopeRevision).where(ScopeRevision.incident_id==i.id))],'history':[qa.serialized(x) for x in s.scalars(select(IncidentEvent).where(IncidentEvent.incident_id==i.id).order_by(IncidentEvent.created_at))],'preventions':[qa.serialized(x) for x in s.scalars(select(Prevention).where(Prevention.incident_id==i.id))]}
class Create(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    version_id:str
    plan_revision_id:str|None=None
    first_draft_id:str
    error_type:Literal['missing_impact','extra_impact','evidence_scope','unsupported_explanation']
    owner:str=Field(min_length=1)
    due_date:date
    reason:str=Field(min_length=1)
@router.post('/ai-incidents',status_code=201)
def create(body:Create,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);old=s.scalar(select(IncidentEvent).where(IncidentEvent.request_key==idempotency_key));spec=body.model_dump(mode='json')|{'reviewer':who}
        if old:
            if old.kind!='created' or old.snapshot!=spec:raise HTTPException(409,'사고 등록 키 충돌')
            return detail(s,ivd.get(s,Incident,old.incident_id))
        v=ivd.get(s,versions.AIVersion,body.version_id)
        i=Incident(id=ivd.uid(),product_id=body.product_id,market=body.market,version_id=v.id,plan_revision_id=body.plan_revision_id,first_draft_id=body.first_draft_id,status='investigating',owner=body.owner,due_date=body.due_date.isoformat(),snapshot={'error_type':body.error_type,'reason':body.reason,'observed_facts':[],'cause_hypotheses':[],'confirmed_cause':None,'capa_ids':[]},created_at=ivd.now());same(i,v)
        d=ivd.get(s,ImpactDraft,body.first_draft_id);trace(s,i,d)
        if body.plan_revision_id:
            rev=ivd.get(s,rollout.PlanRevision,body.plan_revision_id);p=ivd.get(s,rollout.RolloutPlan,rev.plan_id);same(i,p)
            if p.candidate_id!=v.id:raise HTTPException(422,'계획 후보 버전 불일치')
        s.add(i);s.flush();event(s,i,'created',idempotency_key,spec);s.commit();return detail(s,i)
@router.get('/ai-incidents')
def listing():
    with Session() as s:return [detail(s,i) for i in s.scalars(select(Incident))]
@router.get('/ai-incidents/{id}')
def get(id:str):
    with Session() as s:return detail(s,ivd.get(s,Incident,id))
class ScopeInput(ivd.Actor):
    draft_ids:list[str]=Field(min_length=1)
    reason:str=Field(min_length=1)
@router.post('/ai-incidents/{id}/scope',status_code=201)
def scope(id:str,body:ScopeInput,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);i=ivd.get(s,Incident,id);e,replay=event(s,i,'scope_confirmed',idempotency_key,body.model_dump()|{'reviewer':who})
        if replay:return detail(s,i)
        if i.status=='closed':raise HTTPException(409,'종결 사고는 재개 후 범위 추가 가능')
        for did in sorted(set(body.draft_ids)):
            snapshot=trace(s,i,ivd.get(s,ImpactDraft,did));t=s.scalar(select(Target).where(Target.incident_id==id,Target.draft_id==did))
            if not t:s.add(Target(id=ivd.uid(),incident_id=id,draft_id=did,state='pending',snapshot={'original':snapshot,'reviews':[]}))
            elif fingerprint(snapshot)!=fingerprint(t.snapshot.get('confirmed_current',t.snapshot['original'])):t.state='pending';t.snapshot={**t.snapshot,'confirmed_current':snapshot}
        s.flush();n=(s.scalar(select(func.max(ScopeRevision.version)).where(ScopeRevision.incident_id==id)) or 0)+1
        s.add(ScopeRevision(id=ivd.uid(),incident_id=id,version=n,snapshot={'reviewer':who,'reason':body.reason,'confirmed_at':ivd.now(),'targets':[copy.deepcopy(t.snapshot.get('confirmed_current',t.snapshot['original'])) for t in s.scalars(select(Target).where(Target.incident_id==id))]}));s.commit();return detail(s,i)
class Review(ivd.Actor):
    state:Literal['pending','correction_needed','no_impact','completed']
    reason:str=Field(min_length=1)
    evidence_ids:list[str]=Field(min_length=1)
    correction_final_id:str|None=None
    regenerated_draft_id:str|None=None
@router.post('/ai-incident-targets/{id}/reviews',status_code=201)
def review(id:str,body:Review,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);t=ivd.get(s,Target,id);i=ivd.get(s,Incident,t.incident_id);e,replay=event(s,i,'target_review',idempotency_key,{'target_id':id,**body.model_dump(),'reviewer':who})
        if replay:return qa.serialized(t)
        if i.status=='closed':raise HTTPException(409,'종결 기록 변경 불가')
        original=t.snapshot.get('confirmed_current',t.snapshot['original'])
        if not set(body.evidence_ids)<=set(original['references']):raise HTTPException(422,'사고 대상 범위 밖 근거')
        if body.state=='completed':
            if original['finals']:
                if not body.correction_final_id:raise HTTPException(409,'확정된 결과는 새 정정 개정본 승인 필요')
                f=ivd.get(s,ImpactReviewFinal,body.correction_final_id);r=ivd.get(s,ImpactReview,f.review_id);old=ivd.get(s,ImpactReview,original['review_id'])
                links=[x for x in s.scalars(select(rollout.Regeneration).join(rollout.Assignment,rollout.Assignment.id==rollout.Regeneration.source_id).where(rollout.Assignment.draft_id==t.draft_id)) if x.snapshot.get('new_review_id')==r.id]
                if r.change_id!=old.change_id or r.market!=i.market or r.version<=old.version or not links:raise HTTPException(422,'원본 참조가 있는 새 정정 확정본 필요')
            else:
                d=ivd.get(s,ImpactDraft,body.regenerated_draft_id or '');a=s.scalar(select(rollout.Assignment).where(rollout.Assignment.draft_id==d.id));source=s.scalar(select(rollout.Assignment).where(rollout.Assignment.draft_id==t.draft_id));link=s.scalar(select(rollout.Regeneration).where(rollout.Regeneration.source_id==source.id,rollout.Regeneration.target_id==a.id)) if a and source else None
                if not link or a.treatment!='baseline' or d.snapshot['status'] not in ('valid','succeeded'):raise HTTPException(409,'기준 버전 재생성 원본 연결·정상 초안 필요')
        t.state=body.state;t.snapshot={**t.snapshot,'reviews':t.snapshot['reviews']+[{'reviewer':who,'decided_at':ivd.now(),**body.model_dump()}]};s.commit();return qa.serialized(t)
class Investigation(ivd.Actor):
    observed_facts:list[str]
    cause_hypotheses:list[str]
    confirmed_cause:str|None=None
    evidence_ids:list[str]=Field(default_factory=list)
    capa_ids:list[str]=Field(default_factory=list)
@router.post('/ai-incidents/{id}/investigation')
def investigation(id:str,body:Investigation):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);i=ivd.get(s,Incident,id)
        if i.status=='closed':raise HTTPException(409,'종결 기록 변경 불가')
        refs={eid for t in s.scalars(select(Target).where(Target.incident_id==id)) for eid in t.snapshot['original']['references']}
        if not set(body.evidence_ids)<=refs or body.confirmed_cause and not body.evidence_ids:raise HTTPException(422,'확인된 원인은 현재 사고 근거 필요')
        for cid in body.capa_ids:same(i,ivd.get(s,Capa,cid))
        event(s,i,'investigation','investigation-'+ivd.uid(),{'previous':i.snapshot,'reviewer':who,**body.model_dump()});i.snapshot={**i.snapshot,**body.model_dump(),'reviewer':who,'decided_at':ivd.now()};s.commit();return detail(s,i)
class PreventionInput(qa.Expectations,ivd.Actor):
    feedback_id:str
    parent_dataset_id:str
@router.post('/ai-incident-targets/{id}/regression',status_code=201)
def prevention(id:str,body:PreventionInput):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);t=ivd.get(s,Target,id);i=ivd.get(s,Incident,t.incident_id);old=s.scalar(select(Prevention).where(Prevention.target_id==id))
        spec=body.model_dump()
        if old:
            if old.snapshot['request']!=spec:raise HTTPException(409,'기대 결과 변경은 새 데이터셋 버전을 사용하세요')
            return qa.serialized(old)
        f=ivd.get(s,qa.Feedback,body.feedback_id);parent=ivd.get(s,qa.RegressionDataset,body.parent_dataset_id);same(i,f);same(i,parent)
        if f.draft_id!=t.draft_id or not f.adopted or f.action=='insufficient' or parent.status!='frozen':raise HTTPException(409,'동일 대상의 QA 채택 피드백·확정 부모 데이터셋 필요')
        expected=qa.checked_expected(f.snapshot['review_context'],body);case=s.scalar(select(qa.RegressionCase).where(qa.RegressionCase.feedback_id==f.id))
        if case and case.request_hash!=fingerprint(expected):raise HTTPException(409,'기존 회귀 사례와 기대 결과 충돌')
        if not case:
            case=qa.RegressionCase(id=ivd.uid(),feedback_id=f.id,product_id=i.product_id,market=i.market,snapshot={'input':copy.deepcopy(f.snapshot['review_context']),'feedback_id':f.id,'draft_id':f.draft_id,'original_draft':f.snapshot['original_draft'],'corrected_text':f.corrected_text,'source_human_judgement':f.human_judgement,'reviewer_reason':f.reason,'model_id':f.snapshot['model_id'],'prompt_version':f.snapshot['prompt_version'],'incident_id':i.id},request_hash=fingerprint(expected),created_at=ivd.now());s.add(case);s.flush()
        d=qa.RegressionDataset(id=ivd.uid(),product_id=i.product_id,market=i.market,family_id=parent.family_id,version=(s.scalar(select(func.max(qa.RegressionDataset.version)).where(qa.RegressionDataset.family_id==parent.family_id)) or 0)+1,parent_id=parent.id,name=parent.name+' · 사고 필수 사례',status='draft',snapshot=None,created_at=ivd.now());s.add(d);s.flush()
        for c in parent.snapshot['cases']:
            if c['case_id']!=case.id:s.add(qa.DatasetEntry(dataset_id=d.id,case_id=c['case_id'],expected=copy.deepcopy(c['expected'])))
        s.add(qa.DatasetEntry(dataset_id=d.id,case_id=case.id,expected=expected));s.flush();cases=qa.entries(s,d);d.snapshot={'dataset_id':d.id,'version':d.version,'product_id':d.product_id,'market':d.market,'cases':cases,'reviewer':who,'reason':body.reason,'frozen_at':ivd.now()};d.snapshot={**d.snapshot,'digest':fingerprint(d.snapshot)};d.status='frozen'
        link=Prevention(id=ivd.uid(),incident_id=i.id,target_id=t.id,case_id=case.id,dataset_id=d.id,snapshot={'request':spec,'mandatory':True,'evidence_revisions':copy.deepcopy(f.snapshot['review_context']['allowed_evidence'])});s.add(link);event(s,i,'regression_added','regression-'+link.id,{'case_id':case.id,'dataset_id':d.id,'target_id':t.id});s.commit();return qa.serialized(link)
def gate_blocks(s,v,ev):
    blocks=[]
    for p in s.scalars(select(Prevention).join(Incident,Incident.id==Prevention.incident_id).where(Incident.product_id==v.product_id,Incident.market==v.market)):
        incident=ivd.get(s,Incident,p.incident_id)
        if v.created_at<incident.created_at and v.id!=incident.version_id:continue
        if not ev or ev.status!='succeeded':blocks.append({'code':'incident_regression_incomplete','case_id':p.case_id,'reason':'사고 필수 회귀 평가 미완료'});continue
        snap=ev.snapshot;rows={x['case_id']:x for x in snap['run_snapshot']['candidate']['cases']}
        if p.case_id not in snap['policy']['mandatory_case_ids'] or p.case_id not in rows or not rows[p.case_id]['structural_pass'] or p.case_id in snap['run_snapshot']['regressed_case_ids']:blocks.append({'code':'incident_mandatory_failed','case_id':p.case_id,'reason':'사고 필수 사례 미포함·실패·신규 회귀'})
        ds=snap['dataset_snapshot'];expected=ivd.get(s,qa.RegressionDataset,p.dataset_id).snapshot
        required=next(x for x in expected['cases'] if x['case_id']==p.case_id);actual=next((x for x in ds['cases'] if x['case_id']==p.case_id),None)
        if actual!=required:blocks.append({'code':'incident_reference_changed','case_id':p.case_id,'reason':'사고 회귀 사례의 고정 입력·근거·기대 결과 불일치'})
    return blocks
class Close(ivd.Actor):reason:str=Field(min_length=1)
@router.post('/ai-incidents/{id}/close',status_code=201)
def close(id:str,body:Close,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);i=ivd.get(s,Incident,id);spec=body.model_dump()|{'reviewer':who};old=s.scalar(select(IncidentEvent).where(IncidentEvent.request_key==idempotency_key))
        if old:
            event(s,i,'closed',idempotency_key,spec);return detail(s,i)
        data=detail(s,i);blocks=[{'target_id':x['id'],'reason':'재검토 미완료'} for x in data['targets'] if x['state'] not in ('completed','no_impact')]
        blocks += [{'draft_id':x['draft_id'],'reason':'신규 발견 영향 대상 미확정'} for x in data['new_discoveries']]
        if not data['targets']:blocks.append({'reason':'확정한 영향 범위 없음'})
        for cid in i.snapshot['capa_ids']:
            if ivd.get(s,Capa,cid).status!='closed':blocks.append({'capa_id':cid,'reason':'CAPA 미종결'})
        for a in s.scalars(select(rollout.Assignment).where(rollout.Assignment.product_id==i.product_id,rollout.Assignment.market==i.market,rollout.Assignment.version_id==i.version_id)):
            if s.get(security.AIJob,a.job_id).status in ('queued','running'):blocks.append({'assignment_id':a.id,'reason':'영향 버전 작업 미완료'})
        if blocks:raise HTTPException(409,{'message':'사고 종결 제한','blockers':blocks})
        event(s,i,'closed',idempotency_key,spec);i.status='closed';s.commit();return detail(s,i)
@router.get('/ai-incidents/{id}/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=detail(s,ivd.get(s,Incident,id))
    return qa.export(data,format,'AI 품질 사고 · 합성 데이터 · 모의 평가')
# The existing confirm endpoint already holds impact.guard. Recheck stopped draft
# provenance in that same transaction, even when callers use the legacy endpoint.
from sqlalchemy import event as sa_event
from sqlalchemy.orm import Session as ORMSession
@sa_event.listens_for(ORMSession,'before_flush')
def prevent_stale_candidate_confirmation(s,context,instances):
    for final in list(s.new):
        if not isinstance(final,ImpactReviewFinal):continue
        for decision in final.snapshot.get('decisions',{}).values():
            draft_id=decision.get('draft_id')
            if not draft_id:continue
            a=s.scalar(select(rollout.Assignment).where(rollout.Assignment.draft_id==draft_id))
            if a and a.disposition in ('needs_review','comparison_only','comparison_only_pending','cancelled_before_start'):raise HTTPException(409,{'message':'중단 후보 초안 재검토 필요','assignment_id':a.id,'draft_id':draft_id})
@router.post('/ai-incidents/{id}/reopen',status_code=201)
def reopen(id:str,body:Close,idempotency_key:str=Header(min_length=1)):
    who=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);i=ivd.get(s,Incident,id);e,replay=event(s,i,'reopened',idempotency_key,{**body.model_dump(),'reviewer':who})
        if not replay:
            if i.status!='closed':raise HTTPException(409,'종결 사고만 재개할 수 있습니다')
            i.status='investigating'
        s.commit();return detail(s,i)
