"""QA-authorized quarantine dispositions using the existing lot/stock lock boundary."""
import json,os,secrets,copy
from datetime import datetime,timezone
from typing import Literal
from fastapi import APIRouter,Depends,Header,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from pydantic import Field,field_validator
from sqlalchemy import select
from .db import Session
from . import ivd,ivd_holds as holds,ivd_distribution as distribution
from .ivd_hold_models import StockPosition,StockMovement,QuarantineCount,QualityHold
from .ivd_pms_models import Lot,Capa
from .ivd_models import Package,Document,Mapping
from .ivd_distribution_models import LotDocumentApplication,DistributionPlan
from .ivd_disposition_models import Disposition,DispositionExecution,DispositionEvent
from .specs import fingerprint
router=APIRouter(prefix='/ivd',tags=['IVD 격리 재고 처분'])
STATES={'draft':'초안','pending':'승인 대기','approved':'승인','completed':'실행 확인 완료','rejected':'반려','cancelled':'미실행 예약 취소'}
KINDS={'destroy':'폐기','supplier_return':'공급사 반송','document_rework':'문서 정정 후 재검토'}
bearer=HTTPBearer(auto_error=False)

def qa(credentials:HTTPAuthorizationCredentials|None=Depends(bearer)):
    from .security import principal,permission
    p=principal.get()
    if p:
        permission(p,'qa');return p.id
    try:accounts=json.loads(os.getenv('IVD_QA_TOKENS','{}'))
    except (ValueError,TypeError):raise HTTPException(503,'QA 계정 설정 오류')
    if not isinstance(accounts,dict):raise HTTPException(503,'QA 계정 설정 오류')
    if credentials:
        for token,name in accounts.items():
            if isinstance(name,str) and name.strip() and secrets.compare_digest(credentials.credentials,token):return name
    raise HTTPException(403,'서버에 등록된 QA 승인 자격이 필요합니다')

def event(s,d,kind,data):s.add(DispositionEvent(id=ivd.uid(),disposition_id=d.id,kind=kind,snapshot=data,created_at=ivd.now()))
def heads(s,id):
    rows=list(s.scalars(select(DispositionExecution).where(DispositionExecution.disposition_id==id).order_by(DispositionExecution.created_at,DispositionExecution.id)));replaced={x.previous_id for x in rows if x.previous_id}
    return [x for x in rows if x.id not in replaced]
def executed(s,d):return sum(x.quantity for x in heads(s,d.id))
def balance(s,position_id):
    p=ivd.get(s,StockPosition,position_id);lot=ivd.get(s,Lot,p.lot_id);count=holds.latest_count(s,p.id);is_active=bool(holds.active(s,lot.id));current=bool(count and count.snapshot['position_version']==p.version)
    quarantine=count.snapshot['quarantine_quantity'] if count and is_active else 0
    rows=list(s.scalars(select(Disposition).where(Disposition.position_id==p.id)));reserved=0;totals={k:0 for k in KINDS};rework_review=0
    for d in rows:
        qty=executed(s,d);totals[d.kind]+=qty
        if d.state=='approved':reserved+=d.quantity-qty
        if d.kind=='document_rework' and qty and is_active:
            current_ids={h.id for h in holds.active(s,lot.id)}
            from .ivd_partial_releases import released_for_execution
            rework_review+=sum(max(0,x.quantity-released_for_execution(s,x.id)) for x in heads(s,d.id) if current_ids & set(x.snapshot['before_balance']['active_hold_ids']))
    return {'position_id':p.id,'product_id':lot.product_id,'lot_id':lot.id,'market':lot.market,'warehouse':p.warehouse,'location':p.location,'book_quantity':p.quantity,'current_confirmation':current,'current_quarantine_quantity':quarantine,'reserved_unexecuted_quantity':reserved,'additional_disposable_quantity':max(0,quarantine-reserved),'awaiting_rework_release_quantity':rework_review,'executed_by_type':totals,'active_hold_ids':[h.id for h in holds.active(s,lot.id)],'watermark':'가상 제품 · 검토용 예시','note':'문서 정정 완료 수량은 해제 검토 중이며 같은 위치의 새 처분 승인은 제한합니다. 거래처 회수량은 별도 집계합니다.'}
def ensure_capacity(s,position_id,quantity):
    b=balance(s,position_id)
    if quantity<b['reserved_unexecuted_quantity']+b['awaiting_rework_release_quantity']:raise HTTPException(409,{'message':'처분 예약·문서 정정 검토 수량보다 적은 재고 확인은 불가','position_id':position_id,'balance':b})
