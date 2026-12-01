"""Immutable QA feedback, frozen regression datasets and privacy-preserving SQL counts."""
import copy,hashlib,json
from datetime import date,timedelta
from pathlib import Path
from typing import Literal
from fastapi import APIRouter,HTTPException,Query
from fastapi.responses import Response
from pydantic import Field,model_validator,ValidationError
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func,case,distinct
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base,Session
from . import ivd,ivd_impact_reviews as impact,security
from .ivd_impact_review_models import ImpactReview,ImpactDraft
from .specs import fingerprint

class Feedback(Base):
    __tablename__='ivd_qa_feedback'
    id:Mapped[str]=mapped_column(primary_key=True)
    draft_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_drafts.id'))
    item_index:Mapped[int]
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    action:Mapped[str]
    corrected_text:Mapped[str]
    reason:Mapped[str]
    human_judgement:Mapped[str]
    reviewer:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_hash:Mapped[str]
    adopted:Mapped[bool]=mapped_column(default=False)
    adoption:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('draft_id','item_index'),)
class FeedbackError(Base):
    __tablename__='ivd_qa_feedback_errors'
    feedback_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_feedback.id'),primary_key=True)
    error_type:Mapped[str]=mapped_column(primary_key=True)
class RegressionCase(Base):
    __tablename__='ivd_qa_regression_cases'
    id:Mapped[str]=mapped_column(primary_key=True)
    feedback_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_feedback.id'),unique=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_hash:Mapped[str]
    created_at:Mapped[str]
class RegressionDataset(Base):
    __tablename__='ivd_qa_regression_datasets'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    family_id:Mapped[str]
    version:Mapped[int]
    parent_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_qa_regression_datasets.id'),nullable=True)
    name:Mapped[str]
    status:Mapped[str]
    snapshot:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('family_id','version'),)
class DatasetEntry(Base):
    __tablename__='ivd_qa_dataset_entries'
    dataset_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_datasets.id'),primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_cases.id'),primary_key=True)
    expected:Mapped[dict]=mapped_column(JSON)
class RegressionRun(Base):
    __tablename__='ivd_qa_regression_runs'
    id:Mapped[str]=mapped_column(primary_key=True)
    dataset_id:Mapped[str]=mapped_column(ForeignKey('ivd_qa_regression_datasets.id'))
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

router=APIRouter(prefix='/ivd',tags=['QA 피드백 · AI 회귀 평가'])
ErrorType=Literal['missing_impact','unrelated_impact','evidence_scope','explanation_mismatch']
ERROR_LABELS={'missing_impact':'영향 항목 누락','unrelated_impact':'무관 항목 추가','evidence_scope':'근거 범위 오류','explanation_mismatch':'근거와 설명 불일치'}
def qa(reviewer):
    p=security.principal.get()
    if p:
        security.permission(p,'qa');security.required_business_role.set('qa');return p.id
    if security.enabled():raise HTTPException(403,'QA permission required')
    return reviewer

def audit(s,kind,id):security.audit(s,kind,id)
def serialized(obj):return {c.name:copy.deepcopy(getattr(obj,c.name)) for c in obj.__table__.columns}
def context(s,draft):return ivd.get(s,ImpactReview,draft.review_id).snapshot

def feedback_dict(s,f):
    return {**serialized(f),'error_types':list(s.scalars(select(FeedbackError.error_type).where(FeedbackError.feedback_id==f.id).order_by(FeedbackError.error_type))),'content_note':'ID 유효성과 설명의 의미 적합성은 별도입니다. 사람의 판단입니다.'}

class FeedbackInput(ivd.Actor):
    item_index:int=Field(ge=0)
    action:Literal['adopt','modify','insufficient']
    corrected_text:str=Field(default='',max_length=3000)
    reason:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    error_types:list[ErrorType]=Field(default_factory=list,max_length=4)
    human_judgement:Literal['supports','does_not_support','not_assessed']='not_assessed'
    @model_validator(mode='after')
    def correction(self):
        if self.action=='modify' and not self.corrected_text:raise ValueError('수정 문장과 사유가 필요합니다')
        if self.action!='modify' and self.corrected_text:raise ValueError('수정 action에서만 수정 문장을 저장할 수 있습니다')
        return self

