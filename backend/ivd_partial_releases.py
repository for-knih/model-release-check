"""Identified physical stock scopes, QA partial releases and re-shipment evidence."""
import copy
from datetime import date
from types import SimpleNamespace
from fastapi import APIRouter,Header,Depends,HTTPException
from pydantic import Field
from sqlalchemy import select,func
from .db import Session
from . import ivd,ivd_holds as holds,ivd_dispositions as dispositions,ivd_distribution as distribution
from .ivd_models import Evidence
from .ivd_pms_models import Lot
from .ivd_hold_models import StockPosition,QuarantineCount,StockMovement,QualityHold
from .ivd_disposition_models import Disposition,DispositionExecution
from .ivd_partial_release_models import StorageUnit,UnitCorrection,PartialRelease,ReleasedShipment,UnitEvent
from .ivd_recall_models import Shipment
from .specs import fingerprint
router=APIRouter(prefix='/ivd',tags=['IVD 보관 단위·부분 격리 해제'])
LABELS={'pending':'QA 해제 승인 대기','approved':'부분 해제 승인','needs_review':'잔량 재검토 필요','rejected':'반려'}

def units(s,pos):return list(s.scalars(select(StorageUnit).where(StorageUnit.position_id==pos).order_by(StorageUnit.id)))
def latest_correction(s,id):return s.scalar(select(UnitCorrection).where(UnitCorrection.unit_id==id).order_by(UnitCorrection.version.desc()).limit(1))
def releases(s,unit):return list(s.scalars(select(PartialRelease).where(PartialRelease.unit_id==unit).order_by(PartialRelease.created_at)))
def used(s,id):return s.scalar(select(func.coalesce(func.sum(Shipment.quantity),0)).join(ReleasedShipment,ReleasedShipment.shipment_id==Shipment.id).where(ReleasedShipment.release_id==id))
def allocated(s,id):return sum(r.quantity for r in releases(s,id) if r.approval)
def event(s,u,kind,data,r=None):s.add(UnitEvent(id=ivd.uid(),unit_id=u.id,release_id=r.id if r else None,kind=kind,snapshot=copy.deepcopy(data),created_at=ivd.now()))
def current_refs(s,pid,ids):
    out=[]
    for e in holds.proof(s,pid,ids):
        row=ivd.get(s,Evidence,e['id']);head=s.scalar(select(Evidence).where(Evidence.product_id==pid,Evidence.evidence_key==row.evidence_key).order_by(Evidence.revision.desc()).limit(1));out.append({'record':e,'latest_revision_id':head.id,'latest_revision':head.revision})
    return out
def sync_count(s,p,reason,proof,physical_delta=0,quarantine_delta=0):
    c=holds.latest_count(s,p.id)
    if not c:raise HTTPException(409,'현재 실물·격리 확인 필요')
    was_current=c.snapshot['position_version']==p.version
    p.version+=1;s.flush();snap={**copy.deepcopy(c.snapshot),'position_version':p.version if was_current else c.snapshot['position_version'],'book_quantity':p.quantity,'physical_quantity':c.snapshot['physical_quantity']+physical_delta,'quarantine_quantity':c.snapshot['quarantine_quantity']+quarantine_delta,'reviewer':proof['reviewer'],'reason':reason,'confirmed_at':ivd.now(),'evidence_ids':proof['evidence_ids'],'evidence':proof['evidence'],'difference':c.snapshot['physical_quantity']+physical_delta-p.quantity}
    if snap['quarantine_quantity']<0 or snap['quarantine_quantity']>snap['physical_quantity']:raise HTTPException(409,'격리/실물 수량 정합성 충돌')
    s.add(QuarantineCount(id=ivd.uid(),position_id=p.id,version=c.version+1,previous_id=c.id,snapshot=snap,created_at=ivd.now()));s.flush()
