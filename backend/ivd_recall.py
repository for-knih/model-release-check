"""Local recall ledger. Notifications are downloads/manual history, never messages."""
import csv,io,json,copy,html
from datetime import date
from typing import Literal
from fastapi import APIRouter,HTTPException,UploadFile,File,Form,Header
from fastapi.responses import Response
from pydantic import Field,model_validator
from sqlalchemy import select,update
from sqlalchemy.exc import IntegrityError
from .db import Session
from . import ivd,ivd_pms as pms
from .specs import fingerprint
from .ivd_models import Product
from .ivd_pms_models import Lot,Complaint,Capa,ComplaintCapa
from .ivd_recall_models import Shipment,ShipmentRevision,Recall,RecallRevision,RecallAccount,RecallPartner,RecallReceipt,RecallException,RecallEvent,RecallExport

router=APIRouter(prefix='/ivd',tags=['IVD 출고·회수 대사'])
STATES={'preparing':'준비 중','confirmed':'대상 확정','in_progress':'회수 진행','closure_review':'종결 검토','closed':'내부 종결'}
HEADERS=['product_id','lot_number','customer','market','shipped_on','quantity','slip_no','line_no']

def event(s,r,actor,action,payload):s.add(RecallEvent(recall_id=r.id,actor=actor,action=action,payload=payload,created_at=ivd.now()))
def lock(s,id,closed=False):
    # First write serializes all account mutations in PostgreSQL and SQLite.
    if not s.execute(update(Recall).where(Recall.id==id).values(epoch=Recall.epoch+1)).rowcount:raise HTTPException(404,'회수 건 없음')
    r=s.get(Recall,id,populate_existing=True)
    if r.status=='closed' and not closed:raise HTTPException(409,'내부 종결된 회수 건은 변경할 수 없습니다')
    return r
def latest(s,r):return s.scalar(select(RecallRevision).where(RecallRevision.recall_id==r.id,RecallRevision.version==r.latest_version))
def accounts(s,rev):return [] if not rev else s.scalars(select(RecallAccount).where(RecallAccount.revision_id==rev.id).order_by(RecallAccount.scope_key)).all()
def partners(s,r):return s.scalars(select(RecallPartner).where(RecallPartner.recall_id==r.id).order_by(RecallPartner.partner_key)).all()
def current_account(s,r,id):
    a=ivd.get(s,RecallAccount,id);rev=latest(s,r)
    if not rev or a.revision_id!=rev.id:raise HTTPException(409,'현재 대상 개정본의 거래처·로트 계정을 사용하세요')
    return a
def partner_key(market,customer):return fingerprint([market,customer])
def shipment_dict(s,row):
    lot=ivd.get(s,Lot,row.lot_id)
    from .ivd_shipping_models import ShipmentAuthorization
    authorization=s.scalar(select(ShipmentAuthorization).where(ShipmentAuthorization.shipment_id==row.id))
    status={'shipping_request_id':authorization.request_id if authorization else None,'approval_id':authorization.approval_id if authorization else None,'approval_label':'내부 승인 연결 출고 기록' if authorization else '과거 출고 기록 · 승인 이력 없음'}
    return {**status,'id':row.id,'product_id':row.product_id,'lot_id':row.lot_id,'lot_number':lot.number,'market':row.market,'customer':row.customer,'shipped_on':row.shipped_on,'quantity':row.quantity,'slip_no':row.slip_no,'line_no':row.line_no,'revision':row.revision}