def detail(s,d):
    return {'id':d.id,'position_id':d.position_id,'hold_id':d.hold_id,'capa_id':d.capa_id,'kind':d.kind,'kind_label':KINDS[d.kind],'quantity':d.quantity,'state':d.state,'state_label':STATES[d.state],'spec':d.spec,'approval':d.approval,'executed_quantity':executed(s,d),'remaining_approved_quantity':d.quantity-executed(s,d) if d.state=='approved' else 0,'balance':balance(s,d.position_id),'executions':[{'id':x.id,'previous_id':x.previous_id,'quantity':x.quantity,'snapshot':x.snapshot,'created_at':x.created_at,'effective':x.id in {h.id for h in heads(s,d.id)}} for x in s.scalars(select(DispositionExecution).where(DispositionExecution.disposition_id==d.id).order_by(DispositionExecution.created_at))],'history':[{'id':x.id,'kind':x.kind,'snapshot':x.snapshot,'created_at':x.created_at} for x in s.scalars(select(DispositionEvent).where(DispositionEvent.disposition_id==d.id).order_by(DispositionEvent.created_at))],'watermark':'가상 제품 · 검토용 예시'}
def locked(s,id):
    d=ivd.get(s,Disposition,id);p=ivd.get(s,StockPosition,d.position_id);lot,state=holds.lock_lot(s,p.lot_id);s.refresh(d);s.refresh(p);return d,p,lot