def move(s,r,u,p,qty,actor,reason,kind):
    # qty > 0 means quarantine -> available; all quantities remain in the same physical unit.
    before={'quarantined':u.quarantined,'available':u.available}
    if qty>u.quarantined or -qty>u.available:raise HTTPException(409,'현재 보관 단위의 격리·가용 수량 초과')
    u.quarantined-=qty;u.available+=qty;refs=holds.proof(s,ivd.get(s,Lot,p.lot_id).product_id,r.spec['evidence_ids'])
    sync_count(s,p,reason,{'reviewer':actor,'evidence_ids':r.spec['evidence_ids'],'evidence':refs},quarantine_delta=-qty)
    m=StockMovement(id=ivd.uid(),position_id=p.id,kind=kind,delta=0,request_key='unit-move:'+ivd.uid(),request_hash=fingerprint([r.id,kind,qty,p.version]),snapshot={'unit_id':u.id,'release_id':r.id,'execution_id':ivd.get(s,UnitCorrection,r.correction_id).execution_id,'quantity':abs(qty),'before':before,'after':{'quarantined':u.quarantined,'available':u.available},'reviewer':actor,'reason':reason,'evidence':refs},created_at=ivd.now());s.add(m);event(s,u,kind,{**m.snapshot,'movement_id':m.id},r)
def unit_dict(s,u):
    p=ivd.get(s,StockPosition,u.position_id);l=ivd.get(s,Lot,p.lot_id);c=latest_correction(s,u.id)
    history_quantity=s.scalar(select(func.max(UnitCorrection.quantity)).where(UnitCorrection.unit_id==u.id)) or 0
    return {'id':u.id,'position_id':p.id,'warehouse':p.warehouse,'location':p.location,'product_id':l.product_id,'lot_id':l.id,'market':l.market,'code':u.code,'identified':u.identified,'identification_label':'구분 확인 완료' if u.identified else '재고 구분 확인 필요','quantity':u.quantity,'initial_quantity':u.initial_quantity,'quarantined':u.quarantined,'available':u.available,'confirmed_work_quantity':history_quantity,'latest_confirmed_quantity':c.quantity if c else 0,'latest_correction':correction_dict(c) if c else None,'approved_quantity':allocated(s,u.id),'shipped_quantity':sum(used(s,r.id) for r in releases(s,u.id)),'snapshot':u.snapshot,'created_at':u.created_at,'history':[{'id':e.id,'release_id':e.release_id,'kind':e.kind,'snapshot':e.snapshot,'created_at':e.created_at} for e in s.scalars(select(UnitEvent).where(UnitEvent.unit_id==u.id).order_by(UnitEvent.created_at))],'watermark':'가상 제품 · 검토용 예시'}
def correction_dict(c):return {'id':c.id,'unit_id':c.unit_id,'execution_id':c.execution_id,'version':c.version,'quantity':c.quantity,'previous_id':c.previous_id,'snapshot':c.snapshot,'created_at':c.created_at}
def release_dict(s,r):
    u=ivd.get(s,StorageUnit,r.unit_id);q=used(s,r.id);execution=ivd.get(s,DispositionExecution,ivd.get(s,UnitCorrection,r.correction_id).execution_id)
    return {'disposition_id':execution.disposition_id,'execution_id':execution.id,'id':r.id,'unit_id':r.unit_id,'correction_id':r.correction_id,'quantity':r.quantity,'state':r.state,'state_label':LABELS[r.state],'spec':r.spec,'approval':r.approval,'effective_shipped_quantity':q,'remaining_approval_quantity':r.quantity-q if r.approval else 0,'available_quantity':min(u.available,r.quantity-q) if r.state=='approved' else 0,'unit':unit_dict(s,u),'shipments':[{'id':x.shipment_id,'snapshot':x.snapshot,'effective_quantity':ivd.get(s,Shipment,x.shipment_id).quantity} for x in s.scalars(select(ReleasedShipment).where(ReleasedShipment.release_id==r.id))],'history':[{'id':e.id,'kind':e.kind,'snapshot':e.snapshot,'created_at':e.created_at} for e in s.scalars(select(UnitEvent).where(UnitEvent.release_id==r.id).order_by(UnitEvent.created_at))],'watermark':'가상 제품 · 검토용 예시'}
