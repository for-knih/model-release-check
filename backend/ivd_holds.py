"""Market-scoped lot holds, shared warehouse isolation and human release decisions."""
import copy
from datetime import datetime,timezone
from typing import Literal
from fastapi import APIRouter,Header,HTTPException
from pydantic import Field,field_validator,model_validator
from sqlalchemy import select,update,func
from .db import Session
from . import ivd,ivd_distribution as distribution,ivd_pms as pms,ivd_recall as recall
from .ivd_models import Product,Evidence
from .ivd_pms_models import Lot,Complaint,Capa,ComplaintCapa
from .ivd_trend_models import QualitySignal
from .ivd_recall_models import Shipment,ShipmentRevision,Recall,RecallRevision
from .ivd_hold_models import LotSafety,QualityHold,StockPosition,StockMovement,QuarantineCount,HoldEvent
from .specs import fingerprint
router=APIRouter(prefix='/ivd',tags=['IVD 품질 보류·재고 격리'])
ACTIVE=['applied','quarantined','release_review']
LABELS={'requested':'보류 요청','applied':'보류 적용','quarantined':'격리 확인','release_review':'해제 검토','released':'해제'}

def lock_lot(s,lot_id):
    lot=ivd.get(s,Lot,lot_id);distribution.product_lock(s,lot.product_id)
    state=s.get(LotSafety,lot_id)
    if not state:state=LotSafety(lot_id=lot_id,epoch=0,generation=0,tracking=False);s.add(state);s.flush()
    s.execute(update(LotSafety).where(LotSafety.lot_id==lot_id).values(epoch=LotSafety.epoch+1));s.refresh(state)
    return lot,state

def active(s,lot_id):return list(s.scalars(select(QualityHold).where(QualityHold.lot_id==lot_id,QualityHold.state.in_(ACTIVE)).order_by(QualityHold.id)))
def proof(s,pid,ids):
    pms.check_evidence(s,pid,ids);return [ivd.evidence_dict(ivd.get(s,Evidence,i)) for i in sorted(set(ids))]
def event(s,h,kind,snapshot):s.add(HoldEvent(id=ivd.uid(),hold_id=h.id,kind=kind,snapshot=snapshot,created_at=ivd.now()))
def latest_count(s,id):return s.scalar(select(QuarantineCount).where(QuarantineCount.position_id==id).order_by(QuarantineCount.version.desc()).limit(1))

def shipped(s,lot):
    ships=[];totals={}
    for x in s.scalars(select(Shipment).where(Shipment.lot_id==lot.id,Shipment.market==lot.market,Shipment.product_id==lot.product_id).order_by(Shipment.id)):
        rev=s.scalar(select(ShipmentRevision).where(ShipmentRevision.shipment_id==x.id,ShipmentRevision.version==x.revision));ships.append({'id':x.id,'revision':x.revision,'revision_id':rev.id if rev else None,'customer':x.customer,'quantity':x.quantity,'market':x.market,'shipped_on':x.shipped_on});totals[x.customer]=totals.get(x.customer,0)+x.quantity
    return {'shipments':ships,'customers':[{'customer':k,'quantity':v} for k,v in sorted(totals.items())],'total':sum(totals.values())}