def parse_shipments(s,content):
    errors=[];warnings=[];rows=[];seen={}
    try:
        reader=csv.DictReader(io.StringIO(content.decode('utf-8-sig')),strict=True)
        if reader.fieldnames!=HEADERS:raise ValueError('CSV 헤더 순서: '+','.join(HEADERS))
        for index,row in enumerate(reader,2):
            reasons=[];row={k:(v.strip() if isinstance(v,str) else v) for k,v in row.items()}
            if set(row)!=set(HEADERS) or any(not row.get(k) for k in HEADERS):reasons.append('필수 값 누락 또는 열 수 불일치')
            try:
                qty=int(row.get('quantity',''));assert qty>0
            except (ValueError,TypeError,AssertionError):reasons.append('출고 수량은 양의 정수');qty=0
            try:
                day=date.fromisoformat(row.get('shipped_on',''));assert day<=pms.today()
            except (ValueError,TypeError,AssertionError):reasons.append('출고일은 오늘까지의 ISO 날짜')
            lot=s.scalar(select(Lot).where(Lot.product_id==row.get('product_id'),Lot.market==row.get('market'),Lot.number==row.get('lot_number')))
            if not lot:reasons.append('등록된 제품·시장·로트 조합 없음')
            key=(row.get('slip_no'),row.get('line_no'));normal={k:row.get(k) for k in HEADERS};normal['quantity']=qty
            if key in seen:
                reasons.append(f'파일 내 중복 전표·행 (최초 {seen[key]}행)')
            else:seen[key]=index
            existing=s.scalar(select(Shipment).where(Shipment.slip_no==key[0],Shipment.line_no==key[1]))
            duplicate=False
            if existing:
                first=s.scalar(select(ShipmentRevision).where(ShipmentRevision.shipment_id==existing.id,ShipmentRevision.version==1))
                original={k:first.snapshot.get(k) for k in HEADERS}
                if original==normal:duplicate=True;warnings.append({'row':index,'reason':'이미 등록된 원본 전표·행: 재집계하지 않음','shipment_id':existing.id})
                else:reasons.append('기존 전표·행과 내용 충돌: 출고 정정 API 사용')
            if lot and not duplicate:
                from .ivd_holds import active
                from .ivd_hold_models import LotSafety
                safety=s.get(LotSafety,lot.id);held=active(s,lot.id)
                if held:reasons.append('활성 품질 보류: '+','.join(h.id for h in held))
                elif safety and safety.tracking:reasons.append('재고 추적 로트는 승인 출고 요청 경로를 사용하세요')
            if reasons:errors.append({'row':index,'reasons':reasons})
            else:rows.append({'row':index,'data':normal,'lot_id':lot.id,'duplicate':duplicate})
    except (UnicodeError,csv.Error,ValueError) as e:errors.append({'row':1,'reasons':[str(e)]})
    if not errors and not rows:errors.append({'row':2,'reasons':['등록할 출고 행이 없습니다']})
    return {'file_hash':fingerprint(content.hex()),'errors':errors,'duplicates':warnings,'new_count':sum(not r['duplicate'] for r in rows),'rows':rows,'can_import':not errors}

@router.post('/shipments/preview')
async def preview_shipments(file:UploadFile=File(...)):
    with Session() as s:return parse_shipments(s,await file.read())
@router.post('/shipments/import',status_code=201)
async def import_shipments(file:UploadFile=File(...),expected_hash:str=Form(...),reviewer:str=Form(min_length=1)):
    content=await file.read()
    with Session() as s:
        d=parse_shipments(s,content)
        if d['file_hash']!=expected_hash:raise HTTPException(409,'미리보기 파일과 업로드 파일이 다릅니다')
        if d['errors']:raise HTTPException(422,d)
        product_ids={row['data']['product_id'] for row in d['rows']}
        from .ivd_distribution import product_lock
        for pid in sorted(product_ids):product_lock(s,pid)
        from . import ivd_holds as holds
        for row in d['rows']:
            if row['duplicate']:continue
            lot,safety=holds.lock_lot(s,row['lot_id']);held=holds.active(s,lot.id)
            if held or safety.tracking:raise HTTPException(409,{'message':'보류·재고 추적 로트의 CSV 우회 등록 제한','hold_ids':[h.id for h in held]})
        for id in s.scalars(select(Recall.id).where(Recall.product_id.in_(product_ids)).order_by(Recall.id)):lock(s,id,closed=True)
        ids=[]
        for row in d['rows']:
            if row['duplicate']:continue
            v=row['data'];ship=Shipment(id=ivd.uid(),product_id=v['product_id'],lot_id=row['lot_id'],market=v['market'],customer=v['customer'],shipped_on=v['shipped_on'],slip_no=v['slip_no'],line_no=v['line_no'],quantity=v['quantity'],revision=1)
            s.add(ship)
            try:s.flush()
            except IntegrityError:raise HTTPException(409,'동시 출고 등록 충돌. 같은 파일을 미리보기 후 재요청하세요')
            s.add(ShipmentRevision(id=ivd.uid(),shipment_id=ship.id,version=1,snapshot={**v,'lot_id':ship.lot_id,'reviewer':reviewer,'reason':'CSV 최초 등록','created_at':ivd.now()}));ids.append(ship.id)
        try:s.commit()
        except IntegrityError:raise HTTPException(409,'동시 출고 등록이 먼저 완료됐습니다. 같은 파일을 미리보기 후 재요청하세요')
        return {'created_count':len(ids),'skipped_count':len(d['duplicates']),'shipment_ids':ids,'file_hash':d['file_hash']}