def locked_unit(s,id):
    u=ivd.get(s,StorageUnit,id);p=ivd.get(s,StockPosition,u.position_id);l,state=holds.lock_lot(s,p.lot_id);s.refresh(u);s.refresh(p);return u,p,l
def source(s,c):
    x=ivd.get(s,DispositionExecution,c.execution_id);d=ivd.get(s,Disposition,x.disposition_id)
    if d.kind!='document_rework' or x.id not in {a.id for a in dispositions.heads(s,d.id)}:raise HTTPException(409,'정정 실행이 유효한 최신 문서 정정 이력이 아닙니다')
    return x,d
def basis(s,u,c,day,extra_evidence_ids=None):
    from . import ivd_shipping as shipping
    p=ivd.get(s,StockPosition,u.position_id);l=ivd.get(s,Lot,p.lot_id);x,d=source(s,c)
    probe=SimpleNamespace(product_id=l.product_id,lot_id=l.id,market=l.market,version=1,spec={'scheduled_on':day,'quantity':1,'requester':'부분 해제 근거','reviewer':'system'})
    g=shipping.grounds(s,probe,basis_date=day,partial_check=False,covered_hold_ids=[d.hold_id])
    ids=sorted(set(u.snapshot['evidence_ids']+c.snapshot['evidence_ids']+x.snapshot['evidence_ids']+(extra_evidence_ids or [])))
    facts={'policy':g['policy'],'documents':g['documents'],'quality_generation':g.get('quality_generation',0),'scope_evidence':current_refs(s,l.product_id,ids)}
    blockers=copy.deepcopy(g['blockers'])
    try:dispositions.check_rework(s,d,c.snapshot['document_id'],c.snapshot['application_id'])
    except HTTPException as exc:blockers.append({'reason':'정정 범위 확인의 문서·적용 근거 재확인: '+str(exc.detail),'previous_application_id':c.snapshot['application_id'],'previous_document_id':c.snapshot['document_id'],'hold_id':None})
    for ref in facts['scope_evidence']:
        if ref['record']['id']!=ref['latest_revision_id']:blockers.append({'reason':'보관 단위 확인 증빙 개정: '+ref['record']['id'],'hold_id':None})
    if not u.identified:blockers.append({'reason':'재고 구분 확인 필요','hold_id':None})
    if latest_correction(s,u.id).id!=c.id:blockers.append({'reason':'보관 단위 정정 확인 개정본 변경','hold_id':None})
    return facts,blockers,d
def differences(before,after):
    out=[]
    for key in ['policy','quality_generation','scope_evidence']:
        if before.get(key)!=after.get(key):out.append({'kind':key,'before':before.get(key),'after':after.get(key)})
    old={x['document_type']:x for x in before.get('documents',[])};new={x['document_type']:x for x in after.get('documents',[])}
    for kind in sorted(old.keys()|new.keys()):
        if old.get(kind)!=new.get(kind):out.append({'kind':kind,'before':old.get(kind),'after':new.get(kind)})
    return out
def mark_review(s,r,reason,changes=None):
    if r.state!='approved':return
    u,p,l=locked_unit(s,r.unit_id);s.refresh(r);remaining=r.quantity-used(s,r.id)
    if r.state!='approved':return
    if remaining>u.available:raise HTTPException(409,'부분 해제 가용 재고 대사 불일치')
    if remaining:move(s,r,u,p,-remaining,'system',reason,'partial_release_requarantined')
    r.state='needs_review';event(s,u,'release_review_required',{'reason':reason,'changes':changes or [],'remaining_quantity':remaining,'occurred_at':ivd.now()},r);s.flush()