@router.post('/impact-drafts/{id}/feedback',status_code=201)
def record_feedback(id:str,body:FeedbackInput):
    reviewer=qa(body.reviewer)
    with Session() as s:
        impact.guard(s);draft=ivd.get(s,ImpactDraft,id);snap=copy.deepcopy(context(s,draft));items=draft.snapshot.get('items',[])
        if body.item_index>=len(items):raise HTTPException(422,'검증을 통과해 저장된 초안 항목만 피드백할 수 있습니다')
        if not set(body.evidence_ids)<=set(snap['allowed_evidence']):raise HTTPException(422,'현재 제품·시장·검토에 속하지 않는 근거 개정본')
        spec={**body.model_dump(exclude={'reviewer'}),'reviewer':reviewer};spec['error_types']=sorted(set(body.error_types));spec['evidence_ids']=sorted(set(body.evidence_ids));digest=fingerprint(spec)
        old=s.scalar(select(Feedback).where(Feedback.draft_id==id,Feedback.item_index==body.item_index))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'이미 검토한 초안 항목입니다. 기존 피드백을 덮어쓰지 않습니다')
            return {**feedback_dict(s,old),'reused':True}
        original=copy.deepcopy(items[body.item_index]);snapshot={'review_id':draft.review_id,'change_id':snap['change_id'],'original_draft':original,'draft_method':draft.provider,'model_id':draft.snapshot.get('model_id') or ('mock-impact-v1' if draft.provider=='mock' else 'manual'),'draft_config':draft.snapshot.get('draft_config',{}),'prompt_version':draft.snapshot.get('prompt_version'),'references':{id:snap['allowed_evidence'][id] for id in spec['evidence_ids']},'review_context':snap,'source_human_judgement':body.human_judgement,'watermark':'가상 제품 · 검토용 예시'}
        f=Feedback(id=ivd.uid(),draft_id=id,item_index=body.item_index,product_id=snap['product_id'],market=snap['market'],action=body.action,corrected_text=body.corrected_text,reason=body.reason,human_judgement=body.human_judgement,reviewer=reviewer,snapshot=snapshot,request_hash=digest,adopted=False,created_at=ivd.now());s.add(f);s.flush()
        for error in spec['error_types']:s.add(FeedbackError(feedback_id=f.id,error_type=error))
        audit(s,'qa_feedback_recorded',f.id);s.commit();return {**feedback_dict(s,f),'reused':False}

@router.get('/impact-reviews/{id}/feedback')
def list_feedback(id:str):
    with Session() as s:
        ivd.get(s,ImpactReview,id)
        return [feedback_dict(s,f) for f in s.scalars(select(Feedback).join(ImpactDraft,ImpactDraft.id==Feedback.draft_id).where(ImpactDraft.review_id==id).order_by(Feedback.created_at))]
@router.get('/review-feedback/{id}')
def get_feedback(id:str):
    with Session() as s:return feedback_dict(s,ivd.get(s,Feedback,id))
class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/review-feedback/{id}/adopt')
def adopt(id:str,body:Reason):
    reviewer=qa(body.reviewer)
    with Session() as s:
        impact.guard(s);f=ivd.get(s,Feedback,id)
        if f.action=='insufficient':raise HTTPException(409,'근거 부족 피드백은 보완 후 새 초안 검토가 필요합니다')
        if not f.adopted:f.adopted=True;f.adoption={'reviewer':reviewer,'reason':body.reason,'adopted_at':ivd.now()};audit(s,'qa_feedback_adopted',f.id);s.commit()
        return feedback_dict(s,f)

def universe(snap):
    return {d['document_revision_id'] for d in snap['candidates']}|{r['id'] for d in snap['candidates'] for r in d['linked_records']}
class Expectations(ivd.Strict):
    impact_item_ids:list[str]=Field(min_length=1,max_length=100)
    evidence_ids:list[str]=Field(min_length=1,max_length=100)
    reason:str=Field(min_length=1,max_length=3000)
def checked_expected(snap,body):
    if not set(body.impact_item_ids)<=universe(snap) or not set(body.evidence_ids)<=set(snap['allowed_evidence']):raise HTTPException(422,'예상 항목·근거 ID는 동결할 검토 범위 안에 있어야 합니다')
    return {'impact_item_ids':sorted(set(body.impact_item_ids)),'evidence_ids':sorted(set(body.evidence_ids)),'reason':body.reason}
class DatasetInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    name:str=Field(min_length=1,max_length=200)
@router.post('/qa-regression-datasets',status_code=201)
def create_dataset(body:DatasetInput):
    with Session() as s:
        from .ivd_models import Product
        ivd.get(s,Product,body.product_id);id=ivd.uid();d=RegressionDataset(id=id,product_id=body.product_id,market=body.market,family_id=id,version=1,parent_id=None,name=body.name,status='draft',snapshot=None,created_at=ivd.now());s.add(d);audit(s,'qa_dataset_created',id);s.commit();return dataset_dict(s,d)
class CaseInput(Expectations,ivd.Actor):dataset_id:str
@router.post('/review-feedback/{id}/regression-case',status_code=201)
def add_case(id:str,body:CaseInput):
    qa(body.reviewer)
    with Session() as s:
        impact.guard(s);f=ivd.get(s,Feedback,id);d=ivd.get(s,RegressionDataset,body.dataset_id)
        if not f.adopted:raise HTTPException(409,'먼저 QA가 피드백을 회귀 평가용으로 채택해야 합니다')
        if (d.product_id,d.market)!=(f.product_id,f.market):raise HTTPException(422,'다른 제품·시장 데이터셋에 연결할 수 없습니다')
        snap=f.snapshot['review_context'];expected=checked_expected(snap,body);digest=fingerprint(expected);c=s.scalar(select(RegressionCase).where(RegressionCase.feedback_id==id))
        if c and c.request_hash!=digest:raise HTTPException(409,'같은 피드백의 기대 결과 변경은 데이터셋 새 버전을 사용하세요')
        entry=s.get(DatasetEntry,(d.id,c.id)) if c else None
        if d.status!='draft':
            if entry:return {'case_id':c.id,'dataset':dataset_dict(s,d),'reused':True}
            raise HTTPException(409,'확정 데이터셋은 변경할 수 없습니다')
        reused=bool(c)
        if not c:
            c=RegressionCase(id=ivd.uid(),feedback_id=id,product_id=f.product_id,market=f.market,snapshot={'input':copy.deepcopy(snap),'feedback_id':id,'draft_id':f.draft_id,'original_draft':f.snapshot['original_draft'],'corrected_text':f.corrected_text,'source_human_judgement':f.human_judgement,'reviewer_reason':f.reason,'model_id':f.snapshot['model_id'],'prompt_version':f.snapshot['prompt_version']},request_hash=digest,created_at=ivd.now());s.add(c);s.flush()
        if not entry:s.add(DatasetEntry(dataset_id=d.id,case_id=c.id,expected=expected))
        audit(s,'qa_regression_case_linked',c.id);s.commit();return {'case_id':c.id,'dataset':dataset_dict(s,d),'reused':reused}

def entries(s,d):return [{'case_id':e.case_id,'expected':copy.deepcopy(e.expected),'source':copy.deepcopy(ivd.get(s,RegressionCase,e.case_id).snapshot)} for e in s.scalars(select(DatasetEntry).where(DatasetEntry.dataset_id==d.id).order_by(DatasetEntry.case_id))]
def dataset_dict(s,d):return {**serialized(d),'cases':copy.deepcopy(d.snapshot['cases']) if d.snapshot else entries(s,d),'watermark':'가상 제품 · 검토용 예시'}
@router.get('/qa-regression-datasets')
def list_datasets():
    with Session() as s:return [dataset_dict(s,d) for d in s.scalars(select(RegressionDataset).order_by(RegressionDataset.created_at))]
@router.get('/qa-regression-datasets/{id}')
def get_dataset(id:str):
    with Session() as s:return dataset_dict(s,ivd.get(s,RegressionDataset,id))
@router.post('/qa-regression-datasets/{id}/freeze')
def freeze(id:str,body:Reason):
    reviewer=qa(body.reviewer)
    with Session() as s:
        impact.guard(s);d=ivd.get(s,RegressionDataset,id)
        if d.status=='frozen':return dataset_dict(s,d)
        cases=entries(s,d)
        if not cases:raise HTTPException(409,'사례 없는 데이터셋은 확정할 수 없습니다')
        d.snapshot={'dataset_id':d.id,'version':d.version,'product_id':d.product_id,'market':d.market,'cases':cases,'reviewer':reviewer,'reason':body.reason,'frozen_at':ivd.now()};d.snapshot={**d.snapshot,'digest':fingerprint(d.snapshot)};d.status='frozen';audit(s,'qa_dataset_frozen',id);s.commit();return dataset_dict(s,d)