@router.get('/shipments')
def list_shipments(product_id:str|None=None,lot_id:str|None=None):
    with Session() as s:
        q=select(Shipment)
        if product_id:q=q.where(Shipment.product_id==product_id)
        if lot_id:q=q.where(Shipment.lot_id==lot_id)
        return [{**shipment_dict(s,x),'history':[r.snapshot for r in s.scalars(select(ShipmentRevision).where(ShipmentRevision.shipment_id==x.id).order_by(ShipmentRevision.version))]} for x in s.scalars(q.order_by(Shipment.id))]

class ShipmentCorrection(ivd.Actor):
    expected_version:int=Field(ge=1)
    quantity:int=Field(ge=0)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/shipments/{shipment_id}/corrections')
def correct_shipment(shipment_id:str,body:ShipmentCorrection):
    with Session() as s:
        row=ivd.get(s,Shipment,shipment_id)
        from .ivd_distribution import product_lock
        product_lock(s,row.product_id);s.refresh(row)
        from .ivd_shipping_models import ShipmentAuthorization
        if s.scalar(select(ShipmentAuthorization.id).where(ShipmentAuthorization.shipment_id==row.id)):raise HTTPException(409,'승인 연결 출고는 과거 이력 정정 API로 변경할 수 없습니다')
        from . import ivd_holds as holds
        holds.adjust_stock_for_slip(s,row,body.quantity-row.quantity,body.reviewer,body.reason)
        # Share recall locks with target confirmation/closure, including closed reviews.
        for id in s.scalars(select(Recall.id).where(Recall.product_id==row.product_id).order_by(Recall.id)):
            lock(s,id,closed=True)
        if not s.execute(update(Shipment).where(Shipment.id==row.id,Shipment.revision==body.expected_version).values(quantity=body.quantity,revision=Shipment.revision+1)).rowcount:raise HTTPException(409,'출고 개정본 충돌: 최신 기록을 확인하세요')
        s.refresh(row);snap={**shipment_dict(s,row),**body.model_dump(),'created_at':ivd.now()};s.add(ShipmentRevision(id=ivd.uid(),shipment_id=row.id,version=row.revision,snapshot=snap));s.commit();return snap

class RecallInput(ivd.Actor):
    product_id:str
    complaint_id:str|None=None
    capa_id:str|None=None
    lot_ids:list[str]=Field(min_length=1,max_length=100)
    markets:list[Literal['KR','EU']]=Field(default_factory=list,max_length=2)
    reason:str=Field(min_length=1,max_length=4000)
    contact:str=Field(min_length=1,max_length=500)
    owner:str=Field(min_length=1,max_length=100)
    @model_validator(mode='after')
    def source(self):
        if not self.complaint_id and not self.capa_id:raise ValueError('불만 또는 CAPA 출처가 필요합니다')
        return self
@router.post('/recalls',status_code=201)
def create_recall(body:RecallInput):
    with Session() as s:
        ivd.get(s,Product,body.product_id)
        for cls,id in [(Complaint,body.complaint_id),(Capa,body.capa_id)]:
            if id and ivd.get(s,cls,id).product_id!=body.product_id:raise HTTPException(422,'다른 제품의 불만·CAPA 연결 거부')
        if body.complaint_id and body.capa_id and not s.get(ComplaintCapa,(body.complaint_id,body.capa_id)):raise HTTPException(422,'해당 불만에 연결된 CAPA를 사용하세요')
        selected_markets=set()
        for id in set(body.lot_ids):
            lot=ivd.get(s,Lot,id)
            if lot.product_id!=body.product_id:raise HTTPException(422,'다른 제품의 대상 로트 연결 거부')
            selected_markets.add(lot.market)
        if body.markets and set(body.markets)!=selected_markets:raise HTTPException(422,'선택한 시장과 대상 로트의 시장이 일치하지 않습니다')
        r=Recall(id=ivd.uid(),product_id=body.product_id,complaint_id=body.complaint_id,capa_id=body.capa_id,lot_ids=sorted(set(body.lot_ids)),reason=body.reason,contact=body.contact,owner=body.owner,status='preparing',created_at=ivd.now());s.add(r);s.flush();event(s,r,body.reviewer,'created',{**body.model_dump(),'markets':sorted(selected_markets)});s.commit();return detail(s,r)

