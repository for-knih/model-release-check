"""Approved document distribution and evidenced lot applications; no shipping mutation."""
import copy
from datetime import date,datetime,timezone
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from pydantic import Field,model_validator,field_validator
from sqlalchemy import select,update,func
from sqlalchemy.exc import IntegrityError
from .db import Session
from . import ivd,ivd_pms as pms
from .ivd_models import Product,Package,Document,Mapping,ChangeRequest,ChangeMarket
from .ivd_pms_models import Lot,Capa,CapaChange
from .ivd_distribution_models import DistributionPlan,DistributionConfirmation,LotDocumentApplication,DocumentDistributionEvent
from .specs import fingerprint

router=APIRouter(prefix='/ivd',tags=['IVD 문서 배포·로트 적용'])
STATES={'planned':'배포 계획','pending':'확인 대기','ready':'적용 가능','ended':'종료'}

def product_lock(s,id):
    if not s.execute(update(Product).where(Product.id==id).values(current_revision=Product.current_revision)).rowcount:raise HTTPException(404,'제품 없음')
def event(s,p,kind,data,application=None):
    x=DocumentDistributionEvent(id=ivd.uid(),plan_id=p.id,application_id=application,kind=kind,snapshot=data,created_at=ivd.now());s.add(x);return x

def conflicts(s,p):
    out=[];d=p.definition
    for x in s.scalars(select(DistributionPlan).where(DistributionPlan.product_id==p.product_id,DistributionPlan.market==p.market,DistributionPlan.document_type==p.document_type,DistributionPlan.id!=p.id,DistributionPlan.state.in_(['ready','ended']))):
        v=x.definition
        if set(d['lot_ids'])&set(v['lot_ids']) and d['effective_from']<=v['effective_until'] and v['effective_from']<=d['effective_until']:out.append(x.id)
    return sorted(out)

def plan_dict(s,p):
    confirmations=[{'id':x.id,'department':x.department,**x.snapshot,'registered_at':x.created_at} for x in s.scalars(select(DistributionConfirmation).where(DistributionConfirmation.plan_id==p.id).order_by(DistributionConfirmation.department))]
    missing=sorted(set(p.definition['departments'])-{x['department'] for x in confirmations});collision=conflicts(s,p)
    return {'id':p.id,'family_id':p.family_id,'version':p.version,'product_id':p.product_id,'market':p.market,'document_type':p.document_type,'document_id':p.document_id,'package_id':p.package_id,'change_id':p.change_id,'definition':p.definition,'state':p.state,'state_label':STATES[p.state],'confirmations':confirmations,'missing_departments':missing,'conflicting_plan_ids':collision,'blockers':[{'id':x,'reason':'필수 부서 확인 누락'} for x in missing]+[{'id':x,'reason':'로트 범위·유효 기간 중복'} for x in collision],'created_at':p.created_at,'history':[{'id':e.id,'kind':e.kind,**e.snapshot,'created_at':e.created_at} for e in s.scalars(select(DocumentDistributionEvent).where(DocumentDistributionEvent.plan_id==p.id).order_by(DocumentDistributionEvent.created_at,DocumentDistributionEvent.id))]}

class PlanInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    document_type:Literal['ifu','labeling']
    document_id:str
    package_id:str
    change_id:str|None=None
    effective_from:date
    effective_until:date
    lot_ids:list[str]=Field(min_length=1,max_length=500)
    departments:list[str]=Field(min_length=1,max_length=30)
    reason:str=Field(min_length=1,max_length=3000)
    @model_validator(mode='after')
    def valid(self):
        if self.effective_from>self.effective_until:raise ValueError('발효일·종료일 역전')
        if len(set(self.lot_ids))!=len(self.lot_ids) or len(set(self.departments))!=len(self.departments) or any(not x.strip() or len(x)>100 for x in self.departments):raise ValueError('중복 로트/부서 또는 빈 부서')
        return self

