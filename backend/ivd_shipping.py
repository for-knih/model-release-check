"""Human internal shipping approval on locked, versioned document grounds."""
import copy
from datetime import date
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from pydantic import Field,model_validator
from sqlalchemy import select,func
from sqlalchemy.exc import IntegrityError
from .db import Session
from . import ivd,ivd_pms as pms,ivd_distribution as distribution
from .ivd_models import Product,Evidence
from .ivd_pms_models import Lot,Capa
from .ivd_distribution_models import DistributionPlan,DistributionConfirmation,LotDocumentApplication
from .ivd_recall_models import Shipment,ShipmentRevision
from .ivd_shipping_models import ShippingPolicy,ShippingRequest,ShippingVerification,ShippingApproval,ShipmentAuthorization,ShippingEvent,ShippingCancellation,ShipmentAdjustment,ShipmentReturn
from .specs import fingerprint
router=APIRouter(prefix='/ivd',tags=['IVD 출고 전 문서 검증'])
STATES={'hold':'내부 승인 보류','awaiting_approval':'승인 대기','approved':'내부 승인','shipped':'전량 출고 완료','partially_shipped':'부분 출고','closed':'출고·미출고 취소 마감'}
LABELS={'matched':'일치','unconfirmed':'적용 미확인','mismatch':'버전 불일치','criteria_needed':'배포 기준 확인 필요'}
def latest(s,cls,id):
    q=select(cls).where(cls.request_id==id)
    if cls is ShippingVerification:q=q.order_by(cls.version.desc())
    else:q=q.join(ShippingVerification,ShippingVerification.id==cls.verification_id).order_by(ShippingVerification.version.desc())
    return s.scalar(q.limit(1))
def locked(s,id):
    r=ivd.get(s,ShippingRequest,id);distribution.product_lock(s,r.product_id);s.refresh(r);return r