def target_snapshot(s,r):
    shipments=[];targets={}
    for row in s.scalars(select(Shipment).where(Shipment.product_id==r.product_id,Shipment.lot_id.in_(r.lot_ids)).order_by(Shipment.id)):
        snap=shipment_dict(s,row);rev=s.scalar(select(ShipmentRevision).where(ShipmentRevision.shipment_id==row.id,ShipmentRevision.version==row.revision));snap['shipment_revision_id']=rev.id;shipments.append(snap)
        key=fingerprint([row.market,row.lot_id,row.customer]);lot=ivd.get(s,Lot,row.lot_id)
        if key not in targets:targets[key]={'scope_key':key,'market':row.market,'lot_id':row.lot_id,'lot_number':lot.number,'customer':row.customer,'product_name':lot.snapshot['product']['name'],'product_revision_id':lot.product_revision_id,'package_id':lot.package_id,'target':0}
        targets[key]['target']+=row.quantity
    return {'shipments':shipments,'targets':list(targets.values()),'lots':[pms.lot_dict(ivd.get(s,Lot,id)) for id in r.lot_ids]}
def differences(previous,current):
    old={x['scope_key']:x for x in (previous or {}).get('targets',[])};new={x['scope_key']:x for x in current['targets']}
    return [{'scope_key':k,'market':(new.get(k) or old[k])['market'],'customer':(new.get(k) or old[k])['customer'],'before':old.get(k,{}).get('target',0),'after':new.get(k,{}).get('target',0),'delta':new.get(k,{}).get('target',0)-old.get(k,{}).get('target',0)} for k in sorted(set(old)|set(new)) if old.get(k,{}).get('target',0)!=new.get(k,{}).get('target',0)]
@router.get('/recalls/{recall_id}/target-preview')
def target_preview(recall_id:str):
    with Session() as s:
        r=ivd.get(s,Recall,recall_id);snap=target_snapshot(s,r);rev=latest(s,r)
        return {'snapshot':snap,'fingerprint':fingerprint(snap),'changes':differences(rev.snapshot if rev else None,snap),'shipping_changed':bool(rev and fingerprint(rev.snapshot)!=fingerprint(snap))}
class ConfirmTarget(ivd.Actor):
    expected_fingerprint:str
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/recalls/{recall_id}/confirm-targets')
def confirm_targets(recall_id:str,body:ConfirmTarget):
    with Session() as s:
        candidate=ivd.get(s,Recall,recall_id)
        from .ivd_distribution import product_lock
        product_lock(s,candidate.product_id)
        r=lock(s,recall_id);snap=target_snapshot(s,r);old=latest(s,r)
        if body.expected_fingerprint!=fingerprint(snap):raise HTTPException(409,'출고 기록이 변경됐습니다. 차이를 확인하고 다시 확정하세요')
        if old and fingerprint(old.snapshot)==body.expected_fingerprint:return detail(s,r)
        if not snap['targets'] or not sum(x['target'] for x in snap['targets']):raise HTTPException(409,'대상 출고 수량이 없습니다')
        prior={a.scope_key:a for a in accounts(s,old)};new_keys={t['scope_key'] for t in snap['targets']}
        if any(a.physical+a.onsite>0 and a.scope_key not in new_keys for a in prior.values()):raise HTTPException(409,'처리 기록이 있는 거래처·로트는 대상에서 제거할 수 없습니다')
        rev=RecallRevision(id=ivd.uid(),recall_id=r.id,version=r.latest_version+1,snapshot=snap,reviewer=body.reviewer,reason=body.reason,created_at=ivd.now());s.add(rev);s.flush()
        for t in snap['targets']:
            a=prior.get(t['scope_key']);physical=a.physical if a else 0;onsite=a.onsite if a else 0
            if physical+onsite>t['target']:raise HTTPException(409,'새 대상 수량이 기존 처리 수량보다 작습니다. 처리 정정을 먼저 검토하세요')
            s.add(RecallAccount(id=ivd.uid(),revision_id=rev.id,scope_key=t['scope_key'],market=t['market'],lot_id=t['lot_id'],customer=t['customer'],target=t['target'],physical=physical,onsite=onsite))
            key=partner_key(t['market'],t['customer'])
            if not s.scalar(select(RecallPartner).where(RecallPartner.recall_id==r.id,RecallPartner.partner_key==key)):
                s.add(RecallPartner(id=ivd.uid(),recall_id=r.id,partner_key=key,market=t['market'],customer=t['customer']));s.flush()
        r.latest_version=rev.version;r.status='confirmed';event(s,r,body.reviewer,'targets_confirmed',{'revision_id':rev.id,'version':rev.version,'changes':differences(old.snapshot if old else None,snap),'reason':body.reason});s.commit();return detail(s,r)

def checked_partner(s,r,id,revision_id):
    p=ivd.get(s,RecallPartner,id);rev=latest(s,r)
    if p.recall_id!=r.id or not rev or rev.id!=revision_id:raise HTTPException(409,'거래처 또는 대상 개정본 불일치')
    if not any(a.market==p.market and a.customer==p.customer for a in accounts(s,rev)):raise HTTPException(422,'현재 대상 거래처가 아닙니다')
    return p