def on_hold_applied(s,h):
    for u in s.scalars(select(StorageUnit).join(StockPosition,StockPosition.id==StorageUnit.position_id).where(StockPosition.lot_id==h.lot_id)):
        for r in releases(s,u.id):
            if r.approval and h.id not in r.approval['covered_hold_ids']:mark_review(s,r,'신규 활성 보류 '+h.id,[{'kind':'quality_hold','hold_id':h.id,'reason':h.reason}])
def covered(s,release_id):
    r=s.get(PartialRelease,release_id) if release_id else None
    return (r.approval or {}).get('covered_hold_ids',[]) if r else []
def shipping_context(s,r,day,persist=False):
    id=r.spec.get('release_approval_id')
    if not id:return None
    rel=ivd.get(s,PartialRelease,id);u=ivd.get(s,StorageUnit,rel.unit_id);p=ivd.get(s,StockPosition,u.position_id);l=ivd.get(s,Lot,p.lot_id)
    if (l.product_id,l.id,l.market)!=(r.product_id,r.lot_id,r.market):raise HTTPException(422,'출고 요청과 다른 부분 해제 승인 범위')
    blockers=[];changes=[];facts={}
    try:
        c=ivd.get(s,UnitCorrection,rel.correction_id);facts,blockers,d=basis(s,u,c,day,rel.spec['evidence_ids'])
        if rel.approval:changes=differences(rel.approval['basis'],facts)
    except HTTPException as exc:blockers=[{'reason':str(exc.detail),'hold_id':None}];changes=[{'kind':'correction_execution','reason':str(exc.detail)}]
    if rel.state!='approved':blockers.append({'reason':'부분 해제 승인 또는 잔량 QA 재검토 필요','hold_id':None})
    count=holds.latest_count(s,p.id)
    if not count or count.snapshot['position_version']!=p.version or count.snapshot['physical_quantity']!=p.quantity:blockers.append({'reason':'현재 장부·실물 개정본 확인 필요','hold_id':None})
    if changes:blockers.append({'reason':'해제 당시 문서·증빙·보류 근거 개정본 변경: 잔량 재검토 필요','hold_id':None})
    if persist and rel.state=='approved' and (changes or blockers):mark_review(s,rel,'출고 전 부분 해제 근거 재검토',changes or blockers)
    return {'release_approval_id':rel.id,'unit_id':u.id,'position_id':p.id,'approved_quantity':rel.quantity,'approval':copy.deepcopy(rel.approval),'state':rel.state,'changes':changes,'blockers':blockers}
def debit(s,r,quantity,position_id,ship_id,actor):
    id=r.spec.get('release_approval_id')
    if not id:return None
    rel=ivd.get(s,PartialRelease,id);u,p,l=locked_unit(s,rel.unit_id);s.refresh(rel)
    if position_id and position_id!=p.id:raise HTTPException(422,'부분 해제 승인과 다른 창고 위치')
    ctx=shipping_context(s,r,r.spec['scheduled_on'])
    if ctx['blockers']:raise HTTPException(409,{'message':'부분 해제 근거 재검토 필요','partial_release':ctx})
    if quantity>min(u.available,rel.quantity-used(s,rel.id)) or quantity>p.quantity:raise HTTPException(409,{'message':'부분 해제 승인분의 실제 가용 잔량 초과','release_id':rel.id,'remaining':min(u.available,rel.quantity-used(s,rel.id))})
    if ship_id:
        before={'unit_quantity':u.quantity,'available':u.available,'book_quantity':p.quantity};u.quantity-=quantity;u.available-=quantity;p.quantity-=quantity
        sync_count(s,p,'부분 해제 승인분 실제 출고',{'reviewer':actor,'evidence_ids':rel.spec['evidence_ids'],'evidence':holds.proof(s,l.product_id,rel.spec['evidence_ids'])},physical_delta=-quantity)
        snapshot={'release_approval_id':rel.id,'unit_id':u.id,'correction_id':rel.correction_id,'execution_id':ivd.get(s,UnitCorrection,rel.correction_id).execution_id,'quantity':quantity,'approval':copy.deepcopy(rel.approval),'verification_context':ctx,'before':before,'after':{'unit_quantity':u.quantity,'available':u.available,'book_quantity':p.quantity},'reviewer':actor,'evidence_ids':rel.spec['evidence_ids']}
        s.add(ReleasedShipment(id=ivd.uid(),shipment_id=ship_id,release_id=rel.id,unit_id=u.id,snapshot=snapshot,created_at=ivd.now()));s.add(StockMovement(id=ivd.uid(),position_id=p.id,shipment_id=ship_id,kind='released_unit_shipment',delta=-quantity,request_key='released-shipment:'+ship_id,request_hash=fingerprint([ship_id,quantity]),snapshot=snapshot,created_at=ivd.now()));event(s,u,'released_stock_shipped',{'shipment_id':ship_id,**snapshot},rel);s.flush()
    return p.id