def inventory(s,lot_id):
    lot=ivd.get(s,Lot,lot_id);holds=active(s,lot_id);positions=[]
    for p in s.scalars(select(StockPosition).where(StockPosition.lot_id==lot_id).order_by(StockPosition.id)):
        count=latest_count(s,p.id);current=bool(count and count.snapshot['position_version']==p.version);snap=count.snapshot if count else None
        positions.append({'id':p.id,'warehouse':p.warehouse,'location':p.location,'book_quantity':p.quantity,'version':p.version,'physical_quantity':snap['physical_quantity'] if snap else None,'confirmed_quarantine_quantity':snap['quarantine_quantity'] if snap else None,'effective_quarantine_quantity':snap['quarantine_quantity'] if snap and holds else 0,'difference':snap['physical_quantity']-p.quantity if snap else None,'current_confirmation':current,'count_id':count.id if count else None,'confirmation':snap,'history':[{'id':c.id,'version':c.version,'previous_id':c.previous_id,'snapshot':c.snapshot,'created_at':c.created_at} for c in s.scalars(select(QuarantineCount).where(QuarantineCount.position_id==p.id).order_by(QuarantineCount.version))]})
    from .ivd_shipping_models import ShippingCancellation,ShippingRequest
    cancelled=s.scalar(select(func.coalesce(func.sum(ShippingCancellation.quantity),0)).join(ShippingRequest,ShippingRequest.id==ShippingCancellation.request_id).where(ShippingRequest.lot_id==lot_id))
    return {'lot_id':lot.id,'lot_number':lot.number,'product_id':lot.product_id,'market':lot.market,'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,lot.product_id).fictional else '내부 품질 검토용','status':'재고 원장 있음' if positions else '재고 확인 필요','positions':positions,'book_total':sum(p['book_quantity'] for p in positions) if positions else None,'physical_total':sum(p['physical_quantity'] for p in positions) if positions and all(p['physical_quantity'] is not None for p in positions) else None,'quarantine_total':sum(p['effective_quarantine_quantity'] for p in positions) if positions else None,'active_hold_ids':[h.id for h in holds],'unshipped_cancelled_quantity':cancelled,'cancel_note':'출고 요청 취소 수량은 창고 재고로 합산하지 않습니다','quality_generation':s.get(LotSafety,lot_id).generation if s.get(LotSafety,lot_id) else 0,'shipped':shipped(s,lot)}

def blockers(s,h):
    inv=inventory(s,h.lot_id);out=[]
    if not inv['positions']:out.append({'id':h.lot_id,'reason':'재고 확인 필요: 창고 원장 없음'})
    for p in inv['positions']:
        if not p['current_confirmation']:out.append({'id':p['id'],'reason':'현재 재고 개정본의 실물·격리 확인 필요'})
        elif p['physical_quantity']!=p['book_quantity']:out.append({'id':p['id'],'reason':'장부/실물 차이 미해결: 장부 정정과 새 확인 필요'})
        elif p['confirmed_quarantine_quantity']!=p['physical_quantity']:out.append({'id':p['id'],'reason':'실물 재고 전량 격리 확인 필요'})
    if h.applied and h.applied['shipped']['total'] and not h.recall_id:out.append({'id':h.id,'reason':'기출고 회수 검토 연결 필요'})
    if h.recall_id and not ivd.get(s,Recall,h.recall_id).latest_version:out.append({'id':h.recall_id,'reason':'회수 대상 개정본 검토·확정 필요'})
    from .ivd_dispositions import release_blockers
    out.extend(release_blockers(s,h.lot_id))
    return out

def inventory_hash(s,h):
    inv=inventory(s,h.lot_id)
    return fingerprint([{'id':p['id'],'version':p['version'],'book':p['book_quantity'],'count_id':p['count_id'],'confirmation':p['confirmation']} for p in inv['positions']])
def hold_dict(s,h):
    return {'id':h.id,'product_id':h.product_id,'lot_id':h.lot_id,'market':h.market,'source_kind':h.source_kind,'source_id':h.source_id,'state':h.state,'state_label':LABELS[h.state],'reason':h.reason,'requester':h.requester,'evidence_ids':h.evidence_ids,'created_at':h.created_at,'applied':h.applied,'release_request':h.release_request,'release_decision':h.release_decision,'recall_id':h.recall_id,'blockers':[] if h.state=='released' else blockers(s,h),'inventory':inventory(s,h.lot_id),'history':[{'id':e.id,'kind':e.kind,'snapshot':e.snapshot,'created_at':e.created_at} for e in s.scalars(select(HoldEvent).where(HoldEvent.hold_id==h.id).order_by(HoldEvent.created_at))]}

def shipping_blockers(s,lot_id,covered_hold_ids=None):
    result=[{'document_type':None,'reason':'활성 품질 보류: '+h.reason,'hold_id':h.id,'plan_ids':[],'application_id':None} for h in active(s,lot_id) if h.id not in (covered_hold_ids or [])]
    state=s.get(LotSafety,lot_id)
    if state and state.tracking and not s.scalar(select(StockPosition.id).where(StockPosition.lot_id==lot_id).limit(1)):result.append({'document_type':None,'reason':'재고 확인 필요: 창고 원장 없음','hold_id':None,'plan_ids':[],'application_id':None})
    return result

def stock_out(s,r,quantity,position_id,ship_id=None,actor=None):
    lot,state=lock_lot(s,r.lot_id)
    from . import ivd_partial_releases as partial
    if r.spec.get('release_approval_id'):return partial.debit(s,r,quantity,position_id,ship_id,actor or r.spec['requester'])
    from .ivd_partial_release_models import StorageUnit
    if s.scalar(select(StorageUnit.id).join(StockPosition,StockPosition.id==StorageUnit.position_id).where(StockPosition.lot_id==lot.id).limit(1)):raise HTTPException(409,'보관 단위 관리 재고는 부분 해제 승인에 연결해 출고하세요')
    blocked=shipping_blockers(s,lot.id)
    if blocked:raise HTTPException(409,{'message':'품질 보류·재고 확인으로 출고 차단','blockers':blocked,'hold_ids':[x['hold_id'] for x in blocked if x['hold_id']]})
    if not state.tracking:return None
    positions=list(s.scalars(select(StockPosition).where(StockPosition.lot_id==lot.id)))
    p=next((p for p in positions if p.id==position_id),None) if position_id else positions[0] if len(positions)==1 else None
    if not p:raise HTTPException(422,'제품·시장·로트의 출고 창고 위치를 지정하세요')
    if p.quantity<quantity:raise HTTPException(409,{'message':'창고 장부 재고 부족','position_id':p.id,'available':p.quantity})
    if ship_id:
        before=p.quantity;p.quantity-=quantity;p.version+=1;s.add(StockMovement(id=ivd.uid(),position_id=p.id,shipment_id=ship_id,kind='shipment',delta=-quantity,request_key='shipment:'+ship_id,request_hash=fingerprint([ship_id,quantity]),snapshot={'before':before,'after':p.quantity,'version':p.version,'request_id':r.id,'reviewer':actor or r.spec['requester'],'created_at':ivd.now()},created_at=ivd.now()))
    return p.id

def adjust_stock_for_slip(s,ship,delta,reviewer,reason):
    lot,state=lock_lot(s,ship.lot_id)
    from .ivd_partial_releases import adjust_slip
    if adjust_slip(s,ship,delta,reviewer,reason):return
    movement=s.scalar(select(StockMovement).where(StockMovement.shipment_id==ship.id,StockMovement.kind=='shipment'))
    if not movement:
        if state.tracking:
            for p in s.scalars(select(StockPosition).where(StockPosition.lot_id==lot.id)):
                p.version+=1;s.add(StockMovement(id=ivd.uid(),position_id=p.id,shipment_id=ship.id,kind='legacy_correction_review',delta=0,request_key='legacy-correction:'+ship.id+':'+str(ship.revision+1)+':'+p.id,request_hash=fingerprint([ship.id,ship.revision,delta,p.id]),snapshot={'reviewer':reviewer,'reason':reason,'note':'원본 출고의 창고 위치 연결 없음. 실제 수량 대사·새 확인 필요','version':p.version},created_at=ivd.now()))
        return
    p=ivd.get(s,StockPosition,movement.position_id)
    if p.quantity-delta<0:raise HTTPException(409,'출고 입력 정정 후 장부 재고 음수 방지')
    before=p.quantity;p.quantity-=delta;p.version+=1;s.add(StockMovement(id=ivd.uid(),position_id=p.id,shipment_id=ship.id,kind='entry_correction',delta=-delta,request_key='shipment-correction:'+ship.id+':'+str(ship.revision+1),request_hash=fingerprint([ship.id,ship.revision,delta]),snapshot={'before':before,'after':p.quantity,'version':p.version,'reviewer':reviewer,'reason':reason},created_at=ivd.now()))

class HoldInput(ivd.Actor):
    product_id:str
    lot_id:str
    market:Literal['KR','EU']
    source_kind:Literal['complaint','signal','capa']
    source_id:str
    reason:str=Field(min_length=1,max_length=3000)
    requester:str=Field(min_length=1,max_length=100)
    evidence_ids:list[str]=Field(default_factory=list,max_length=30)
@router.post('/quality-holds',status_code=201)
def create_hold(body:HoldInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump())
    with Session() as s:
        lot,state=lock_lot(s,body.lot_id);old=s.scalar(select(QualityHold).where(QualityHold.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'보류 멱등 키 충돌')
            return hold_dict(s,old)
        obj=ivd.get(s,{'complaint':Complaint,'signal':QualitySignal,'capa':Capa}[body.source_kind],body.source_id)
        if (lot.product_id,lot.market)!=(body.product_id,body.market) or (obj.product_id,obj.market)!=(lot.product_id,lot.market):raise HTTPException(422,'보류 제품·시장·원본 범위 불일치')
        if body.source_kind=='complaint' and obj.lot_id and obj.lot_id!=lot.id:raise HTTPException(422,'다른 로트의 불만')
        if body.source_kind=='signal' and lot.id not in {x['id'] for x in obj.snapshot.get('aggregation',{}).get('lots',[])}:raise HTTPException(422,'신호에 포함되지 않은 로트')
        proof(s,lot.product_id,body.evidence_ids);h=QualityHold(id=ivd.uid(),product_id=lot.product_id,lot_id=lot.id,market=lot.market,source_kind=body.source_kind,source_id=body.source_id,state='requested',reason=body.reason,requester=body.requester,evidence_ids=body.evidence_ids,request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(h);s.flush();event(s,h,'requested',body.model_dump());s.commit();return hold_dict(s,h)
class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/quality-holds/{id}/apply')
def apply_hold(id:str,body:Reason):
    with Session() as s:
        h=ivd.get(s,QualityHold,id);lot,state=lock_lot(s,h.lot_id);s.refresh(h)
        if h.state in ACTIVE:return hold_dict(s,h)
        if h.state!='requested':raise HTTPException(409,'해제된 보류는 다시 적용하지 않습니다')
        h.applied={'reason':body.reason,'reviewer':body.reviewer,'applied_at':ivd.now(),'evidence':proof(s,lot.product_id,h.evidence_ids),'shipped':shipped(s,lot)};h.state='applied';state.generation+=1;state.tracking=True
        s.flush()
        from .ivd_partial_releases import on_hold_applied
        on_hold_applied(s,h)
        from .ivd_shipping_models import ShippingRequest
        from .ivd_shipping import event as shipping_event
        for sr in s.scalars(select(ShippingRequest).where(ShippingRequest.lot_id==lot.id,ShippingRequest.state.not_in(['shipped','closed']))):
            sr.state='hold';shipping_event(s,sr,'quality_hold_applied',{'hold_id':h.id,'reason':h.reason})
        event(s,h,'applied',h.applied);s.commit();return hold_dict(s,h)
class Receipt(Reason):
    kind:Literal['receipt','opening']='receipt'
    lot_id:str
    warehouse:str=Field(min_length=1,max_length=100)
    location:str=Field(min_length=1,max_length=100)
    quantity:int=Field(ge=0,le=1000000000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
@router.post('/inventory/receipts',status_code=201)
def receive(body:Receipt,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump())
    with Session() as s:
        lot,state=lock_lot(s,body.lot_id);old=s.scalar(select(StockMovement).where(StockMovement.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'재고 입고 키 충돌')
            return inventory(s,lot.id)
        if body.kind=='receipt' and body.quantity==0:raise HTTPException(422,'실제 입고 수량은 양수여야 합니다')
        refs=proof(s,lot.product_id,body.evidence_ids);p=s.scalar(select(StockPosition).where(StockPosition.lot_id==lot.id,StockPosition.warehouse==body.warehouse,StockPosition.location==body.location))
        if not p:p=StockPosition(id=ivd.uid(),lot_id=lot.id,warehouse=body.warehouse,location=body.location,quantity=0,version=0,created_at=ivd.now());s.add(p);s.flush()
        if body.kind=='opening' and p.version:raise HTTPException(409,'이미 등록된 위치에는 개시 잔고를 다시 더할 수 없습니다')
        before=p.quantity;p.quantity+=body.quantity;p.version+=1;state.tracking=True;s.add(StockMovement(id=ivd.uid(),position_id=p.id,kind=body.kind,delta=body.quantity,request_key=idempotency_key,request_hash=digest,snapshot={**body.model_dump(),'before':before,'after':p.quantity,'version':p.version,'evidence':refs,'confirmed_at':ivd.now()},created_at=ivd.now()));s.commit();return inventory(s,lot.id)
class StockAdjustment(Reason):
    expected_version:int=Field(ge=1)
    quantity:int=Field(ge=0)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
@router.post('/inventory/positions/{id}/adjustments',status_code=201)
def adjust_position(id:str,body:StockAdjustment,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint({'position_id':id,**body.model_dump()})
    with Session() as s:
        p=ivd.get(s,StockPosition,id);lot,state=lock_lot(s,p.lot_id);s.refresh(p);old=s.scalar(select(StockMovement).where(StockMovement.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'재고 정정 키 충돌')
            return inventory(s,lot.id)
        if p.version!=body.expected_version:raise HTTPException(409,'재고 개정본 충돌')
        from .ivd_dispositions import ensure_capacity
        ensure_capacity(s,p.id,body.quantity)
        from .ivd_partial_releases import position_guard
        position_guard(s,p.id,body.quantity)
        refs=proof(s,lot.product_id,body.evidence_ids);before=p.quantity;p.quantity=body.quantity;p.version+=1;s.add(StockMovement(id=ivd.uid(),position_id=p.id,kind='stock_adjustment',delta=p.quantity-before,request_key=idempotency_key,request_hash=digest,snapshot={**body.model_dump(),'before':before,'after':p.quantity,'version':p.version,'evidence':refs,'confirmed_at':ivd.now()},created_at=ivd.now()));s.commit();return inventory(s,lot.id)
class Count(Reason):
    physical_quantity:int=Field(ge=0)
    quarantine_quantity:int=Field(ge=0)
    previous_id:str|None=None
    confirmed_at:datetime
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    investigation_reason:str=Field(default='',max_length=3000)
    @field_validator('confirmed_at')
    @classmethod
    def aware(cls,v):
        if v.tzinfo is None or v.utcoffset() is None or v>datetime.now(timezone.utc):raise ValueError('현재 이전의 오프셋 포함 확인 일시 필요')
        return v
    @model_validator(mode='after')
    def quantities(self):
        if self.quarantine_quantity>self.physical_quantity:raise ValueError('격리량이 실물량 초과')
        return self
@router.post('/inventory/positions/{id}/quarantine-counts',status_code=201)
def count(id:str,body:Count):
    with Session() as s:
        p=ivd.get(s,StockPosition,id);lot,state=lock_lot(s,p.lot_id);s.refresh(p);prev=latest_count(s,p.id)
        if (prev.id if prev else None)!=body.previous_id:raise HTTPException(409,'최신 확인을 previous_id로 지정하세요')
        if p.quantity!=body.physical_quantity and not body.investigation_reason.strip():raise HTTPException(422,'장부·실물 차이 조사 사유 필요')
        from .ivd_dispositions import ensure_capacity
        ensure_capacity(s,p.id,min(body.physical_quantity,body.quarantine_quantity))
        from .ivd_partial_releases import position_guard
        position_guard(s,p.id,body.physical_quantity,body.quarantine_quantity)
        refs=proof(s,lot.product_id,body.evidence_ids);x=QuarantineCount(id=ivd.uid(),position_id=p.id,version=1 if not prev else prev.version+1,previous_id=body.previous_id,snapshot={**body.model_dump(mode='json'),'position_version':p.version,'book_quantity':p.quantity,'difference':body.physical_quantity-p.quantity,'evidence':refs},created_at=ivd.now());s.add(x);s.commit();return inventory(s,lot.id)
@router.post('/quality-holds/{id}/confirm-isolation')
def confirm_isolation(id:str,body:Reason):
    with Session() as s:
        h=ivd.get(s,QualityHold,id);lot,state=lock_lot(s,h.lot_id);s.refresh(h)
        if h.state not in ['applied','quarantined']:raise HTTPException(409,'보류 적용 후 격리를 확인하세요')
        pending=[x for x in blockers(s,h) if '회수' not in x['reason'] and '장부/실물 차이' not in x['reason']]
        if pending:raise HTTPException(409,{'message':'격리 확인 제한','blockers':pending})
        h.state='quarantined';event(s,h,'quarantine_confirmed',{'reviewer':body.reviewer,'reason':body.reason,'inventory_hash':inventory_hash(s,h)});s.commit();return hold_dict(s,h)
class ReleaseInput(Reason):
    investigation_result:str=Field(min_length=1,max_length=6000)
    difference_disposition:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
@router.post('/quality-holds/{id}/release-review')
def release_review(id:str,body:ReleaseInput):
    with Session() as s:
        h=ivd.get(s,QualityHold,id);lot,state=lock_lot(s,h.lot_id);s.refresh(h)
        if h.state not in ['quarantined','release_review']:raise HTTPException(409,'격리 확인 뒤 해제를 검토하세요')
        h.release_request={**body.model_dump(),'inventory_hash':inventory_hash(s,h),'evidence':proof(s,lot.product_id,body.evidence_ids),'requested_at':ivd.now()};h.state='release_review';event(s,h,'release_review_requested',h.release_request);s.commit();return hold_dict(s,h)
@router.post('/quality-holds/{id}/release')
def release(id:str,body:Reason):
    with Session() as s:
        h=ivd.get(s,QualityHold,id);lot,state=lock_lot(s,h.lot_id);s.refresh(h)
        if h.state=='released':return hold_dict(s,h)
        if h.state!='release_review' or not h.release_request:raise HTTPException(409,'해제 조사 결과와 증빙을 먼저 검토하세요')
        pending=blockers(s,h)
        if inventory_hash(s,h)!=h.release_request['inventory_hash']:pending.append({'id':h.id,'reason':'재고·격리 근거 변경: 새 해제 검토 필요'})
        if pending:raise HTTPException(409,{'message':'해제 승인 제한','blockers':pending})
        h.state='released';state.generation+=1;h.release_decision={**body.model_dump(),'decided_at':ivd.now(),'investigation':copy.deepcopy(h.release_request),'evidence':proof(s,lot.product_id,h.release_request['evidence_ids']),'inventory':inventory(s,lot.id)};event(s,h,'released',h.release_decision);s.commit();return hold_dict(s,h)
@router.post('/quality-holds/{id}/recall-review',status_code=201)
def recall_review(id:str,body:Reason):
    with Session() as s:
        h=ivd.get(s,QualityHold,id);lot,state=lock_lot(s,h.lot_id)
        if h.recall_id:return hold_dict(s,h)
        if not h.applied:raise HTTPException(409,'보류 적용 후 기출고를 연결하세요')
        complaint_id=h.source_id if h.source_kind=='complaint' else None;capa_id=h.source_id if h.source_kind=='capa' else None
        if h.source_kind=='signal':
            signal=ivd.get(s,QualitySignal,h.source_id);capa_id=(signal.review or {}).get('capa_id')
            complaint_id=next((c.id for c in s.scalars(select(Complaint).where(Complaint.id.in_(signal.snapshot['aggregation']['incident_ids']),Complaint.lot_id==lot.id))),None)
        if not complaint_id and not capa_id:raise HTTPException(422,'신호의 원본 불만·CAPA 연결 필요')
        rr=Recall(id=ivd.uid(),product_id=lot.product_id,complaint_id=complaint_id,capa_id=capa_id,lot_ids=[lot.id],reason=body.reason,contact='내부 검토 연락처 확인 필요',owner=body.reviewer,status='preparing',epoch=0,latest_version=0,created_at=ivd.now());s.add(rr);s.flush();h.recall_id=rr.id;recall.event(s,rr,body.reviewer,'quality_hold_linked',{'hold_id':h.id,'cutoff_shipped':h.applied['shipped']});event(s,h,'recall_linked',{'recall_id':rr.id,'reviewer':body.reviewer,'reason':body.reason});s.commit();return hold_dict(s,h)
@router.get('/quality-holds')
def list_holds(product_id:str|None=None,market:str|None=None):
    with Session() as s:
        q=select(QualityHold)
        if product_id:q=q.where(QualityHold.product_id==product_id)
        if market:q=q.where(QualityHold.market==market)
        return [hold_dict(s,h) for h in s.scalars(q.order_by(QualityHold.created_at.desc()))]
@router.get('/quality-holds/{id}')
def get_hold(id:str):
    with Session() as s:return hold_dict(s,ivd.get(s,QualityHold,id))
@router.get('/inventory/lots/{id}')
def get_inventory(id:str):
    with Session() as s:
        d=inventory(s,id);positions=[p['id'] for p in d['positions']];d['movements']=[{'id':x.id,'position_id':x.position_id,'kind':x.kind,'delta':x.delta,'snapshot':x.snapshot,'created_at':x.created_at} for x in s.scalars(select(StockMovement).where(StockMovement.position_id.in_(positions)).order_by(StockMovement.created_at))];return d