class Notification(ivd.Actor):
    revision_id:str
    notified_on:date
    response_due:date
    owner:str=Field(min_length=1,max_length=100)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
@router.post('/recalls/{recall_id}/partners/{partner_id}/notification')
def register_notification(recall_id:str,partner_id:str,body:Notification):
    if body.notified_on>pms.today() or body.response_due<body.notified_on:raise HTTPException(422,'실제 통보일·회신 기한을 확인하세요')
    with Session() as s:
        r=lock(s,recall_id);p=checked_partner(s,r,partner_id,body.revision_id);pms.check_evidence(s,r.product_id,body.evidence_ids)
        event(s,r,body.reviewer,'notification_recorded',{'partner_id':p.id,'before':p.notification,'record':body.model_dump(mode='json')});p.notification={**body.model_dump(mode='json'),'recorded_at':ivd.now()};r.status='in_progress';s.commit();return detail(s,r)
class Unresolved(ivd.Strict):
    account_id:str
    quantity:int=Field(gt=0)
    reason:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
class PartnerResponse(ivd.Actor):
    revision_id:str
    responded_on:date
    content:str=Field(min_length=1,max_length=5000)
    owner:str=Field(min_length=1,max_length=100)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    unresolved:list[Unresolved]=Field(default_factory=list,max_length=100)
@router.post('/recalls/{recall_id}/partners/{partner_id}/response')
def register_response(recall_id:str,partner_id:str,body:PartnerResponse):
    with Session() as s:
        r=lock(s,recall_id);p=checked_partner(s,r,partner_id,body.revision_id)
        if not p.notification or p.notification['revision_id']!=body.revision_id:raise HTTPException(409,'현재 개정본의 실제 통보 기록이 필요합니다')
        if not p.notification['notified_on']<=body.responded_on.isoformat()<=pms.today().isoformat():raise HTTPException(422,'회신일은 실제 통보일 이후 오늘까지입니다')
        pms.check_evidence(s,r.product_id,body.evidence_ids);quantities={}
        for u in body.unresolved:
            a=current_account(s,r,u.account_id)
            if (a.market,a.customer)!=(p.market,p.customer):raise HTTPException(422,'다른 거래처의 미해결 사유입니다')
            quantities[a.id]=quantities.get(a.id,0)+u.quantity
            if quantities[a.id]>a.target-a.physical-a.onsite:raise HTTPException(422,'미해결 사유 수량이 남은 수량을 초과합니다')
            pms.check_evidence(s,r.product_id,u.evidence_ids)
        event(s,r,body.reviewer,'response_recorded',{'partner_id':p.id,'before':p.response,'record':body.model_dump(mode='json')});p.response={**body.model_dump(mode='json'),'recorded_at':ivd.now()};r.status='in_progress';s.commit();return detail(s,r)

def receipt_dict(x):return {'id':x.id,'account_id':x.account_id,'scope_key':x.scope_key,'previous_id':x.previous_id,'physical':x.physical,'onsite':x.onsite,'evidence_ids':x.evidence_ids,'reason':x.reason,'reviewer':x.reviewer,'created_at':x.created_at}
class ReceiptInput(ivd.Actor):
    account_id:str
    physical:int=Field(ge=0)
    onsite:int=Field(ge=0)
    previous_id:str|None=None
    evidence_ids:list[str]=Field(default_factory=list,max_length=30)
    reason:str=Field(min_length=1,max_length=3000)
    @model_validator(mode='after')
    def nonzero(self):
        if not self.previous_id and self.physical+self.onsite==0:raise ValueError('신규 처리 수량이 0입니다')
        return self