def create_plan(s,body,old=None):
    product_lock(s,body.product_id);pkg=ivd.get(s,Package,body.package_id);doc=ivd.get(s,Document,body.document_id)
    if (pkg.product_id,pkg.market)!=(body.product_id,body.market) or doc.product_id!=body.product_id or doc.section!='labeling':raise HTTPException(422,'제품·시장·설명서/표시사항 문서 불일치')
    if pkg.status!='internal_complete' or not s.scalar(select(Mapping.id).where(Mapping.package_id==pkg.id,Mapping.section=='labeling',Mapping.document_id==doc.id,Mapping.state=='satisfied',Mapping.applicability=='applicable')):raise HTTPException(409,'해당 개정본이 연결된 내부 검토 완료 패키지가 필요합니다')
    for id in body.lot_ids:
        l=ivd.get(s,Lot,id)
        if (l.product_id,l.market)!=(body.product_id,body.market):raise HTTPException(422,'계획 범위와 다른 제품·시장 로트')
    if body.change_id:
        ch=ivd.get(s,ChangeRequest,body.change_id);cm=s.scalar(select(ChangeMarket).where(ChangeMarket.change_id==ch.id,ChangeMarket.market==body.market))
        if ch.product_id!=body.product_id or not cm or cm.final_package_id!=pkg.id or ch.status!='internal_complete':raise HTTPException(422,'확정 변경 요청의 해당 시장 최종 패키지를 지정하세요')
    if old and (old.product_id,old.market,old.document_type)!=(body.product_id,body.market,body.document_type):raise HTTPException(422,'새 버전의 제품·시장·문서 유형은 같아야 합니다')
    family=old.family_id if old else ivd.uid();v=(s.scalar(select(func.max(DistributionPlan.version)).where(DistributionPlan.family_id==family)) or 0)+1
    definition=body.model_dump(mode='json');definition.update(document=ivd.document_dict(doc),package_version=pkg.version,product_revision_id=pkg.product_revision_id,watermark='가상 제품 · 검토용 예시' if ivd.get(s,Product,body.product_id).fictional else '내부 검토용')
    p=DistributionPlan(id=ivd.uid(),family_id=family,version=v,product_id=body.product_id,market=body.market,document_type=body.document_type,document_id=doc.id,package_id=pkg.id,change_id=body.change_id,definition=definition,state='planned',created_at=ivd.now());s.add(p);s.flush();event(s,p,'planned',{'reviewer':body.reviewer,'reason':body.reason,'previous_plan_id':old.id if old else None});return p
@router.post('/distribution-plans',status_code=201)
def register(body:PlanInput):
    with Session() as s:
        p=create_plan(s,body);s.commit();return plan_dict(s,p)
@router.post('/distribution-plans/{id}/versions',status_code=201)
def version(id:str,body:PlanInput):
    with Session() as s:
        p=create_plan(s,body,ivd.get(s,DistributionPlan,id));s.commit();return plan_dict(s,p)
@router.get('/distribution-plans')
def plans(product_id:str|None=None,market:str|None=None,document_id:str|None=None):
    with Session() as s:
        q=select(DistributionPlan)
        for key,v in [('product_id',product_id),('market',market),('document_id',document_id)]:
            if v:q=q.where(getattr(DistributionPlan,key)==v)
        return [plan_dict(s,p) for p in s.scalars(q.order_by(DistributionPlan.created_at.desc()))]
@router.get('/distribution-plans/{id}')
def detail(id:str):
    with Session() as s:return plan_dict(s,ivd.get(s,DistributionPlan,id))
class Transition(ivd.Actor):
    state:Literal['pending','ready','ended']
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/distribution-plans/{id}/state')
def transition(id:str,body:Transition):
    with Session() as s:
        p=ivd.get(s,DistributionPlan,id);product_lock(s,p.product_id);s.refresh(p)
        if body.state==p.state:return plan_dict(s,p)
        if {'planned':'pending','pending':'ready','ready':'ended'}.get(p.state)!=body.state:raise HTTPException(409,'배포 계획 → 확인 대기 → 적용 가능 → 종료 순서입니다')
        if body.state=='ready':
            d=plan_dict(s,p)
            if d['blockers']:raise HTTPException(409,{'message':'배포 확정 제한','blockers':d['blockers'],'conflicting_plan_ids':d['conflicting_plan_ids']})
        p.state=body.state;event(s,p,'state_changed',body.model_dump());s.commit();return plan_dict(s,p)
class Confirmation(ivd.Actor):
    department:str=Field(min_length=1,max_length=100)
    document_id:str
    confirmed_at:datetime
    @field_validator('confirmed_at')
    @classmethod
    def aware(cls,v):
        if v.tzinfo is None or v.utcoffset() is None or v>datetime.now(timezone.utc):raise ValueError('확인 일시는 현재 이전의 오프셋 포함 시각이 필요합니다')
        return v