def lot_summary(s,lot_id):
    positions=list(s.scalars(select(StockPosition).where(StockPosition.lot_id==lot_id)));rows=[unit_dict(s,u) for p in positions for u in units(s,p.id)];counts=[holds.latest_count(s,p.id) for p in positions]
    return {'lot_id':lot_id,'book_quantity':sum(p.quantity for p in positions) if positions else None,'available_quantity':sum(u['available'] for u in rows),'quarantined_quantity':sum(c.snapshot['quarantine_quantity'] for c in counts if c),'confirmed_work_quantity':sum(u['confirmed_work_quantity'] for u in rows),'approved_release_quantity':sum(u['approved_quantity'] for u in rows),'released_shipped_quantity':sum(u['shipped_quantity'] for u in rows),'unallocated_quantity':sum(p.quantity for p in positions)-sum(u['quantity'] for u in rows),'units':rows,'releases':[release_dict(s,r) for p in positions for u in units(s,p.id) for r in releases(s,u.id)],'note':'정정 확인·해제 승인 수량은 이력 합계입니다. 격리·가용 수량은 현재 재고이며 출고 후 줄어듭니다. 미할당·혼재 재고는 자동 해제하지 않습니다.','watermark':'가상 제품 · 검토용 예시'}

def released_for_execution(s,execution_id):
    credited={}
    for e in s.scalars(select(UnitEvent).where(UnitEvent.kind.in_(['partial_release_approved','partial_release_reapproved']))):
        r=ivd.get(s,PartialRelease,e.release_id);source_id=e.snapshot.get('execution_id',r.spec['execution_id'])
        if source_id==execution_id:credited[r.id]=max(credited.get(r.id,0),e.snapshot['quantity'])
    return sum(credited.values())
def position_guard(s,position_id,quantity,quarantine=None):
    us=units(s,position_id)
    if quantity<sum(u.quantity for u in us) or (quarantine is not None and quarantine<sum(u.quarantined for u in us)):raise HTTPException(409,'보관 단위 재고보다 적게 정정할 수 없습니다. 단위별 재고 대사 필요')
def execution_guard(s,previous,new_quantity):
    assigned=sum(q for q, in s.execute(select(func.max(UnitCorrection.quantity)).where(UnitCorrection.execution_id==previous.id).group_by(UnitCorrection.unit_id)))
    if new_quantity<assigned:raise HTTPException(409,'이미 보관 단위에 확인·해제된 정정 수량보다 작게 원본 실행을 정정할 수 없습니다')