@router.post('/recalls/{recall_id}/receipts',status_code=201)
def register_receipt(recall_id:str,body:ReceiptInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump())
    with Session() as s:
        r=lock(s,recall_id,closed=True);old=s.scalar(select(RecallReceipt).where(RecallReceipt.recall_id==r.id,RecallReceipt.idempotency_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'같은 요청 키의 내용 충돌')
            return receipt_dict(old)
        if r.status=='closed':raise HTTPException(409,'종결 후 처리 등록 제한')
        a=current_account(s,r,body.account_id);pms.check_evidence(s,r.product_id,body.evidence_ids);previous=None
        if body.previous_id:
            previous=ivd.get(s,RecallReceipt,body.previous_id)
            from .ivd_shipping_models import ShipmentReturn
            if s.scalar(select(ShipmentReturn.id).where(ShipmentReturn.receipt_id==previous.id)):raise HTTPException(409,'출고 반품 연결이 있는 입고는 별도 대사 검토 없이 정정할 수 없습니다')
            if previous.recall_id!=r.id or previous.scope_key!=a.scope_key:raise HTTPException(422,'정정 원본의 회수 건·거래처·로트 불일치')
            if s.scalar(select(RecallReceipt.id).where(RecallReceipt.previous_id==previous.id)):raise HTTPException(409,'이미 정정된 원본입니다. 마지막 정정본을 지정하세요')
        dp=body.physical-(previous.physical if previous else 0);do=body.onsite-(previous.onsite if previous else 0)
        changed=s.execute(update(RecallAccount).where(RecallAccount.id==a.id,RecallAccount.physical+dp>=0,RecallAccount.onsite+do>=0,RecallAccount.physical+RecallAccount.onsite+dp+do<=RecallAccount.target).values(physical=RecallAccount.physical+dp,onsite=RecallAccount.onsite+do)).rowcount
        if not changed:raise HTTPException(409,{'message':'대상 수량 초과 또는 음수 대사 방지','account_id':a.id})
        x=RecallReceipt(id=ivd.uid(),recall_id=r.id,account_id=a.id,scope_key=a.scope_key,previous_id=body.previous_id,idempotency_key=idempotency_key,request_hash=digest,physical=body.physical,onsite=body.onsite,evidence_ids=sorted(set(body.evidence_ids)),reason=body.reason,reviewer=body.reviewer,created_at=ivd.now());s.add(x);r.status='in_progress';event(s,r,body.reviewer,'receipt_recorded',receipt_dict(x))
        try:s.commit()
        except IntegrityError:raise HTTPException(409,'동시 등록 또는 정정 충돌. 같은 키로 재조회하세요')
        return receipt_dict(x)

class ExceptionDecision(ivd.Actor):
    quantity:int=Field(gt=0)
    reason:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
@router.post('/recalls/{recall_id}/accounts/{account_id}/exception')
def review_exception(recall_id:str,account_id:str,body:ExceptionDecision):
    with Session() as s:
        r=lock(s,recall_id);a=current_account(s,r,account_id)
        if body.quantity!=a.target-a.physical-a.onsite:raise HTTPException(409,'예외 수량은 현재 미해결 수량과 일치해야 합니다')
        pms.check_evidence(s,r.product_id,body.evidence_ids)
        old=s.scalar(select(RecallException).where(RecallException.account_id==a.id));record={**body.model_dump(),'decided_at':ivd.now()}
        event(s,r,body.reviewer,'exception_reviewed',{'account_id':a.id,'before':exception_dict(old) if old else None,'record':record})
        if old:
            for k,v in record.items():setattr(old,k,v)
        else:s.add(RecallException(id=ivd.uid(),account_id=a.id,**record))
        s.commit();return detail(s,r)
def exception_dict(x):return {'id':x.id,'quantity':x.quantity,'reason':x.reason,'evidence_ids':x.evidence_ids,'reviewer':x.reviewer,'decided_at':x.decided_at}

def blockers(s,r,rev,acc):
    blocked=[]
    if not rev:return [{'id':r.id,'reason':'회수 대상 미확정'}]
    if fingerprint(rev.snapshot)!=fingerprint(target_snapshot(s,r)):blocked.append({'id':rev.id,'reason':'사후 출고 변경: 차이를 확인하여 새 대상 개정본 확정 필요'})
    for p in partners(s,r):
        if not any((a.market,a.customer)==(p.market,p.customer) and a.target for a in acc):continue
        if not p.notification or p.notification['revision_id']!=rev.id:blocked.append({'id':p.id,'reason':'현재 개정본 실제 통보 이력 없음'})
        if not p.response or p.response['revision_id']!=rev.id:blocked.append({'id':p.id,'reason':'거래처 미회신'})
    superseded=set(s.scalars(select(RecallReceipt.previous_id).where(RecallReceipt.recall_id==r.id,RecallReceipt.previous_id.is_not(None))))
    for x in s.scalars(select(RecallReceipt).where(RecallReceipt.recall_id==r.id)):
        if x.id not in superseded and x.physical+x.onsite and not x.evidence_ids:blocked.append({'id':x.id,'reason':'실물 회수·현장 처리 증빙 누락'})
    for a in acc:
        active=[x for x in s.scalars(select(RecallReceipt).where(RecallReceipt.recall_id==r.id,RecallReceipt.scope_key==a.scope_key)) if x.id not in superseded]
        if (sum(x.physical for x in active),sum(x.onsite for x in active))!=(a.physical,a.onsite):blocked.append({'id':a.id,'reason':'처리 원장과 누적 수량 불일치'})
        left=a.target-a.physical-a.onsite
        if left:
            exception=s.scalar(select(RecallException).where(RecallException.account_id==a.id))
            if not exception or exception.quantity!=left:blocked.append({'id':a.id,'reason':f'미해결 {left}개: 예외 검토 수량·근거·결정 필요'})
    return blocked
@router.post('/recalls/{recall_id}/start-closure-review')
def start_closure_review(recall_id:str,body:ivd.Actor):
    with Session() as s:
        r=lock(s,recall_id)
        if not latest(s,r):raise HTTPException(409,'대상 확정 후 종결 검토를 시작하세요')
        r.status='closure_review';event(s,r,body.reviewer,'closure_review_started',{});s.commit();return detail(s,r)
@router.post('/recalls/{recall_id}/close')
def close_recall(recall_id:str,body:ivd.CloseInput):
    with Session() as s:
        r=lock(s,recall_id,closed=True)
        if r.status=='closed':return detail(s,r)
        rev=latest(s,r);pending=blockers(s,r,rev,accounts(s,rev))
        if r.status!='closure_review':pending.append({'id':r.id,'reason':'종결 검토 상태에서 결정하세요'})
        if pending:raise HTTPException(409,{'message':'회수 내부 종결 제한','blockers':pending})
        r.status='closed';r.closed_review={**body.model_dump(),'revision_id':rev.id,'decided_at':ivd.now()};event(s,r,body.reviewer,'internally_closed',r.closed_review);s.commit();return detail(s,r)

def detail(s,r):
    rev=latest(s,r);acc=accounts(s,rev);by_key={t['scope_key']:t for t in rev.snapshot['targets']} if rev else {};rows=[]
    for a in acc:
        ex=s.scalar(select(RecallException).where(RecallException.account_id==a.id))
        rows.append({**by_key[a.scope_key],'id':a.id,'physical':a.physical,'onsite':a.onsite,'unresolved':a.target-a.physical-a.onsite,'exception':exception_dict(ex) if ex else None})
    totals={k:sum(a[k] for a in rows) for k in ['target','physical','onsite','unresolved']};totals['physical_rate']=totals['physical']/totals['target'] if totals['target'] else None
    capa=pms.capa_detail(s,ivd.get(s,Capa,r.capa_id)) if r.capa_id else None
    snap=target_snapshot(s,r)
    versions=s.scalars(select(RecallRevision).where(RecallRevision.recall_id==r.id).order_by(RecallRevision.version)).all()
    return {'id':r.id,'product_id':r.product_id,'complaint_id':r.complaint_id,'capa_id':r.capa_id,'lot_ids':r.lot_ids,'markets':sorted({ivd.get(s,Lot,id).market for id in r.lot_ids}),'reason':r.reason,'contact':r.contact,'owner':r.owner,'status':r.status,'status_label':STATES[r.status],'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,r.product_id).fictional else '내부 검토용','latest_revision_id':rev.id if rev else None,'latest_version':r.latest_version,
        'accounts':rows,'totals':totals,'market_totals':{m:{k:sum(a[k] for a in rows if a['market']==m) for k in ['target','physical','onsite','unresolved']} for m in sorted({a['market'] for a in rows})},
        'partners':[{'id':p.id,'market':p.market,'customer':p.customer,'notification':p.notification,'response':p.response} for p in partners(s,r)],
        'revisions':[{'id':v.id,'version':v.version,'snapshot':v.snapshot,'reviewer':v.reviewer,'reason':v.reason,'created_at':v.created_at} for v in versions],
        'revision_differences':[{'from_version':versions[i-1].version,'to_version':v.version,'changes':differences(versions[i-1].snapshot,v.snapshot)} for i,v in enumerate(versions) if i>0],
        'source_shipments':snap['shipments'],'shipping_changed':bool(rev and fingerprint(rev.snapshot)!=fingerprint(snap)),'shipping_changes':differences(rev.snapshot if rev else None,snap),'receipts':[receipt_dict(x) for x in s.scalars(select(RecallReceipt).where(RecallReceipt.recall_id==r.id).order_by(RecallReceipt.created_at))],
        'blockers':blockers(s,r,rev,acc),'closed_review':r.closed_review,'capa_evidence':None if not capa else {'id':capa['id'],'status':capa['status'],'evaluations':capa['evaluations'],'changes':capa['changes'],'note':'회수 종결과 CAPA 효과성 판정은 각각 기록'},
        'history':[{'id':x.id,'actor':x.actor,'action':x.action,'payload':x.payload,'created_at':x.created_at} for x in s.scalars(select(RecallEvent).where(RecallEvent.recall_id==r.id).order_by(RecallEvent.id))]}
@router.get('/recalls')
def list_recalls(product_id:str|None=None,capa_id:str|None=None,complaint_id:str|None=None):
    with Session() as s:
        q=select(Recall)
        for key,value in [('product_id',product_id),('capa_id',capa_id),('complaint_id',complaint_id)]:
            if value:q=q.where(getattr(Recall,key)==value)
        return [{'id':r.id,'product_id':r.product_id,'status_label':STATES[r.status],'reason':r.reason,'latest_version':r.latest_version} for r in s.scalars(q.order_by(Recall.created_at))]
@router.get('/recalls/{recall_id}')
def get_recall(recall_id:str):
    with Session() as s:return detail(s,ivd.get(s,Recall,recall_id))
@router.get('/recalls/{recall_id}/partners/{partner_id}/notice')
def download_notice(recall_id:str,partner_id:str):
    with Session() as s:
        r=ivd.get(s,Recall,recall_id);rev=latest(s,r)
        if not rev:raise HTTPException(409,'회수 대상 확정이 필요합니다')
        p=checked_partner(s,r,partner_id,rev.id);targets=[t for t in rev.snapshot['targets'] if (t['market'],t['customer'])==(p.market,p.customer)]
        lines=['# 거래처 회수 통보 초안','가상 제품 · 검토용 예시' if ivd.get(s,Product,r.product_id).fictional else '내부 검토용',f'회수 건 {r.id} / 기준 대상 v{rev.version}',f'거래처: {p.customer} / 시장: {p.market}',f'회수 사유: {r.reason}',f'담당 연락처: {r.contact}','실제 통보일: 미기재 (담당자가 실제 통보 이력 등록 시 확정)','']
        lines += [f"- 확정 제품명: {t['product_name']} / 로트: {t['lot_number']} / 수량: {t['target']} / 당시 패키지: {t['package_id']}" for t in targets]
        return Response('\n'.join(lines),media_type='text/markdown',headers={'Content-Disposition':f'attachment; filename="recall-notice-{p.id}-v{rev.version}.md"'})

def markdown(d):
    safe=lambda v:html.escape(str(v)).replace('|','&#124;').replace('\n',' ')
    lines=['# IVD 로트 추적·회수 검토 보고서',d['watermark'],'',f"- 회수 건 ID: {d['id']} / 제품 {d['product_id']}",f"- 기준 개정본: v{d['latest_version']} / {d['latest_revision_id']}",f"- 상태: {d['status_label']} / 불만 {d['complaint_id']} / CAPA {d['capa_id']}",'- 사유: '+safe(d['reason']),'','| 시장 | 거래처 | 로트 | 대상 | 실물 회수 | 현장 처리 | 미해결 |','|---|---|---|---:|---:|---:|---:|']
    for a in d['accounts']:lines.append('| '+' | '.join(safe(a[k]) for k in ['market','customer','lot_number','target','physical','onsite','unresolved'])+' |')
    lines+=['','- 합계·실물 회수율: '+safe(d['totals']),'- 시장별 합계: '+safe(d['market_totals']),'- 검토 결정: '+safe(d['closed_review']),'- 종결 제한: '+safe(d['blockers']),'','## 개정본·원본 출고·통보·회신·입고 정정·예외 검토·CAPA 근거']
    for k in ['revisions','revision_differences','shipping_changes','partners','receipts','accounts','capa_evidence','history']:
        lines+=['',f'### {k}','```json',json.dumps(d[k],ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```']
    return '\n'.join(lines)+'\n'
@router.post('/recalls/{recall_id}/exports',status_code=201)
def export_recall(recall_id:str):
    with Session() as s:
        r=ivd.get(s,Recall,recall_id);d=detail(s,r);x=RecallExport(id=ivd.uid(),recall_id=r.id,snapshot=d,markdown=markdown(d),created_at=ivd.now());s.add(x);s.commit();return {'id':x.id,'json_url':f'/ivd/recall-exports/{x.id}?format=json','markdown_url':f'/ivd/recall-exports/{x.id}?format=markdown'}
@router.get('/recall-exports/{export_id}')
def download_export(export_id:str,format:Literal['json','markdown']='json'):
    with Session() as s:
        x=ivd.get(s,RecallExport,export_id);return Response(x.markdown if format=='markdown' else json.dumps(x.snapshot,ensure_ascii=False,indent=2),media_type='text/markdown' if format=='markdown' else 'application/json',headers={'Content-Disposition':f'attachment; filename="recall-{x.id}.{ "md" if format=="markdown" else "json" }"'})