@router.post('/distribution-plans/{id}/confirmations',status_code=201)
def confirm(id:str,body:Confirmation):
    with Session() as s:
        p=ivd.get(s,DistributionPlan,id);product_lock(s,p.product_id);s.refresh(p)
        if p.state!='pending':raise HTTPException(409,'확인 대기 상태에서만 부서 확인 가능')
        if body.document_id!=p.document_id or body.department not in p.definition['departments']:raise HTTPException(422,'해당 계획의 문서 개정본·필수 부서를 확인하세요')
        previous=s.scalar(select(DistributionConfirmation).where(DistributionConfirmation.plan_id==id,DistributionConfirmation.department==body.department));snap=body.model_dump(mode='json')
        if previous:
            if previous.snapshot!=snap:raise HTTPException(409,'이미 저장된 부서 확인은 덮어쓸 수 없습니다')
        else:s.add(DistributionConfirmation(id=ivd.uid(),plan_id=id,department=body.department,snapshot=snap,created_at=ivd.now()));event(s,p,'department_confirmed',snap)
        s.commit();return plan_dict(s,p)

def app_dict(s,a):
    return {'id':a.id,'plan_id':a.plan_id,'lot_id':a.lot_id,'document_type':a.document_type,'version':a.version,'previous_id':a.previous_id,'snapshot':a.snapshot,'created_at':a.created_at,'reviews':[{'id':e.id,**e.snapshot,'created_at':e.created_at} for e in s.scalars(select(DocumentDistributionEvent).where(DocumentDistributionEvent.application_id==a.id,DocumentDistributionEvent.kind=='mismatch_review').order_by(DocumentDistributionEvent.created_at))]}