def adjust_slip(s,ship,delta,actor,reason):
    link=s.scalar(select(ReleasedShipment).where(ReleasedShipment.shipment_id==ship.id))
    if not link:return False
    r=ivd.get(s,PartialRelease,link.release_id);u,p,l=locked_unit(s,link.unit_id)
    if delta>0:
        probe=SimpleNamespace(product_id=l.product_id,lot_id=l.id,market=l.market,spec={'release_approval_id':r.id,'scheduled_on':ship.shipped_on})
        ctx=shipping_context(s,probe,ship.shipped_on)
        if ctx['blockers'] or delta>min(u.available,r.quantity-used(s,r.id)):raise HTTPException(409,'정정 후 해제 승인·현재 가용 재고 초과 또는 근거 재검토 필요')
    before={'quantity':u.quantity,'available':u.available,'quarantined':u.quarantined,'book':p.quantity};p.quantity-=delta;u.quantity-=delta
    if delta<0 and r.state!='approved':u.quarantined-=delta;qd=-delta
    else:u.available-=delta;qd=0
    proof={'reviewer':actor,'evidence_ids':r.spec['evidence_ids'],'evidence':holds.proof(s,l.product_id,r.spec['evidence_ids'])};sync_count(s,p,reason,proof,physical_delta=-delta,quarantine_delta=qd)
    data={'shipment_id':ship.id,'release_id':r.id,'unit_id':u.id,'before':before,'after':{'quantity':u.quantity,'available':u.available,'quarantined':u.quarantined,'book':p.quantity},'delta':delta,'reviewer':actor,'reason':reason}
    s.add(StockMovement(id=ivd.uid(),position_id=p.id,shipment_id=ship.id,kind='released_shipment_correction',delta=-delta,request_key='released-correction:'+ship.id+':'+str(ship.revision+1),request_hash=fingerprint(data),snapshot=data,created_at=ivd.now()));event(s,u,'released_shipment_corrected',data,r);return True

class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
class EvidenceReason(Reason):evidence_ids:list[str]=Field(min_length=1,max_length=30)
class UnitInput(EvidenceReason):
    position_id:str
    code:str=Field(min_length=1,max_length=120)
    quantity:int=Field(gt=0,le=1000000000)
    identified:bool=False