class NewVersion(ivd.Actor):
    overrides:dict[str,Expectations]=Field(default_factory=dict,max_length=100)
@router.post('/qa-regression-datasets/{id}/versions',status_code=201)
def new_version(id:str,body:NewVersion):
    # Authors may propose a draft revision; QA must freeze it before evaluation.
    with Session() as s:
        impact.guard(s);old=ivd.get(s,RegressionDataset,id)
        if old.status!='frozen':raise HTTPException(409,'확정본에서 새 버전을 생성하세요')
        cases=old.snapshot['cases']
        if not set(body.overrides)<=set(c['case_id'] for c in cases):raise HTTPException(422,'새 버전의 원본에 없는 사례')
        version=(s.scalar(select(func.max(RegressionDataset.version)).where(RegressionDataset.family_id==old.family_id)) or 0)+1
        d=RegressionDataset(id=ivd.uid(),product_id=old.product_id,market=old.market,family_id=old.family_id,version=version,parent_id=old.id,name=old.name,status='draft',snapshot=None,created_at=ivd.now());s.add(d);s.flush()
        for c in cases:
            expected=checked_expected(c['source']['input'],body.overrides[c['case_id']]) if c['case_id'] in body.overrides else copy.deepcopy(c['expected']);s.add(DatasetEntry(dataset_id=d.id,case_id=c['case_id'],expected=expected))
        audit(s,'qa_dataset_versioned',d.id);s.commit();return dataset_dict(s,d)

EVALUATOR_VERSION='qa-regression-v1'
class MockConfig(ivd.Strict):
    variant:Literal['complete','only_lot','omit_lot','extra','invalid_evidence','malformed','conditional_omit_lot']='complete'
    model_version:str=Field(default='mock-v1',min_length=1,max_length=100)
    prompt_version:str=Field(default='mock-prompt-v1',min_length=1,max_length=100)
class RunInput(ivd.Actor):
    baseline:MockConfig=Field(default_factory=MockConfig)
    candidate:MockConfig=Field(default_factory=lambda:MockConfig(variant='omit_lot',model_version='mock-candidate'))
class PredictionItem(impact.DraftItem):impact_item_ids:list[str]=Field(min_length=1,max_length=100)
class Prediction(ivd.Strict):items:list[PredictionItem]=Field(max_length=30)
def mock_provider(snap,config):
    # Fault injection only. This adapter never receives QA expected answers.
    if config.variant=='malformed':return {'items':'not-a-list'}
    rows=[]
    omit=config.variant=='omit_lot' or (config.variant=='conditional_omit_lot' and '[LIMITED-LOT]' in snap.get('reason',''))
    for d in snap['candidates']:
        if config.variant=='only_lot' and not any(x['kind']=='lot_application' for x in d['linked_records']):continue
        if d['document_revision_id'] not in snap['selected_document_ids']:continue
        linked=[x['id'] for x in d['linked_records'] if not omit or x['kind']!='lot_application']
        rows.append({'document_revision_id':d['document_revision_id'],'impact_item_ids':[d['document_revision_id']]+linked+(['MOCK-UNRELATED-IMPACT'] if config.variant=='extra' else []),'reason':'배포 계획 검토' if omit else '배포 계획과 로트 적용 기록의 문서 개정본 재검토','evidence_ids':list(snap['allowed_evidence'])+(['MOCK-OUTSIDE-EVIDENCE'] if config.variant=='invalid_evidence' else []),'missing_information':[]})
    return {'items':rows}