class Application(ivd.Actor):
    plan_id:str
    lot_id:str
    document_id:str
    work_date:date
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    previous_id:str|None=None
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/document-applications',status_code=201)
def apply(body:Application,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump(mode='json'))
    with Session() as s:
        p=ivd.get(s,DistributionPlan,body.plan_id);product_lock(s,p.product_id);s.refresh(p)
        old=s.scalar(select(LotDocumentApplication).where(LotDocumentApplication.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'같은 키의 다른 적용 기록')
            return app_dict(s,old)
        l=ivd.get(s,Lot,body.lot_id);doc=ivd.get(s,Document,body.document_id)
        if (l.product_id,l.market)!=(p.product_id,p.market) or l.id not in p.definition['lot_ids'] or doc.product_id!=p.product_id or doc.section!='labeling':raise HTTPException(422,'계획·제품·시장·로트·문서 범위 불일치')
        if p.state not in ['ready','ended']:raise HTTPException(409,'확정된 배포 계획이 필요합니다')
        if not p.definition['effective_from']<=body.work_date.isoformat()<=p.definition['effective_until']:raise HTTPException(422,'작업일이 계획 유효 기간 밖입니다')
        if body.work_date>date.today():raise HTTPException(422,'미래 실제 적용 기록은 등록할 수 없습니다')
        pms.check_evidence(s,p.product_id,body.evidence_ids)
        latest=s.scalar(select(LotDocumentApplication).where(LotDocumentApplication.lot_id==l.id,LotDocumentApplication.document_type==p.document_type).order_by(LotDocumentApplication.version.desc()).limit(1))
        if (latest.id if latest else None)!=body.previous_id:raise HTTPException(409,{'message':'최신 적용 기록을 previous_id로 지정하고 정정 사유를 남기세요','latest_id':latest.id if latest else None})
        expected=copy.deepcopy(p.definition['document']);actual=ivd.document_dict(doc);snap={**body.model_dump(mode='json'),'product_id':p.product_id,'market':p.market,'lot_number':l.number,'plan_version':p.version,'expected_document':expected,'actual_document':actual,'status':'matched' if doc.id==p.document_id else 'mismatch','status_label':'일치' if doc.id==p.document_id else '버전 불일치','confirmed_at':ivd.now()}
        a=LotDocumentApplication(id=ivd.uid(),plan_id=p.id,lot_id=l.id,document_type=p.document_type,version=1 if not latest else latest.version+1,previous_id=body.previous_id,request_key=idempotency_key,request_hash=digest,snapshot=snap,created_at=ivd.now());s.add(a);s.flush();event(s,p,'application_recorded',{'application_id':a.id,'version':a.version,'reviewer':body.reviewer,'reason':body.reason,'previous_id':body.previous_id},a.id);s.commit();return app_dict(s,a)
class MismatchReview(ivd.Actor):
    reason:str=Field(min_length=1,max_length=3000)
    capa_id:str|None=None
    change_id:str|None=None
@router.post('/document-applications/{id}/reviews',status_code=201)
def review(id:str,body:MismatchReview):
    with Session() as s:
        a=ivd.get(s,LotDocumentApplication,id);p=ivd.get(s,DistributionPlan,a.plan_id);product_lock(s,p.product_id)
        if a.snapshot['status']!='mismatch':raise HTTPException(409,'버전 불일치 기록의 검토입니다')
        if body.capa_id:
            ca=ivd.get(s,Capa,body.capa_id)
            if (ca.product_id,ca.market)!=(p.product_id,p.market):raise HTTPException(422,'다른 제품·시장 CAPA')
        if body.change_id:
            ch=ivd.get(s,ChangeRequest,body.change_id)
            if ch.product_id!=p.product_id or not s.scalar(select(ChangeMarket.id).where(ChangeMarket.change_id==ch.id,ChangeMarket.market==p.market)):raise HTTPException(422,'다른 제품·시장 변경 요청')
        event(s,p,'mismatch_review',body.model_dump(),a.id);s.commit();return app_dict(s,a)
@router.get('/document-applications/{id}')
def get_application(id:str):
    with Session() as s:return app_dict(s,ivd.get(s,LotDocumentApplication,id))

def lot_detail(s,l,as_of):
    rows=[]
    plans=list(s.scalars(select(DistributionPlan).where(DistributionPlan.product_id==l.product_id,DistributionPlan.market==l.market).order_by(DistributionPlan.created_at)))
    for p in plans:
        if l.id not in p.definition['lot_ids']:continue
        active=p.state in ['ready','ended'] and p.definition['effective_from']<=as_of<=p.definition['effective_until']
        apps=list(s.scalars(select(LotDocumentApplication).where(LotDocumentApplication.plan_id==p.id,LotDocumentApplication.lot_id==l.id).order_by(LotDocumentApplication.version)))
        # A correction is one linear chain per lot/type. Show each plan's history explicitly.
        applicable=[x for x in apps if x.snapshot['work_date']<=as_of];actual=applicable[-1] if applicable else None
        status='not_effective' if not active else ('unconfirmed' if not actual else 'mismatch' if actual.snapshot['actual_document']['id']!=p.document_id else 'matched')
        rows.append({'plan':plan_dict(s,p),'active_on_date':active,'expected_document':p.definition['document'] if active else None,'actual':app_dict(s,actual) if actual else None,'history':[app_dict(s,x) for x in apps],'status':status,'status_label':{'unconfirmed':'적용 미확인','mismatch':'버전 불일치','matched':'일치','not_effective':'기준 미발효 또는 유효 기간 밖'}[status]})
    return {'lot_id':l.id,'lot_number':l.number,'market':l.market,'product_id':l.product_id,'as_of':as_of,'original_package_id':l.package_id,'items':rows,'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,l.product_id).fictional else '내부 검토용'}
@router.get('/lots/{id}/document-applications')
def get_lot(id:str,as_of:date|None=None):
    with Session() as s:return lot_detail(s,ivd.get(s,Lot,id),(as_of or date.today()).isoformat())

@router.get('/documents/{id}/distribution')
def document_detail(id:str):
    with Session() as s:
        doc=ivd.get(s,Document,id);dp=list(s.scalars(select(DistributionPlan).where(DistributionPlan.document_id==id).order_by(DistributionPlan.created_at)))
        return {'document':ivd.document_dict(doc),'plans':[plan_dict(s,p) for p in dp],'lots':[lot_detail(s,ivd.get(s,Lot,lid),date.today().isoformat()) for lid in sorted({l for p in dp for l in p.definition['lot_ids']})],'observed_applications':[app_dict(s,a) for a in s.scalars(select(LotDocumentApplication).join(DistributionPlan,DistributionPlan.id==LotDocumentApplication.plan_id).where(DistributionPlan.product_id==doc.product_id).order_by(LotDocumentApplication.created_at)) if a.snapshot['actual_document']['id']==id]}