@router.post('/storage-units',status_code=201)
def register_unit(body:UnitInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump())
    with Session() as s:
        p=ivd.get(s,StockPosition,body.position_id);l,state=holds.lock_lot(s,p.lot_id);s.refresh(p);old=s.scalar(select(StorageUnit).where(StorageUnit.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'보관 단위 요청 키 충돌')
            return unit_dict(s,old)
        count=holds.latest_count(s,p.id)
        if not count or count.snapshot['position_version']!=p.version or count.snapshot['physical_quantity']!=p.quantity:raise HTTPException(409,'현재 장부·실물 격리 확인 필요')
        if s.scalar(select(StorageUnit.id).where(StorageUnit.position_id==p.id,StorageUnit.code==body.code)):raise HTTPException(409,'같은 위치 보관 단위 코드 중복')
        available=count.snapshot['quarantine_quantity']-sum(u.quarantined for u in units(s,p.id))
        if body.quantity>available or body.quantity>p.quantity-sum(u.quantity for u in units(s,p.id)):raise HTTPException(409,'미할당 격리 재고 초과')
        refs=holds.proof(s,l.product_id,body.evidence_ids);u=StorageUnit(id=ivd.uid(),position_id=p.id,code=body.code,initial_quantity=body.quantity,quantity=body.quantity,quarantined=body.quantity,available=0,identified=body.identified,snapshot={**body.model_dump(),'evidence':refs,'product_id':l.product_id,'lot_id':l.id,'market':l.market},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(u);s.flush();event(s,u,'unit_identified' if u.identified else 'mixed_unit_registered',u.snapshot);s.commit();return unit_dict(s,u)
@router.post('/storage-units/{id}/identify')
def identify(id:str,body:EvidenceReason,actor:str=Depends(dispositions.qa)):
    with Session() as s:
        u,p,l=locked_unit(s,id);before=copy.deepcopy(u.snapshot);u.identified=True;u.snapshot={**u.snapshot,'evidence_ids':body.evidence_ids,'evidence':holds.proof(s,l.product_id,body.evidence_ids),'identified_by':actor,'reason':body.reason};event(s,u,'identity_reconfirmed',{'before':before,'after':u.snapshot,'reviewer':actor});s.commit();return unit_dict(s,u)
class CorrectionInput(EvidenceReason):
    execution_id:str
    quantity:int=Field(gt=0)
    document_id:str
    application_id:str
    previous_id:str|None=None
@router.post('/storage-units/{id}/corrections',status_code=201)
def confirm_correction(id:str,body:CorrectionInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint({'unit_id':id,**body.model_dump()})
    with Session() as s:
        u,p,l=locked_unit(s,id);old=s.scalar(select(UnitCorrection).where(UnitCorrection.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'정정 범위 확인 요청 키 충돌')
            return correction_dict(old)
        prev=latest_correction(s,u.id)
        if (prev.id if prev else None)!=body.previous_id:raise HTTPException(409,'최신 정정 범위 확인 개정본 필요')
        x=ivd.get(s,DispositionExecution,body.execution_id);d=ivd.get(s,Disposition,x.disposition_id)
        if d.position_id!=p.id or d.kind!='document_rework' or x.id not in {a.id for a in dispositions.heads(s,d.id)}:raise HTTPException(422,'현재 보관 위치의 유효 문서 정정 실행 필요')
        assigned=sum(q for q, in s.execute(select(func.max(UnitCorrection.quantity)).where(UnitCorrection.execution_id==x.id,UnitCorrection.unit_id!=u.id).group_by(UnitCorrection.unit_id)))
        previous_scope=s.scalar(select(func.max(UnitCorrection.quantity)).where(UnitCorrection.execution_id==x.id,UnitCorrection.unit_id==u.id)) or 0
        remaining_approved=sum(r.quantity-used(s,r.id) for r in releases(s,u.id) if r.approval)
        if body.quantity>u.quantity or max(body.quantity,previous_scope)+assigned>x.quantity or body.quantity<remaining_approved:raise HTTPException(409,'정정 확인 범위 초과 또는 현재 승인 미출고 범위 축소')
        document=dispositions.check_rework(s,d,body.document_id,body.application_id);refs=holds.proof(s,l.product_id,body.evidence_ids)
        c=UnitCorrection(id=ivd.uid(),unit_id=u.id,execution_id=x.id,version=1 if not prev else prev.version+1,previous_id=body.previous_id,quantity=body.quantity,snapshot={**body.model_dump(),'evidence':refs,'document_rework':document,'confirmed_at':ivd.now()},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(c);s.flush()
        for r in releases(s,u.id):mark_review(s,r,'보관 단위 정정 확인 개정본 변경',[{'before_id':r.correction_id,'after_id':c.id}])
        event(s,u,'correction_scope_confirmed',correction_dict(c));s.commit();return correction_dict(c)
class ReleaseInput(EvidenceReason):
    unit_id:str
    correction_id:str
    quantity:int=Field(gt=0)
    requester:str=Field(min_length=1,max_length=120)
    basis_date:date
@router.post('/partial-releases',status_code=201)
def request_release(body:ReleaseInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump(mode='json'))
    with Session() as s:
        u,p,l=locked_unit(s,body.unit_id);old=s.scalar(select(PartialRelease).where(PartialRelease.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'부분 해제 요청 키 충돌')
            return release_dict(s,old)
        c=ivd.get(s,UnitCorrection,body.correction_id)
        if c.unit_id!=u.id:raise HTTPException(422,'다른 보관 단위 정정 확인')
        source(s,c);refs=holds.proof(s,l.product_id,body.evidence_ids)
        spec={**body.model_dump(mode='json'),'product_id':l.product_id,'lot_id':l.id,'market':l.market,'position_id':p.id,'execution_id':c.execution_id,'document':c.snapshot['document_rework']['document'],'confirmation_evidence':c.snapshot['evidence'],'evidence':refs}
        r=PartialRelease(id=ivd.uid(),unit_id=u.id,correction_id=c.id,quantity=body.quantity,state='pending',spec=spec,approval=None,request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(r);s.flush();event(s,u,'partial_release_requested',spec,r);s.commit();return release_dict(s,r)
def validate_release(s,r,u,p,c,day,reauthorize=False):
    facts,blocked,d=basis(s,u,c,day,r.spec['evidence_ids']);count=holds.latest_count(s,p.id)
    if not count or count.snapshot['position_version']!=p.version or count.snapshot['physical_quantity']!=p.quantity:blocked.append({'reason':'현재 재고 개정본의 장부·실물 확인 필요'})
    qty=r.quantity-used(s,r.id) if reauthorize else r.quantity
    if (reauthorize and qty>c.quantity) or (not reauthorize and r.quantity>c.quantity-allocated(s,u.id)):blocked.append({'reason':'정정 확인 후 아직 해제되지 않은 수량 초과'})
    if qty>u.quarantined:blocked.append({'reason':'현재 보관 단위 격리 잔량 초과'})
    for ref in current_refs(s,r.spec['product_id'],r.spec['evidence_ids']):
        if ref['record']['id']!=ref['latest_revision_id']:blocked.append({'reason':'해제 요청 확인 증빙 새 개정본 존재'})
    if blocked:raise HTTPException(409,{'message':'부분 격리 해제 제한','release_id':r.id,'blockers':blocked})
    return facts,d,qty
@router.post('/partial-releases/{id}/approve')
def approve(id:str,body:Reason,actor:str=Depends(dispositions.qa)):
    with Session() as s:
        r=ivd.get(s,PartialRelease,id);u,p,l=locked_unit(s,r.unit_id);s.refresh(r)
        if r.state=='approved':return release_dict(s,r)
        if r.state!='pending':raise HTTPException(409,'QA 승인 대기 요청만 승인할 수 있습니다')
        c=ivd.get(s,UnitCorrection,r.correction_id);facts,d,qty=validate_release(s,r,u,p,c,r.spec['basis_date']);r.approval={'reviewer':actor,'reason':body.reason,'approved_at':ivd.now(),'basis':facts,'covered_hold_ids':[d.hold_id],'correction':correction_dict(c),'evidence':holds.proof(s,l.product_id,r.spec['evidence_ids'])};r.state='approved';move(s,r,u,p,qty,actor,body.reason,'partial_release_approved');event(s,u,'qa_partial_release_approved',r.approval,r);s.commit();return release_dict(s,r)
class Revalidation(EvidenceReason):
    correction_id:str
    basis_date:date
@router.post('/partial-releases/{id}/revalidate')
def revalidate(id:str,body:Revalidation,actor:str=Depends(dispositions.qa)):
    with Session() as s:
        r=ivd.get(s,PartialRelease,id);u,p,l=locked_unit(s,r.unit_id);s.refresh(r)
        if r.state!='needs_review':raise HTTPException(409,'잔량 재검토 상태에서만 재승인합니다')
        c=ivd.get(s,UnitCorrection,body.correction_id)
        if c.unit_id!=u.id:raise HTTPException(422,'다른 보관 단위의 정정 근거')
        r.spec={**r.spec,'basis_date':body.basis_date.isoformat(),'evidence_ids':body.evidence_ids};facts,d,qty=validate_release(s,r,u,p,c,body.basis_date.isoformat(),True);before=copy.deepcopy(r.approval);r.correction_id=c.id;r.approval={'reviewer':actor,'reason':body.reason,'approved_at':ivd.now(),'basis':facts,'covered_hold_ids':[d.hold_id],'correction':correction_dict(c),'evidence':holds.proof(s,l.product_id,body.evidence_ids)};r.state='approved';move(s,r,u,p,qty,actor,body.reason,'partial_release_reapproved');event(s,u,'qa_remaining_reapproved',{'before':before,'after':r.approval},r);s.commit();return release_dict(s,r)
@router.get('/partial-releases/{id}')
def get_release(id:str):
    with Session() as s:return release_dict(s,ivd.get(s,PartialRelease,id))
@router.get('/storage-units/{id}')
def get_unit(id:str):
    with Session() as s:return unit_dict(s,ivd.get(s,StorageUnit,id))
@router.get('/lots/{id}/partial-release-summary')
def summary(id:str):
    with Session() as s:
        ivd.get(s,Lot,id);return lot_summary(s,id)