def evaluate_case(c,config):
    snap=c['source']['input'];expected=c['expected'];errors=[]
    try:
        raw=mock_provider(copy.deepcopy(snap),config);prediction=Prediction.model_validate(raw)
        projected={'items':[item.model_dump(exclude={'impact_item_ids'}) for item in prediction.items]};validated=impact.validate_draft(snap,projected)
        predicted={x for item in prediction.items for x in item.impact_item_ids};ids=[x for item in prediction.items for x in item.evidence_ids]
        schema=True;invalid=sum(x not in snap['allowed_evidence'] for x in ids);errors=validated['errors'];missing_evidence=sorted(set(expected['evidence_ids'])-set(ids))
    except (ValidationError,ValueError,TypeError,RuntimeError) as exc:
        schema=False;predicted=set();invalid=0;missing_evidence=expected['evidence_ids'];errors=[{'code':'mock_response_invalid','type':type(exc).__name__}]
    missing=sorted(set(expected['impact_item_ids'])-predicted);extra=sorted(predicted-set(expected['impact_item_ids']))
    return {'case_id':c['case_id'],'schema_pass':schema,'missing_impact_item_ids':missing,'extra_impact_item_ids':extra,'outside_evidence_count':invalid,'missing_expected_evidence_ids':missing_evidence,'validation_errors':errors,'structural_pass':bool(schema and not (missing or extra or invalid or missing_evidence or errors)),'source_human_judgement':c['source']['source_human_judgement'],'new_explanation_judgement':'not_assessed','judgement_note':'원본 초안의 QA 판단만 보존합니다. 새 응답의 의미 적합성은 자동 채점하지 않습니다.'}
def metrics(rows):return {'case_count':len(rows),'schema_pass_cases':sum(x['schema_pass'] for x in rows),'missing_impact_item_count':sum(len(x['missing_impact_item_ids']) for x in rows),'extra_impact_item_count':sum(len(x['extra_impact_item_ids']) for x in rows),'outside_evidence_count':sum(x['outside_evidence_count'] for x in rows),'structural_pass_cases':sum(x['structural_pass'] for x in rows)}
@router.post('/qa-regression-datasets/{id}/runs',status_code=201)
def run_evaluation(id:str,body:RunInput):
    qa(body.reviewer)
    with Session() as s:
        impact.guard(s);d=ivd.get(s,RegressionDataset,id)
        if d.status!='frozen':raise HTTPException(409,'확정한 데이터셋에서만 평가할 수 있습니다')
        code_hash=hashlib.sha256(Path(__file__).read_bytes()+Path(impact.__file__).read_bytes()).hexdigest()
        reference_revisions={c['case_id']:[{'id':id,'revision':ref['revision'],'kind':ref['kind']} for id,ref in sorted(c['source']['input']['allowed_evidence'].items())] for c in d.snapshot['cases']}
        conditions={'reference_revisions':reference_revisions,'dataset_id':id,'dataset_version':d.version,'dataset_digest':d.snapshot['digest'],'evaluation_code_version':EVALUATOR_VERSION,'evaluation_code_sha256':code_hash,'baseline':body.baseline.model_dump(),'candidate':body.candidate.model_dump(),'method':'mock','baseline_behavior_fingerprint':fingerprint({'variant':body.baseline.variant}),'candidate_behavior_fingerprint':fingerprint({'variant':body.candidate.variant}),'actual_external_calls':0}
        sig=fingerprint(conditions);old=s.scalar(select(RegressionRun).where(RegressionRun.signature==sig))
        if old:return {**serialized(old),'reused':True}
        cases=d.snapshot['cases'];baseline=[evaluate_case(c,body.baseline) for c in cases];candidate=[evaluate_case(c,body.candidate) for c in cases];server=[]
        for c in cases:
            expected=set(c['expected']['impact_item_ids']);predicted=universe(c['source']['input']);server.append({'case_id':c['case_id'],'missing_impact_item_ids':sorted(expected-predicted),'extra_impact_item_ids':sorted(predicted-expected),'mode':'frozen_server_rule_output_replay','rule_versions':c['source']['input']['rule_versions']})
        result={'conditions':conditions,'server_rules':{'cases':server,'missing_impact_item_count':sum(len(x['missing_impact_item_ids']) for x in server),'extra_impact_item_count':sum(len(x['extra_impact_item_ids']) for x in server)},'baseline':{'metrics':metrics(baseline),'cases':baseline},'candidate':{'metrics':metrics(candidate),'cases':candidate},'regressed_case_ids':[a['case_id'] for a,b in zip(baseline,candidate) if a['structural_pass'] and not b['structural_pass']],'human_review_status':'리뷰 미실시 · 합성 QA 기록만 있음','watermark':'가상 제품 · 검토용 예시'}
        r=RegressionRun(id=ivd.uid(),dataset_id=d.id,product_id=d.product_id,market=d.market,signature=sig,snapshot=result,created_at=ivd.now());s.add(r);audit(s,'qa_regression_evaluated',r.id);s.commit();return {**serialized(r),'reused':False}