class Reason(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
class Request(Reason):
    position_id:str
    product_id:str
    lot_id:str
    market:Literal['KR','EU']
    hold_id:str
    capa_id:str|None=None
    kind:Literal['destroy','supplier_return','document_rework']
    quantity:int=Field(gt=0,le=1000000000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    requester:str=Field(min_length=1,max_length=100)
@router.post('/dispositions',status_code=201)
def create(body:Request,idempotency_key:str=Header(min_length=1,max_length=200)):
    digest=fingerprint(body.model_dump())
    with Session() as s:
        p=ivd.get(s,StockPosition,body.position_id);lot,state=holds.lock_lot(s,p.lot_id);old=s.scalar(select(Disposition).where(Disposition.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'처분 요청 멱등 키 충돌')
            return detail(s,old)
        h=ivd.get(s,QualityHold,body.hold_id)
        if (lot.product_id,lot.id,lot.market)!=(body.product_id,body.lot_id,body.market) or h.lot_id!=lot.id:raise HTTPException(422,'처분 제품·시장·로트·위치·보류 범위 불일치')
        if h.state not in holds.ACTIVE:raise HTTPException(409,'활성 보류 재고만 처분 요청할 수 있습니다')
        if body.capa_id:
            ca=ivd.get(s,Capa,body.capa_id)
            if (ca.product_id,ca.market)!=(lot.product_id,lot.market):raise HTTPException(422,'다른 제품·시장 CAPA')
        spec={**body.model_dump(),'evidence':holds.proof(s,lot.product_id,body.evidence_ids),'warehouse':p.warehouse,'location':p.location}
        d=Disposition(id=ivd.uid(),position_id=p.id,hold_id=h.id,capa_id=body.capa_id,kind=body.kind,quantity=body.quantity,state='draft',spec=spec,approval=None,request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(d);s.flush();event(s,d,'created',spec);s.commit();return detail(s,d)
@router.post('/dispositions/{id}/submit')
def submit(id:str,body:Reason):
    with Session() as s:
        d,p,lot=locked(s,id)
        if d.state=='pending':return detail(s,d)
        if d.state!='draft':raise HTTPException(409,'초안만 승인 대기로 전환할 수 있습니다')
        d.state='pending';event(s,d,'submitted',body.model_dump());s.commit();return detail(s,d)
@router.post('/dispositions/{id}/approve')
def approve(id:str,body:Reason,actor:str=Depends(qa)):
    with Session() as s:
        d,p,lot=locked(s,id)
        if d.state in ['approved','completed']:return detail(s,d)
        if d.state!='pending':raise HTTPException(409,'승인 대기 처분만 승인할 수 있습니다')
        h=ivd.get(s,QualityHold,d.hold_id);b=balance(s,p.id);count=holds.latest_count(s,p.id)
        if h.state not in holds.ACTIVE or not b['current_confirmation'] or count.snapshot['physical_quantity']!=p.quantity:raise HTTPException(409,'활성 보류와 현재 장부·실물 격리 확인이 필요합니다')
        if b['awaiting_rework_release_quantity']:raise HTTPException(409,{'message':'같은 위치의 문서 정정 수량 해제 검토가 진행 중입니다','balance':b})
        if d.quantity>b['additional_disposable_quantity']:raise HTTPException(409,{'message':'격리 재고 처분 예약 가능 수량 초과','balance':b})
        applications=list(s.scalars(select(LotDocumentApplication).where(LotDocumentApplication.lot_id==lot.id)))
        d.approval={'reviewer':actor,'decided_at':ivd.now(),'reason':body.reason,'evidence':holds.proof(s,lot.product_id,d.spec['evidence_ids']),'position_version':p.version,'count_id':count.id,'balance':b,'baseline_application_ids':[a.id for a in applications]};d.state='approved';event(s,d,'approved',copy.deepcopy(d.approval));s.commit();return detail(s,d)
@router.post('/dispositions/{id}/reject')
def reject(id:str,body:Reason,actor:str=Depends(qa)):
    with Session() as s:
        d,p,lot=locked(s,id)
        if d.state!='pending':raise HTTPException(409,'승인 대기 건만 반려할 수 있습니다')
        d.state='rejected';event(s,d,'rejected',{'reviewer':actor,'reason':body.reason,'decided_at':ivd.now()});s.commit();return detail(s,d)
@router.post('/dispositions/{id}/cancel')
def cancel(id:str,body:Reason):
    with Session() as s:
        d,p,lot=locked(s,id)
        if d.state=='cancelled':return detail(s,d)
        if d.state not in ['draft','pending','approved']:raise HTTPException(409,'미실행 잔량이 있는 처분만 취소할 수 있습니다')
        remaining=d.quantity-executed(s,d);d.state='cancelled';event(s,d,'cancelled',{**body.model_dump(),'cancelled_unexecuted_quantity':remaining,'decided_at':ivd.now()});s.commit();return detail(s,d)

def check_rework(s,d,document_id,application_id):
    a=ivd.get(s,LotDocumentApplication,application_id or '');p=ivd.get(s,StockPosition,d.position_id);lot=ivd.get(s,Lot,p.lot_id);plan=ivd.get(s,DistributionPlan,a.plan_id);doc=ivd.get(s,Document,document_id or '');pkg=ivd.get(s,Package,plan.package_id)
    latest=s.scalar(select(LotDocumentApplication).where(LotDocumentApplication.lot_id==lot.id,LotDocumentApplication.document_type==a.document_type).order_by(LotDocumentApplication.version.desc()).limit(1))
    if a.lot_id!=lot.id or (plan.product_id,plan.market)!=(lot.product_id,lot.market) or a.document_type not in ['ifu','labeling'] or doc.id!=plan.document_id or doc.id!=a.snapshot['actual_document']['id'] or a.snapshot['status']!='matched' or pkg.status!='internal_complete' or latest.id!=a.id:raise HTTPException(422,'현재 로트의 승인 설명서/표시사항과 최신 실제 적용 확인이 필요합니다')
    if a.id in d.approval['baseline_application_ids'] or not a.previous_id:raise HTTPException(409,'승인 이후의 문서 교체·적용 확인 이력이 필요합니다')
    if distribution.plan_dict(s,plan)['blockers']:raise HTTPException(409,'문서 배포의 필수 부서 확인·계획 충돌을 해결하세요')
    return {'document':ivd.document_dict(doc),'application':distribution.app_dict(s,a),'application_evidence':holds.proof(s,lot.product_id,a.snapshot['evidence_ids']),'previous_application_id':a.previous_id}

class Execution(Reason):
    quantity:int=Field(ge=0,le=1000000000)
    executed_at:datetime
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
    previous_id:str|None=None
    document_id:str|None=None
    application_id:str|None=None
    @field_validator('executed_at')
    @classmethod
    def aware(cls,v):
        if v.tzinfo is None or v.utcoffset() is None or v>datetime.now(timezone.utc):raise ValueError('현재 이전의 오프셋 포함 실행 일시 필요')
        return v
@router.post('/dispositions/{id}/executions',status_code=201)
def execute(id:str,body:Execution,idempotency_key:str=Header(min_length=1,max_length=200),credentials:HTTPAuthorizationCredentials|None=Depends(bearer)):
    digest=fingerprint({'disposition_id':id,**body.model_dump(mode='json')})
    with Session() as s:
        d,p,lot=locked(s,id);old=s.scalar(select(DispositionExecution).where(DispositionExecution.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'처분 실행 멱등 키 충돌')
            return {'execution_id':old.id,'disposition':detail(s,d)}
        if d.state not in ['approved','completed','cancelled'] or not d.approval:raise HTTPException(409,'QA 승인 전에는 실행을 확인할 수 없습니다')
        if body.executed_at<datetime.fromisoformat(d.approval['decided_at']):raise HTTPException(422,'실행 일시는 QA 승인 시각보다 이전일 수 없습니다')
        previous=None;actor=body.reviewer
        if body.previous_id:
            actor=qa(credentials);previous=ivd.get(s,DispositionExecution,body.previous_id)
            if previous.disposition_id!=d.id or previous.id not in {x.id for x in heads(s,d.id)}:raise HTTPException(409,'현재 유효한 원본 실행을 지정하세요')
            from .ivd_partial_releases import execution_guard
            execution_guard(s,previous,body.quantity)
        elif d.state!='approved' or body.quantity==0:raise HTTPException(409,'미실행 승인 잔량과 양수 수량이 필요합니다')
        delta=body.quantity-(previous.quantity if previous else 0);total=executed(s,d)+delta
        from .ivd_partial_releases import units
        if d.kind!='document_rework' and units(s,p.id):raise HTTPException(409,'보관 단위로 구분된 재고는 위치 전체 처분으로 차감할 수 없습니다')
        if total>d.quantity or (d.state=='cancelled' and delta>0):raise HTTPException(409,'승인 수량 또는 취소 전 실행 수량 초과')
        if not holds.active(s,lot.id):raise HTTPException(409,'해제된 재고의 처분 실행·정정은 새 보류 검토가 필요합니다')
        b=balance(s,p.id);count=holds.latest_count(s,p.id)
        if not b['current_confirmation'] or count.snapshot['physical_quantity']!=p.quantity:raise HTTPException(409,'현재 장부·실물 격리 확인이 필요합니다')
        if d.kind!='document_rework' and delta>b['current_quarantine_quantity']:raise HTTPException(409,'현재 격리 수량 초과')
        refs=holds.proof(s,lot.product_id,body.evidence_ids);doc=check_rework(s,d,body.document_id,body.application_id) if d.kind=='document_rework' else None
        x=DispositionExecution(id=ivd.uid(),disposition_id=d.id,previous_id=body.previous_id,quantity=body.quantity,snapshot={**body.model_dump(mode='json'),'reviewer':actor,'evidence':refs,'document_rework':doc,'before_balance':b,'approval':copy.deepcopy(d.approval)},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(x);s.flush()
        if d.kind!='document_rework':
            # A correction reverses only the delta; no old movement or confirmation is overwritten.
            before=p.quantity;p.quantity-=delta;p.version+=1
            if p.quantity<0:raise HTTPException(409,'장부 재고 음수 방지')
            snap={**copy.deepcopy(count.snapshot),'physical_quantity':count.snapshot['physical_quantity']-delta,'quarantine_quantity':count.snapshot['quarantine_quantity']-delta,'book_quantity':p.quantity,'position_version':p.version,'difference':0,'evidence':refs,'evidence_ids':body.evidence_ids,'reviewer':actor,'confirmed_at':body.executed_at.isoformat(),'reason':body.reason,'execution_id':x.id}
            s.add(QuarantineCount(id=ivd.uid(),position_id=p.id,version=count.version+1,previous_id=count.id,snapshot=snap,created_at=ivd.now()))
            s.add(StockMovement(id=ivd.uid(),position_id=p.id,kind='disposition_'+d.kind,delta=-delta,request_key='disposition-execution:'+x.id,request_hash=digest,snapshot={'disposition_id':d.id,'execution_id':x.id,'previous_execution_id':body.previous_id,'before':before,'after':p.quantity,'reviewer':actor,'evidence':refs,'reason':body.reason},created_at=ivd.now()))
        if d.state!='cancelled':d.state='completed' if total==d.quantity else 'approved'
        s.flush();x.snapshot={**x.snapshot,'after_balance':balance(s,p.id)};event(s,d,'execution_corrected' if previous else 'execution_confirmed',{'execution_id':x.id,'previous_id':body.previous_id,'quantity':body.quantity,'delta':delta,'reviewer':actor,'reason':body.reason});s.commit();return {'execution_id':x.id,'disposition':detail(s,d)}

def release_blockers(s,lot_id):
    out=[]
    for p in s.scalars(select(StockPosition).where(StockPosition.lot_id==lot_id)):
        for d in s.scalars(select(Disposition).where(Disposition.position_id==p.id)):
            if d.state=='approved' and executed(s,d)<d.quantity:out.append({'id':d.id,'reason':'처분 승인 미실행 예약이 남아 있음: 실행 또는 취소 필요'})
            if d.kind=='document_rework':
                for x in heads(s,d.id):
                    if not x.quantity:continue
                    if not {h.id for h in holds.active(s,lot_id)} & set(x.snapshot['before_balance']['active_hold_ids']):continue
                    try:check_rework(s,d,x.snapshot['document_id'],x.snapshot['application_id'])
                    except HTTPException:out.append({'id':x.id,'reason':'문서 정정 실제 적용 근거 변경: 최신 자료 재확인 필요'})
    return out
@router.get('/dispositions')
def listing(position_id:str|None=None):
    with Session() as s:
        q=select(Disposition)
        if position_id:q=q.where(Disposition.position_id==position_id)
        return [detail(s,d) for d in s.scalars(q.order_by(Disposition.created_at.desc()))]
@router.get('/dispositions/{id}')
def get_disposition(id:str):
    with Session() as s:return detail(s,ivd.get(s,Disposition,id))
@router.get('/inventory/positions/{id}/disposition-balance')
def get_balance(id:str):
    with Session() as s:return balance(s,id)