def event(s,r,kind,data):s.add(ShippingEvent(id=ivd.uid(),request_id=r.id,kind=kind,snapshot=data,created_at=ivd.now()))
class Policy(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    version:int=Field(ge=1)
    required_types:list[Literal['ifu','labeling']]=Field(min_length=1,max_length=2)
    reason:str=Field(min_length=1,max_length=3000)
    @model_validator(mode='after')
    def unique(self):
        if len(self.required_types)!=len(set(self.required_types)):raise ValueError('필수 문서 유형 중복')
        return self
@router.post('/shipping-policies',status_code=201)
def policy(body:Policy):
    with Session() as s:
        distribution.product_lock(s,body.product_id);old=s.scalar(select(ShippingPolicy).where(ShippingPolicy.product_id==body.product_id,ShippingPolicy.market==body.market,ShippingPolicy.version==body.version));snap=body.model_dump()
        if old:
            if old.snapshot!=snap:raise HTTPException(409,'정책 버전 불변: 새 버전을 등록하세요')
            return {'id':old.id,**old.snapshot}
        p=ShippingPolicy(id=ivd.uid(),product_id=body.product_id,market=body.market,version=body.version,snapshot=snap,created_at=ivd.now());s.add(p);s.commit();return {'id':p.id,**p.snapshot}
@router.get('/shipping-policies')
def policies(product_id:str|None=None,market:str|None=None):
    with Session() as s:
        q=select(ShippingPolicy)
        if product_id:q=q.where(ShippingPolicy.product_id==product_id)
        if market:q=q.where(ShippingPolicy.market==market)
        return [{'id':p.id,**p.snapshot} for p in s.scalars(q.order_by(ShippingPolicy.version))]

def grounds(s,r,basis_date=None,partial_check=True,covered_hold_ids=None):
    policy=s.scalar(select(ShippingPolicy).where(ShippingPolicy.product_id==r.product_id,ShippingPolicy.market==r.market).order_by(ShippingPolicy.version.desc()).limit(1));day=basis_date or r.spec['scheduled_on'];documents=[];blockers=[]
    if not policy:blockers.append({'document_type':None,'reason':'제품·시장별 필수 문서 설정 없음','plan_ids':[],'application_id':None})
    for kind in policy.snapshot['required_types'] if policy else []:
        plans=[p for p in s.scalars(select(DistributionPlan).where(DistributionPlan.product_id==r.product_id,DistributionPlan.market==r.market,DistributionPlan.document_type==kind).order_by(DistributionPlan.id)) if r.lot_id in p.definition['lot_ids'] and p.definition['effective_from']<=day<=p.definition['effective_until']]
        rows=[];reasons=[]
        for p in plans:
            confirmations=[{'id':c.id,'department':c.department,'snapshot':c.snapshot} for c in s.scalars(select(DistributionConfirmation).where(DistributionConfirmation.plan_id==p.id).order_by(DistributionConfirmation.department))]
            missing=sorted(set(p.definition['departments'])-{c['department'] for c in confirmations if c['snapshot']['document_id']==p.document_id})
            if missing:reasons.append('필수 부서 확인 누락: '+','.join(missing))
            rows.append({'id':p.id,'version':p.version,'state':p.state,'document_id':p.document_id,'definition':p.definition,'confirmations':confirmations,'missing_departments':missing})
        actual=s.scalar(select(LotDocumentApplication).where(LotDocumentApplication.lot_id==r.lot_id,LotDocumentApplication.document_type==kind).order_by(LotDocumentApplication.version.desc()).limit(1))
        if actual and actual.snapshot['work_date']>day:actual=None
        actual_data={'id':actual.id,'version':actual.version,'plan_id':actual.plan_id,'snapshot':actual.snapshot} if actual else None
        expected=plans[0].definition['document'] if len(plans)==1 else None;proof=[]
        if len(plans)!=1:
            status='criteria_needed';reasons.append('해당 예정일에 배포 계획 없음' if not plans else '배포 계획 범위 충돌: '+','.join(p.id for p in plans))
        elif plans[0].state not in ['ready','ended'] or rows[0]['missing_departments']:
            status='criteria_needed';reasons.append('확인 완료한 배포 기준이 아님')
        elif not actual:
            status='unconfirmed';reasons.append('예정일 이전 실제 적용 확인 기록 없음')
        else:
            status='matched' if actual.snapshot['actual_document']['id']==expected['id'] else 'mismatch'
            if status=='mismatch':reasons.append('예정 문서와 실제 적용 문서 개정본 불일치')
        if actual:
            ids=actual.snapshot.get('evidence_ids',[])
            if not ids:
                reasons.append('실제 적용 확인 증빙 누락')
                if status=='matched':status='unconfirmed'
            for eid in sorted(set(ids)):
                ev=s.get(Evidence,eid)
                if not ev or ev.product_id!=r.product_id:
                    proof.append({'id':eid,'missing':True});reasons.append('확인 증빙 없음 또는 다른 제품: '+eid)
                    if status=='matched':status='unconfirmed'
                    continue
                head=s.scalar(select(Evidence).where(Evidence.product_id==ev.product_id,Evidence.evidence_key==ev.evidence_key).order_by(Evidence.revision.desc()).limit(1))
                proof.append({'id':ev.id,'record':ivd.evidence_dict(ev),'latest_revision_id':head.id,'latest_revision':head.revision})
                if head.id!=ev.id:
                    reasons.append('확인 증빙 새 개정본 존재: 적용 기록에서 재확인 필요 '+eid)
                    if status=='matched':status='unconfirmed'
        d={'document_type':kind,'status':status,'status_label':LABELS[status],'expected_document':expected,'actual_application':actual_data,'plans':rows,'evidence':proof,'reasons':reasons};documents.append(d)
        if status!='matched' or reasons:
            blockers.extend({'document_type':kind,'reason':reason,'plan_ids':[p.id for p in plans],'application_id':actual.id if actual else None} for reason in reasons or [LABELS[status]])
    from . import ivd_holds as holds
    from .ivd_hold_models import LotSafety
    from . import ivd_partial_releases as partial
    from .ivd_partial_release_models import StorageUnit
    from .ivd_hold_models import StockPosition
    exempt=covered_hold_ids if covered_hold_ids is not None else partial.covered(s,r.spec.get('release_approval_id'))
    blockers.extend(holds.shipping_blockers(s,r.lot_id,exempt))
    context=None
    if partial_check and r.spec.get('release_approval_id'):
        context=partial.shipping_context(s,r,day,persist=True)
        blockers.extend({'document_type':None,'plan_ids':[],'application_id':None,**b} for b in context['blockers'])
    elif partial_check and s.scalar(select(StorageUnit.id).join(StockPosition,StockPosition.id==StorageUnit.position_id).where(StockPosition.lot_id==r.lot_id).limit(1)):
        blockers.append({'document_type':None,'reason':'보관 단위 관리 재고: 부분 해제 승인 ID를 지정하세요','plan_ids':[],'application_id':None})
    safety=s.get(LotSafety,r.lot_id)
    facts={'request_version':r.version,'request':r.spec,'policy':{'id':policy.id,**policy.snapshot} if policy else None,'documents':documents,'blockers':blockers,'result':'pass' if not blockers else 'hold','basis_date':day}
    if safety and safety.generation:facts['quality_generation']=safety.generation
    if context:facts['partial_release']=context
    return {**facts,'grounds_hash':fingerprint(facts)}
def verify(s,r,reviewer,reason,basis_date=None):
    g=grounds(s,r,basis_date) if basis_date else grounds(s,r);v=(s.scalar(select(func.max(ShippingVerification.version)).where(ShippingVerification.request_id==r.id)) or 0)+1
    e=ShippingVerification(id=ivd.uid(),request_id=r.id,version=v,snapshot={**copy.deepcopy(g),'reviewer':reviewer,'reason':reason},created_at=ivd.now());s.add(e);s.flush();r.state='awaiting_approval' if g['result']=='pass' else 'hold';event(s,r,'verified',{'verification_id':e.id,'version':v,'result':g['result'],'reviewer':reviewer,'reason':reason});return e

def detail(s,r):
    from . import ivd_holds as holds
    from .ivd_partial_releases import release_dict
    from .ivd_partial_release_models import PartialRelease
    partial=release_dict(s,ivd.get(s,PartialRelease,r.spec['release_approval_id'])) if r.spec.get('release_approval_id') else None
    return {'partial_release':partial,'lot_safety':holds.inventory(s,r.lot_id),'quantity_balance':balance(s,r),'cancellations':[{'id':x.id,'quantity':x.quantity,'snapshot':x.snapshot} for x in s.scalars(select(ShippingCancellation).where(ShippingCancellation.request_id==r.id))],'corrections':[{'id':x.id,'shipment_id':x.shipment_id,'version':x.version,'snapshot':x.snapshot} for x in s.scalars(select(ShipmentAdjustment).where(ShipmentAdjustment.request_id==r.id).order_by(ShipmentAdjustment.created_at))],'returns':[{'id':x.id,'receipt_id':x.receipt_id,'quantity':x.quantity,'snapshot':x.snapshot} for x in s.scalars(select(ShipmentReturn).where(ShipmentReturn.request_id==r.id))],'related_recalls':related_recalls(s,r),'id':r.id,'product_id':r.product_id,'lot_id':r.lot_id,'market':r.market,'version':r.version,'spec':r.spec,'state':r.state,'state_label':STATES[r.state],'created_at':r.created_at,'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,r.product_id).fictional else '내부 검토용','verifications':[{'id':x.id,'version':x.version,'snapshot':x.snapshot,'created_at':x.created_at} for x in s.scalars(select(ShippingVerification).where(ShippingVerification.request_id==r.id).order_by(ShippingVerification.version))],'approvals':[{'id':x.id,'verification_id':x.verification_id,'snapshot':x.snapshot,'created_at':x.created_at} for x in s.scalars(select(ShippingApproval).where(ShippingApproval.request_id==r.id).order_by(ShippingApproval.created_at))],'shipment_links':[{'id':x.id,'shipment_id':x.shipment_id,'approval_id':x.approval_id,'snapshot':x.snapshot,'effective_quantity':ivd.get(s,Shipment,x.shipment_id).quantity,'current_revision':ivd.get(s,Shipment,x.shipment_id).revision,'approval_basis':approval_basis(s,x.approval_id)} for x in s.scalars(select(ShipmentAuthorization).where(ShipmentAuthorization.request_id==r.id))],'history':[{'id':x.id,'kind':x.kind,'snapshot':x.snapshot,'created_at':x.created_at} for x in s.scalars(select(ShippingEvent).where(ShippingEvent.request_id==r.id).order_by(ShippingEvent.created_at))]}
class RequestInput(ivd.Actor):
    product_id:str
    lot_id:str
    market:Literal['KR','EU']
    scheduled_on:date
    quantity:int=Field(gt=0,le=1000000000)
    requester:str=Field(min_length=1,max_length=100)
    release_approval_id:str|None=None
@router.post('/shipping-requests',status_code=201)
def create(body:RequestInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    request_spec=body.model_dump(mode='json',exclude_none=True)
    digest=fingerprint(request_spec)
    with Session() as s:
        distribution.product_lock(s,body.product_id);old=s.scalar(select(ShippingRequest).where(ShippingRequest.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'같은 요청 키의 다른 출고 요청')
            return detail(s,old)
        l=ivd.get(s,Lot,body.lot_id)
        if (l.product_id,l.market)!=(body.product_id,body.market):raise HTTPException(422,'제품·시장·로트 불일치')
        if body.release_approval_id:
            from .ivd_partial_release_models import PartialRelease,StorageUnit
            from .ivd_hold_models import StockPosition
            from .ivd_partial_releases import used
            pr=ivd.get(s,PartialRelease,body.release_approval_id);unit=ivd.get(s,StorageUnit,pr.unit_id);position=ivd.get(s,StockPosition,unit.position_id)
            if position.lot_id!=l.id:raise HTTPException(422,'다른 제품·시장·로트 부분 해제 승인')
            if pr.state!='approved' or body.quantity>min(unit.available,pr.quantity-used(s,pr.id)):raise HTTPException(409,'부분 해제 승인 또는 실제 가용 잔량 확인 필요')
        r=ShippingRequest(id=ivd.uid(),product_id=body.product_id,lot_id=body.lot_id,market=body.market,version=1,spec=request_spec,state='hold',request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(r)
        try:s.flush()
        except IntegrityError:raise HTTPException(409,'동시 출고 요청 키 충돌')
        event(s,r,'requested',body.model_dump(mode='json'));verify(s,r,body.reviewer,'출고 요청 최초 검증');s.commit();return detail(s,r)
class Revision(ivd.Actor):
    scheduled_on:date
    quantity:int=Field(gt=0,le=1000000000)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/shipping-requests/{id}/revise')
def revise(id:str,body:Revision):
    with Session() as s:
        r=locked(s,id)
        b=balance(s,r)
        if b['remaining_quantity']<=0 and latest(s,ShippingApproval,id):raise HTTPException(409,'잔량이 없는 요청입니다')
        if (r.spec['quantity']!=body.quantity and (s.scalar(select(ShipmentAuthorization.id).where(ShipmentAuthorization.request_id==id).limit(1)) or b['cancelled_quantity'])):raise HTTPException(409,'부분 출고·취소 이후 승인 총수량은 변경할 수 없습니다')
        before=copy.deepcopy(r.spec);r.spec={**r.spec,'scheduled_on':body.scheduled_on.isoformat(),'quantity':body.quantity};r.version+=1;event(s,r,'request_revised',{'before':before,'after':r.spec,**body.model_dump(mode='json')});verify(s,r,body.reviewer,body.reason);s.commit();return detail(s,r)
class Review(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/shipping-requests/{id}/verify')
def reverify(id:str,body:Review):
    with Session() as s:
        r=locked(s,id)
        if latest(s,ShippingApproval,id) and balance(s,r)['remaining_quantity']<=0:raise HTTPException(409,'재검토할 잔량이 없습니다')
        verify(s,r,body.reviewer,body.reason);s.commit();return detail(s,r)
class Approve(Review):verification_id:str
@router.post('/shipping-requests/{id}/approve',status_code=201)
def approve(id:str,body:Approve,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint({'request_id':id,**body.model_dump()})
    with Session() as s:
        r=locked(s,id);old=s.scalar(select(ShippingApproval).where(ShippingApproval.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'승인 멱등 키 충돌')
            return {'approval_id':old.id,'request':detail(s,r),'reused':True}
        v=latest(s,ShippingVerification,id)
        if not v or v.id!=body.verification_id or r.state!='awaiting_approval':raise HTTPException(409,'최신 승인 대기 판정을 검토한 뒤 승인하세요')
        current=grounds(s,r)
        if current['grounds_hash']!=v.snapshot['grounds_hash'] or current['result']!='pass':
            e=verify(s,r,body.reviewer,'승인 시점 근거 변경 감지: '+body.reason);event(s,r,'approval_blocked',{'previous_verification_id':v.id,'verification_id':e.id,'reason':'근거 개정본 변경: 새 판정 재검토 필요'});s.commit();raise HTTPException(409,{'message':'근거가 변경돼 재검증했습니다. 최신 판정을 재검토하세요','request':detail(s,r)})
        approval=ShippingApproval(id=ivd.uid(),request_id=id,verification_id=v.id,request_key=idempotency_key,request_hash=digest,snapshot={'reviewer':body.reviewer,'reason':body.reason,'approved_at':ivd.now(),'grounds_hash':current['grounds_hash'],'verification_version':v.version,'request_version':r.version,'approved_quantity':r.spec['quantity']},created_at=ivd.now());s.add(approval);r.state='approved'
        try:s.flush()
        except IntegrityError:raise HTTPException(409,'동시 승인 키 충돌')
        event(s,r,'approved',{'approval_id':approval.id,**approval.snapshot});s.commit();return {'approval_id':approval.id,'request':detail(s,r),'reused':False}
class Record(Review):
    stock_position_id:str|None=None
    quantity:int|None=Field(default=None,gt=0,le=1000000000)
    customer:str=Field(min_length=1,max_length=200)
    slip_no:str=Field(min_length=1,max_length=100)
    line_no:str=Field(min_length=1,max_length=100)
    shipped_on:date
@router.post('/shipping-requests/{id}/record',status_code=201)
def record(id:str,body:Record,idempotency_key:str=Header(min_length=1,max_length=200)):
    request_data=body.model_dump(mode='json')
    if body.stock_position_id is None:request_data.pop('stock_position_id')
    digest=fingerprint({'request_id':id,**request_data})
    with Session() as s:
        r=locked(s,id);old=s.scalar(select(ShipmentAuthorization).where(ShipmentAuthorization.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'출고 멱등 키 충돌')
            return {'shipment_id':old.shipment_id,'approval_id':old.approval_id,'reused':True}
        from . import ivd_holds as holds
        holds.lock_lot(s,r.lot_id)
        from . import ivd_partial_releases as partial
        quality_blocked=holds.shipping_blockers(s,r.lot_id,partial.covered(s,r.spec.get('release_approval_id')))
        if quality_blocked:raise HTTPException(409,{'message':'품질 보류·재고 확인으로 출고 차단','blockers':quality_blocked,'hold_ids':[b['hold_id'] for b in quality_blocked if b['hold_id']]})
        a=latest(s,ShippingApproval,id)
        if r.state not in ['approved','partially_shipped'] or not a:raise HTTPException(409,'명시적인 내부 출고 승인 후 등록하세요')
        b=balance(s,r);quantity=body.quantity if body.quantity is not None else b['remaining_quantity']
        if quantity<=0 or quantity>b['remaining_quantity']:raise HTTPException(409,{'message':'남은 출고 가능 수량 초과','quantity_balance':b})
        if body.shipped_on>pms.today():raise HTTPException(422,'미래의 실제 출고는 기록할 수 없습니다')
        if body.shipped_on.isoformat()!=r.spec['scheduled_on']:
            v=verify(s,r,body.reviewer,'실제 출고 기준일 재검토',body.shipped_on.isoformat());event(s,r,'shipment_blocked',{'basis_date':body.shipped_on.isoformat(),'verification_id':v.id,'reason':'실제 출고일 기준의 예정일 변경·재승인 필요'});s.commit();raise HTTPException(409,{'message':'실제 출고일의 발효 조건을 재검증했습니다. 예정일 변경·재검토·재승인 후 잔량을 출고하세요','request':detail(s,r)})
        current=grounds(s,r)
        if current['grounds_hash']!=a.snapshot['grounds_hash'] or current['result']!='pass':
            e=verify(s,r,body.reviewer,'출고 등록 시점 근거 변경 감지');event(s,r,'shipment_blocked',{'approval_id':a.id,'verification_id':e.id,'reason':'승인 후 근거 변경: 재검토·재승인 필요'});s.commit();raise HTTPException(409,{'message':'승인 후 근거 변경: 재검토·재승인 필요','request':detail(s,r)})
        if body.shipped_on.isoformat()!=r.spec['scheduled_on'] or body.shipped_on>pms.today():raise HTTPException(422,'실제 출고일은 승인 예정일과 같고 현재 이전이어야 합니다. 날짜가 다르면 요청 변경·재승인하세요')
        if s.scalar(select(Shipment.id).where(Shipment.slip_no==body.slip_no,Shipment.line_no==body.line_no)):raise HTTPException(409,'기존 출고 전표·행 중복')
        position_id=holds.stock_out(s,r,quantity,body.stock_position_id)
        ship=Shipment(id=ivd.uid(),product_id=r.product_id,lot_id=r.lot_id,market=r.market,customer=body.customer,shipped_on=body.shipped_on.isoformat(),quantity=quantity,slip_no=body.slip_no,line_no=body.line_no,revision=1);s.add(ship)
        try:s.flush()
        except IntegrityError:raise HTTPException(409,'동시 출고 전표 등록 충돌')
        holds.stock_out(s,r,quantity,position_id,ship.id,body.reviewer)
        from .ivd_partial_release_models import ReleasedShipment
        released=s.scalar(select(ReleasedShipment).where(ReleasedShipment.shipment_id==ship.id))
        snap={**body.model_dump(mode='json'),'stock_position_id':position_id,'product_id':r.product_id,'lot_id':r.lot_id,'lot_number':ivd.get(s,Lot,r.lot_id).number,'market':r.market,'quantity':ship.quantity,'request_id':id,'approval_id':a.id,'grounds_hash':current['grounds_hash'],'approval_basis':approval_basis(s,a.id),'created_at':ivd.now()}
        if released:snap.update(release_approval_id=released.release_id,storage_unit_id=released.unit_id,partial_release_basis=copy.deepcopy(released.snapshot))
        s.add(ShipmentRevision(id=ivd.uid(),shipment_id=ship.id,version=1,snapshot=snap));link=ShipmentAuthorization(id=ivd.uid(),shipment_id=ship.id,request_id=id,approval_id=a.id,request_key=idempotency_key,request_hash=digest,snapshot=snap,created_at=ivd.now());s.add(link);s.flush();r.state='shipped' if balance(s,r)['remaining_quantity']==0 else 'partially_shipped';event(s,r,'shipment_recorded',{'shipment_id':ship.id,**snap})
        try:s.commit()
        except IntegrityError:raise HTTPException(409,'동시 출고 전표 등록 충돌. 기존 이력을 확인하세요')
        return {'shipment_id':ship.id,'approval_id':a.id,'reused':False}
class CapaReview(Review):capa_id:str
@router.post('/shipping-requests/{id}/capa-links',status_code=201)
def link_capa(id:str,body:CapaReview):
    with Session() as s:
        r=locked(s,id);ca=ivd.get(s,Capa,body.capa_id)
        if (ca.product_id,ca.market)!=(r.product_id,r.market):raise HTTPException(422,'제품·시장과 다른 CAPA')
        event(s,r,'capa_linked',body.model_dump());s.commit();return detail(s,r)
@router.get('/shipping-requests')
def requests(product_id:str|None=None,market:str|None=None):
    with Session() as s:
        q=select(ShippingRequest)
        if product_id:q=q.where(ShippingRequest.product_id==product_id)
        if market:q=q.where(ShippingRequest.market==market)
        return [detail(s,r) for r in s.scalars(q.order_by(ShippingRequest.created_at.desc()))]
@router.get('/shipping-requests/{id}')
def get_request(id:str):
    with Session() as s:return detail(s,ivd.get(s,ShippingRequest,id))

def approval_basis(s,id):
    a=ivd.get(s,ShippingApproval,id);v=ivd.get(s,ShippingVerification,a.verification_id)
    return {'approval_id':a.id,'decision':copy.deepcopy(a.snapshot),'verification_id':v.id,'verification':copy.deepcopy(v.snapshot)}

def balance(s,r):
    a=latest(s,ShippingApproval,r.id)
    cap=0 if not a else a.snapshot.get('approved_quantity',ivd.get(s,ShippingVerification,a.verification_id).snapshot['request']['quantity'])
    shipped=s.scalar(select(func.coalesce(func.sum(Shipment.quantity),0)).join(ShipmentAuthorization,ShipmentAuthorization.shipment_id==Shipment.id).where(ShipmentAuthorization.request_id==r.id))
    cancelled=s.scalar(select(func.coalesce(func.sum(ShippingCancellation.quantity),0)).where(ShippingCancellation.request_id==r.id))
    returned=s.scalar(select(func.coalesce(func.sum(ShipmentReturn.quantity),0)).where(ShipmentReturn.request_id==r.id))
    return {'approved_quantity':cap,'effective_shipped_quantity':shipped,'cancelled_quantity':cancelled,'remaining_quantity':cap-shipped-cancelled,'physical_return_quantity':returned,'formula':'승인 수량 − 누적 유효 출고 수량 − 취소한 미출고 수량'}

def related_recalls(s,r):
    from .ivd_recall_models import Recall,RecallRevision
    result=[]
    for recall in s.scalars(select(Recall).where(Recall.product_id==r.product_id).order_by(Recall.created_at)):
        if r.lot_id not in recall.lot_ids:continue
        versions=[]
        for v in s.scalars(select(RecallRevision).where(RecallRevision.recall_id==recall.id).order_by(RecallRevision.version)):
            targets=[t for t in v.snapshot['targets'] if t['lot_id']==r.lot_id and t['market']==r.market]
            shipments=[t for t in v.snapshot['shipments'] if t['lot_id']==r.lot_id and t['market']==r.market]
            versions.append({'id':v.id,'version':v.version,'targets':targets,'shipments':shipments,'reviewer':v.reviewer,'reason':v.reason,'created_at':v.created_at})
        result.append({'id':recall.id,'status':recall.status,'latest_version':recall.latest_version,'revisions':versions})
    return result

class Cancellation(Review):quantity:int=Field(gt=0,le=1000000000)
@router.post('/shipping-requests/{id}/cancel-remaining',status_code=201)
def cancel_remaining(id:str,body:Cancellation,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint({'request_id':id,**body.model_dump()})
    with Session() as s:
        r=locked(s,id);old=s.scalar(select(ShippingCancellation).where(ShippingCancellation.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'미출고 취소 멱등 키 충돌')
            return {'id':old.id,'quantity_balance':balance(s,r),'reused':True}
        b=balance(s,r)
        if not latest(s,ShippingApproval,id) or body.quantity>b['remaining_quantity']:raise HTTPException(409,{'message':'승인된 미출고 잔량 초과 취소 불가','quantity_balance':b})
        x=ShippingCancellation(id=ivd.uid(),request_id=id,quantity=body.quantity,request_key=idempotency_key,request_hash=digest,snapshot={**body.model_dump(),'before':b,'confirmed_at':ivd.now(),'kind':'unshipped_cancellation'},created_at=ivd.now());s.add(x);s.flush()
        if balance(s,r)['remaining_quantity']==0:r.state='closed'
        event(s,r,'remaining_cancelled',{'cancellation_id':x.id,**x.snapshot});s.commit();return {'id':x.id,'quantity_balance':balance(s,r),'reused':False}

class Adjustment(Review):
    quantity:int=Field(ge=0,le=1000000000)
    expected_revision:int=Field(ge=1)
    evidence_ids:list[str]=Field(default_factory=list,max_length=30)
@router.post('/shipping-requests/{id}/shipments/{shipment_id}/corrections',status_code=201)
def correct_slip(id:str,shipment_id:str,body:Adjustment,idempotency_key:str=Header(min_length=1,max_length=200)):
    from . import ivd_recall as recall
    from .ivd_recall_models import Recall
    digest=fingerprint({'request_id':id,'shipment_id':shipment_id,**body.model_dump()})
    with Session() as s:
        r=locked(s,id);old=s.scalar(select(ShipmentAdjustment).where(ShipmentAdjustment.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'출고 정정 멱등 키 충돌')
            return {'id':old.id,'snapshot':old.snapshot,'reused':True}
        ship=ivd.get(s,Shipment,shipment_id);link=s.scalar(select(ShipmentAuthorization).where(ShipmentAuthorization.shipment_id==shipment_id,ShipmentAuthorization.request_id==id))
        if not link:raise HTTPException(422,'요청과 다른 출고 전표')
        if ship.revision!=body.expected_revision:raise HTTPException(409,{'message':'최신 출고 개정본을 다시 검토하세요','revision':ship.revision})
        b=balance(s,r);delta=body.quantity-ship.quantity
        if delta>b['remaining_quantity']:raise HTTPException(409,{'message':'정정 후 승인 수량·취소 수량 초과','quantity_balance':b})
        if delta==0:raise HTTPException(422,'정정 전후 수량이 같습니다')
        pms.check_evidence(s,r.product_id,body.evidence_ids)
        customer_total=s.scalar(select(func.coalesce(func.sum(Shipment.quantity),0)).join(ShipmentAuthorization,ShipmentAuthorization.shipment_id==Shipment.id).where(ShipmentAuthorization.request_id==id,Shipment.customer==ship.customer))
        returned=sum(x.quantity for x in s.scalars(select(ShipmentReturn).where(ShipmentReturn.request_id==id)) if x.snapshot['customer']==ship.customer)
        if customer_total+delta<returned:raise HTTPException(409,'이미 연결된 실물 반품량보다 유효 출고량을 작게 정정할 수 없습니다')
        from . import ivd_holds as holds
        holds.adjust_stock_for_slip(s,ship,delta,body.reviewer,body.reason)
        for rid in s.scalars(select(Recall.id).where(Recall.product_id==r.product_id).order_by(Recall.id)):recall.lock(s,rid,closed=True)
        before={'quantity':ship.quantity,'revision':ship.revision};ship.quantity=body.quantity;ship.revision+=1
        snap={**body.model_dump(),'before':before,'after':{'quantity':ship.quantity,'revision':ship.revision},'kind':'entry_correction','shipment_id':ship.id,'approval_id':link.approval_id,'confirmed_at':ivd.now()}
        x=ShipmentAdjustment(id=ivd.uid(),request_id=id,shipment_id=ship.id,version=ship.revision,request_key=idempotency_key,request_hash=digest,snapshot=snap,created_at=ivd.now());s.add(x)
        revision={**recall.shipment_dict(s,ship),**snap,'reason':body.reason,'created_at':ivd.now()};s.add(ShipmentRevision(id=ivd.uid(),shipment_id=ship.id,version=ship.revision,snapshot=revision));s.flush()
        r.state='hold' if balance(s,r)['remaining_quantity']>0 else 'closed';event(s,r,'shipment_corrected',{'adjustment_id':x.id,**snap});s.commit();return {'id':x.id,'snapshot':snap,'quantity_balance':balance(s,r),'reused':False}

class ReturnInput(Review):
    receipt_id:str
    quantity:int=Field(gt=0,le=1000000000)
@router.post('/shipping-requests/{id}/returns',status_code=201)
def link_return(id:str,body:ReturnInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    from . import ivd_recall as recall
    from .ivd_recall_models import Recall,RecallReceipt,RecallAccount
    digest=fingerprint({'request_id':id,**body.model_dump()})
    with Session() as s:
        r=locked(s,id);old=s.scalar(select(ShipmentReturn).where(ShipmentReturn.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'반품 연결 멱등 키 충돌')
            return {'id':old.id,'quantity_balance':balance(s,r),'reused':True}
        receipt=ivd.get(s,RecallReceipt,body.receipt_id);rr=recall.lock(s,receipt.recall_id,closed=True);account=ivd.get(s,RecallAccount,receipt.account_id)
        if (rr.product_id,account.lot_id,account.market)!=(r.product_id,r.lot_id,r.market):raise HTTPException(422,'요청 제품·로트·시장과 다른 실제 회수 기록')
        if s.scalar(select(RecallReceipt.id).where(RecallReceipt.previous_id==receipt.id)):raise HTTPException(409,'정정된 입고입니다. 최신 입고를 연결하세요')
        allocated=s.scalar(select(func.coalesce(func.sum(ShipmentReturn.quantity),0)).where(ShipmentReturn.receipt_id==receipt.id))
        shipped=s.scalar(select(func.coalesce(func.sum(Shipment.quantity),0)).join(ShipmentAuthorization,ShipmentAuthorization.shipment_id==Shipment.id).where(ShipmentAuthorization.request_id==id,Shipment.customer==account.customer))
        returns=sum(x.quantity for x in s.scalars(select(ShipmentReturn).where(ShipmentReturn.request_id==id)) if x.snapshot['customer']==account.customer)
        if allocated+body.quantity>receipt.physical or returns+body.quantity>shipped:raise HTTPException(409,'실물 회수량 또는 해당 요청 거래처 유효 출고량 초과')
        snap={**body.model_dump(),'kind':'physical_return','customer':account.customer,'recall_id':rr.id,'account_id':account.id,'receipt':recall.receipt_dict(receipt),'confirmed_at':ivd.now()};x=ShipmentReturn(id=ivd.uid(),request_id=id,receipt_id=receipt.id,quantity=body.quantity,request_key=idempotency_key,request_hash=digest,snapshot=snap,created_at=ivd.now());s.add(x);s.flush();event(s,r,'physical_return_linked',{'return_id':x.id,**snap});s.commit();return {'id':x.id,'quantity_balance':balance(s,r),'reused':False}

@router.get('/shipments/{shipment_id}')
def slip_detail(shipment_id:str):
    from . import ivd_recall as recall
    with Session() as s:
        ship=ivd.get(s,Shipment,shipment_id);link=s.scalar(select(ShipmentAuthorization).where(ShipmentAuthorization.shipment_id==ship.id))
        return {'shipment':recall.shipment_dict(s,ship),'authorization':None if not link else {'id':link.id,'request_id':link.request_id,'snapshot':link.snapshot,'approval_basis':approval_basis(s,link.approval_id)},'history':[x.snapshot for x in s.scalars(select(ShipmentRevision).where(ShipmentRevision.shipment_id==ship.id).order_by(ShipmentRevision.version))],'corrections':[{'id':x.id,'snapshot':x.snapshot} for x in s.scalars(select(ShipmentAdjustment).where(ShipmentAdjustment.shipment_id==ship.id).order_by(ShipmentAdjustment.version))]}