@router.get('/qa-regression-runs/{id}')
def get_run(id:str):
    with Session() as s:return serialized(ivd.get(s,RegressionRun,id))

def sql_summary(s,product_id=None,market=None,start=None,end=None,error_type=None):
    from sqlalchemy import and_,or_,false
    conditions=[];p=security.principal.get()
    if p:conditions.append(or_(false(),*[and_(Feedback.product_id==g['product_id'],Feedback.market==g['market']) for g in p.grants]))
    if product_id:conditions.append(Feedback.product_id==product_id)
    if market:conditions.append(Feedback.market==market)
    if start:conditions.append(Feedback.created_at>=start.isoformat()+'T00:00:00+00:00')
    if end:conditions.append(Feedback.created_at<(end+timedelta(days=1)).isoformat()+'T00:00:00+00:00')
    if start and end and start>end:raise HTTPException(422,'기간 시작일은 종료일 이하여야 합니다')
    if error_type:conditions.append(select(FeedbackError.feedback_id).where(FeedbackError.feedback_id==Feedback.id,FeedbackError.error_type==error_type).correlate(Feedback).exists())
    def values():return (func.count(distinct(Feedback.id)),func.count(distinct(case((Feedback.action=='modify',Feedback.id)))),func.count(distinct(case((Feedback.action=='insufficient',Feedback.id)))))
    def counts(row):
        total,modified,insufficient=map(int,row)
        return {'reviewed_item_count':total,'modified_item_count':modified,'insufficient_item_count':insufficient,'modification_rate':modified/total if total else None,'status':'집계 완료' if total else '집계 데이터 없음'}
    total=counts(s.execute(select(*values()).where(*conditions)).one());groups=[]
    for error,n,m,i in s.execute(select(FeedbackError.error_type,*values()).join(Feedback,Feedback.id==FeedbackError.feedback_id).where(*conditions).group_by(FeedbackError.error_type)):
        groups.append({'error_type':error,'label':ERROR_LABELS[error],**counts((n,m,i))})
    day=func.substr(Feedback.created_at,1,10)
    periods=[{'product_id':pid,'market':m,'day_utc':d,**counts((n,changed,insufficient))} for pid,m,d,n,changed,insufficient in s.execute(select(Feedback.product_id,Feedback.market,day,*values()).where(*conditions).group_by(Feedback.product_id,Feedback.market,day))]
    return {'filters':{'product_id':product_id,'market':market,'start':str(start) if start else None,'end':str(end) if end else None,'error_type':error_type},'overall':total,'by_error_type':groups,'by_product_market_day':periods,'privacy':'집계에는 원문·수정문장·검토자 등 개인식별정보를 포함하지 않습니다','timezone':'UTC','human_review_status':'리뷰 미실시 · 합성 QA 기록만 있음'}
@router.get('/qa-feedback-summary')
def summary(product_id:str|None=None,market:Literal['KR','EU']|None=None,start:date|None=None,end:date|None=None,error_type:ErrorType|None=None):
    with Session() as s:return sql_summary(s,product_id,market,start,end,error_type)
@router.get('/qa-feedback-summary/export')
def summary_export(product_id:str|None=None,market:Literal['KR','EU']|None=None,start:date|None=None,end:date|None=None,error_type:ErrorType|None=None,format:Literal['json','markdown']='json'):
    with Session() as s:data=sql_summary(s,product_id,market,start,end,error_type)
    return export(data,format,'QA 피드백 집계')
def export(data,format,title):
    if format=='json':return data
    text='# '+title+'\n\n가상 제품 · 검토용 예시\n\n```json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n```\n';return Response(text,media_type='text/markdown; charset=utf-8')
@router.get('/review-feedback/{id}/export')
def feedback_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=feedback_dict(s,ivd.get(s,Feedback,id))
    return export(data,format,'QA 초안 피드백')
@router.get('/qa-regression-runs/{id}/export')
def run_export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:data=serialized(ivd.get(s,RegressionRun,id))
    return export(data,format,'QA 회귀 평가 · 모의 응답')

@router.get('/qa-regression-datasets/{id}/runs')
def list_runs(id:str):
    with Session() as s:
        ivd.get(s,RegressionDataset,id)
        return [serialized(r) for r in s.scalars(select(RegressionRun).where(RegressionRun.dataset_id==id).order_by(RegressionRun.created_at))]
