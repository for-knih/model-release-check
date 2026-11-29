"""Scoped incident trace, reviewed gaps and immutable audit exports."""
import copy
from datetime import date
from typing import Literal
from fastapi import APIRouter,HTTPException,Header,UploadFile,File
from fastapi.responses import Response
from pydantic import Field,model_validator
from sqlalchemy import select,update,func
from .db import Session
from . import ivd,ivd_pms as pms,ivd_recall as recall,ivd_reporting as reporting,ivd_trends as trends
from .ivd_models import Product,Document,Evidence,Package,Mapping,EvidenceLink,Supplement,Event,ChangeRequest,ChangeMarket,ChangeEvent,ProductRevision
from .ivd_pms_models import Lot,Complaint,ComplaintEvent,ComplaintCapa,Capa,CapaEvent,CapaChange,Effectiveness,CapaAction,EffectivenessPlan
from .ivd_recall_models import Recall,RecallRevision,RecallEvent
from .ivd_reporting_models import ReportingCase,ReportingDecision,ReportingDeadline,InternalReport,ReportingEvent
from .ivd_trend_models import QualitySignal,SignalReview
from .ivd_audit_models import AuditCase,AuditEntry,AuditPackage
from .specs import fingerprint
from .audit_zip import bundle,verify,MAX_BYTES

router=APIRouter(prefix='/ivd',tags=['IVD 감사 증빙'])
STATES={'linked':'연결됨','missing':'누락','needs_check':'확인 필요','not_applicable':'해당 없음'}

def row(x):return {c.name:copy.deepcopy(getattr(x,c.name)) for c in x.__table__.columns}
def locked(s,id):
    if not s.execute(update(AuditCase).where(AuditCase.id==id).values(epoch=AuditCase.epoch+1)).rowcount:raise HTTPException(404,'감사 건 없음')
    return s.get(AuditCase,id,populate_existing=True)
def entries(s,id):return [dict(id=x.id,kind=x.kind,created_at=x.created_at,**x.data) for x in s.scalars(select(AuditEntry).where(AuditEntry.audit_id==id).order_by(AuditEntry.created_at,AuditEntry.id))]
def add_entry(s,a,kind,data):
    e=AuditEntry(id=ivd.uid(),audit_id=a.id,kind=kind,data=data,created_at=ivd.now());s.add(e);s.flush();return e

class Scope(ivd.Actor):
    product_id:str
    markets:list[Literal['KR','EU']]=Field(min_length=1,max_length=2)
    lot_ids:list[str]=Field(default_factory=list,max_length=100)
    incident_id:str|None=None
    period_start:date|None=None
    period_end:date|None=None
    owner:str=Field(min_length=1,max_length=100)
    @model_validator(mode='after')
    def valid(self):
        if bool(self.period_start)!=bool(self.period_end) or (self.period_start and self.period_start>self.period_end):raise ValueError('시작·종료일을 함께 올바르게 지정하세요')
        if len(set(self.markets))!=len(self.markets):raise ValueError('시장 중복')
        return self

@router.post('/audit-cases',status_code=201)
def create(body:Scope):
    with Session() as s:
        ivd.get(s,Product,body.product_id)
        for id in body.lot_ids:
            lot=ivd.get(s,Lot,id)
            if lot.product_id!=body.product_id or lot.market not in body.markets:raise HTTPException(422,'감사 제품·시장 범위와 다른 로트')
        if body.incident_id:
            cp=ivd.get(s,Complaint,body.incident_id)
            if cp.product_id!=body.product_id:raise HTTPException(422,'다른 제품 사건')
            if body.lot_ids and cp.lot_id not in body.lot_ids:raise HTTPException(422,'사건 로트가 범위 밖입니다')
        scope=body.model_dump(mode='json',exclude={'reviewer','owner'});scope['markets']=sorted(scope['markets']);scope['lot_ids']=sorted(set(scope['lot_ids']))
        a=AuditCase(id=ivd.uid(),product_id=body.product_id,scope=scope,owner=body.owner,created_at=ivd.now());s.add(a);s.flush();add_entry(s,a,'created',{'reviewer':body.reviewer,'scope':scope});s.commit();return {'id':a.id,'scope':a.scope}


def trace(s,a):
    scope=a.scope;markets=scope['markets'];lotids=scope['lot_ids'];nodes={};material_ids=set();package_ids=set();unresolved=[]
    def add(kind,x,data=None,market=None,revision=None,occurred=None,owner=None,reason=None,decided=None):
        d=row(x) if data is None else copy.deepcopy(data);id=str(x.id)
        key=kind+':'+id
        if key in nodes:return
        nodes[key]={'key':key,'kind':kind,'id':id,'revision':revision,'market':market or getattr(x,'market',None),'owner':owner or getattr(x,'owner',None) or getattr(x,'actor',None) or getattr(x,'reviewer',None),'reason':reason or getattr(x,'reason',None),'occurred_at':occurred,'registered_at':getattr(x,'created_at',None),'decided_at':decided,'state':'linked','state_label':'연결됨','record':d,'evidence_ids':d.get('evidence_ids',[])}
        def collect(value):
            if isinstance(value,dict):
                for k,v in value.items():
                    if k=='evidence_ids' and isinstance(v,list):material_ids.update(i for i in v if isinstance(i,str))
                    else:collect(v)
            elif isinstance(value,list):
                for v in value:collect(v)
        collect(d)
    def package(id):
        if not id or id in package_ids:return
        p=ivd.get(s,Package,id)
        if p.product_id!=a.product_id or p.market not in markets:return
        package_ids.add(id);add('document_package',p,revision=p.version)
        for m in ivd.rows(s,Mapping,id):
            add('requirement',m,market=p.market,reason=m.rationale,revision=p.version)
            if m.document_id:
                d=ivd.get(s,Document,m.document_id);add('document',d,market=p.market,revision=d.revision)
            material_ids.update(ivd.links(s,m))
        for r in ivd.rows(s,Supplement,id):
            add('supplement',r,market=p.market,owner=r.owner,reason=r.closure_reason or r.reason)
            if r.status!='closed':unresolved.append({'id':r.id,'kind':'supplement','market':p.market,'reason':r.reason,'owner':r.owner,'due_date':r.due_date})
        for e in ivd.rows(s,Event,id):add('document_review',e,market=p.market,reason=e.action,decided=e.created_at)
    q=select(Complaint).where(Complaint.product_id==a.product_id)
    if scope['incident_id']:q=q.where(Complaint.id==scope['incident_id'])
    else:q=q.where(Complaint.market.in_(markets))
    if scope['period_start']:q=q.where(Complaint.received_on>=scope['period_start'],Complaint.received_on<=scope['period_end'])
    if lotids:q=q.where(Complaint.lot_id.in_(lotids))
    complaints=list(s.scalars(q.order_by(Complaint.id)));cpids={c.id for c in complaints};capas=set();recalls=set();changes=set()
    for c in complaints:
        if c.market not in markets:
            # Shared incident identity is visible across markets; its market-scoped evidence is not.
            add('incident_reference',c,{'id':c.id,'product_id':c.product_id,'market':c.market,'description':c.description,'received_on':c.received_on,'scope_note':'원본 사건 식별만 표시, 다른 시장 증빙 제외'},occurred=c.received_on)
        else:
            add('complaint',c,occurred=c.received_on,decided=(c.confirmed_cause or {}).get('reviewed_at'))
            if c.lot_id:
                lot=ivd.get(s,Lot,c.lot_id);add('lot',lot,revision=lot.product_revision_id);package(lot.package_id)
                rev=ivd.get(s,ProductRevision,lot.product_revision_id);add('product_revision',rev,market=lot.market,revision=rev.revision)
            else:unresolved.append({'id':c.id,'kind':'lot','reason':'로트 확인 필요','owner':c.owner})
            for e in s.scalars(select(ComplaintEvent).where(ComplaintEvent.complaint_id==c.id).order_by(ComplaintEvent.id)):add('complaint_review',e,market=c.market,occurred=c.received_on,decided=e.created_at,reason=e.action)
            capas.update(s.scalars(select(ComplaintCapa.capa_id).where(ComplaintCapa.complaint_id==c.id)))
            recalls.update(s.scalars(select(Recall.id).where(Recall.complaint_id==c.id)))
    for id in sorted(capas):
        c=ivd.get(s,Capa,id)
        if c.market not in markets:continue
        # Use existing API serializer, but scope change results and recall details separately.
        detail=pms.capa_detail(s,c);detail.pop('changes',None);detail.pop('recalls',None);detail.pop('distributions',None);detail.pop('evaluations',None);detail.pop('history',None)
        add('capa',c,detail,reason=(c.closed_review or {}).get('reason'))
        for cls,kind in [(CapaAction,'capa_action'),(EffectivenessPlan,'effectiveness_plan'),(Effectiveness,'effectiveness'),(CapaEvent,'capa_review')]:
            for x in s.scalars(select(cls).where(cls.capa_id==id).order_by(cls.id)):add(kind,x,market=c.market,revision=getattr(x,'version',None),decided=getattr(x,'created_at',None) if kind=='capa_review' else None)
        recalls.update(s.scalars(select(Recall.id).where(Recall.capa_id==id)))
        changes.update(s.scalars(select(CapaChange.change_id).where(CapaChange.capa_id==id)))
    for id in sorted(recalls):
        r=ivd.get(s,Recall,id);selected=[ivd.get(s,Lot,l) for l in r.lot_ids if not lotids or l in lotids]
        if not any(l.market in markets for l in selected):continue
        d=row(r);d['lot_ids']=[l.id for l in selected if l.market in markets];add('recall',r,d,market=','.join(sorted({l.market for l in selected if l.market in markets})))
        for rev in s.scalars(select(RecallRevision).where(RecallRevision.recall_id==id).order_by(RecallRevision.version)):
            snap=copy.deepcopy(rev.snapshot)
            # Accounts are already represented in existing recall API. Preserve only selected market/lot rows here.
            for k,v in list(snap.items()):
                if isinstance(v,list) and v and isinstance(v[0],dict) and 'market' in v[0]:snap[k]=[i for i in v if i['market'] in markets and (not lotids or i.get('lot_id',i.get('id')) in lotids)]
            add('recall_revision',rev,{'id':rev.id,'version':rev.version,'snapshot':snap,'reason':rev.reason,'reviewer':rev.reviewer},revision=rev.version,reason=rev.reason,decided=rev.created_at)
    for id in sorted(changes):
        c=ivd.get(s,ChangeRequest,id)
        cm=list(s.scalars(select(ChangeMarket).where(ChangeMarket.change_id==id,ChangeMarket.market.in_(markets))))
        add('change',c,{'id':c.id,'product_id':c.product_id,'base_revision_id':c.base_revision_id,'changes':c.changes,'status':c.status,'reason':c.reason,'requester':c.requester},owner=c.requester,reason=c.reason)
        for m in cm:
            add('change_market',m,market=m.market,decided=(m.judgment or {}).get('reviewed_at'))
            for pid in [m.baseline_package_id,m.work_package_id,m.final_package_id]:package(pid)
        for e in s.scalars(select(ChangeEvent).where(ChangeEvent.change_id==id).order_by(ChangeEvent.id)):
            # Global event payload can contain other markets: expose identity/action only.
            add('change_review',e,{'id':e.id,'action':e.action,'actor':e.actor,'created_at':e.created_at},decided=e.created_at,reason=e.action)
    linked_sources={'complaint':cpids,'recall':recalls}
    for signal in s.scalars(select(QualitySignal).where(QualitySignal.product_id==a.product_id,QualitySignal.market.in_(markets)).order_by(QualitySignal.id)):
        agg=signal.snapshot.get('aggregation',{});ids=set(agg.get('incident_ids',[]))|{x['id'] for x in agg.get('complaints',[])}
        if ids & cpids:
            add('quality_signal',signal,{'id':signal.id,'rule_id':signal.rule_id,'status':signal.status,'review':signal.review,'selected_incident_ids':sorted(ids & cpids),'automatic_detection':signal.snapshot.get('automatic_detection'),'scope_note':'원본 집계의 범위는 신호 API에서 확인. 감사 범위 사건 ID만 연결'});linked_sources.setdefault('signal',set()).add(signal.id)
    for case in s.scalars(select(ReportingCase).where(ReportingCase.product_id==a.product_id,ReportingCase.market.in_(markets)).order_by(ReportingCase.id)):
        if case.source_id not in linked_sources.get(case.source_kind,set()):continue
        # Avoid unscoped source snapshot; source identity remains explicit.
        d=reporting.case_detail(s,case);d.pop('source_snapshot',None);add('market_reporting',case,d,market=case.market)
        for r in s.scalars(select(InternalReport).where(InternalReport.case_id==case.id).order_by(InternalReport.version)):
            d=copy.deepcopy(reporting.report_dict(s,r))
            # A cross-market source retains its identity; do not export its unscoped context as evidence.
            if any(c.id==case.source_id and c.market!=case.market for c in complaints):d['snapshot']['context']={'source_id':case.source_id,'note':'다른 시장 원본 내용 제외; 해당 시장 판단·제출 스냅샷 보존'}
            add('internal_report',r,d,market=case.market,revision=r.version,decided=(r.internal_review or {}).get('reviewed_at'))
        for e in s.scalars(select(ReportingEvent).where(ReportingEvent.case_id==case.id).order_by(ReportingEvent.id)):add('reporting_review',e,market=case.market,decided=e.created_at,reason=e.action)
    # Distribution records use the same market-scoped lot provenance as the incident trace.
    from . import ivd_distribution as distribution
    from .ivd_distribution_models import DistributionPlan,DistributionConfirmation,LotDocumentApplication,DocumentDistributionEvent
    selected_lots={n['id'] for n in nodes.values() if n['kind']=='lot'}|set(lotids)
    for lid in sorted(selected_lots):
        scope_lot=ivd.get(s,Lot,lid);add('lot',scope_lot,revision=scope_lot.product_revision_id);package(scope_lot.package_id)
    for dp in s.scalars(select(DistributionPlan).where(DistributionPlan.product_id==a.product_id,DistributionPlan.market.in_(markets)).order_by(DistributionPlan.created_at)):
        selected=selected_lots & set(dp.definition['lot_ids'])
        if not selected:continue
        add('distribution_plan',dp,distribution.plan_dict(s,dp),revision=dp.version,owner=dp.definition['reviewer'],reason=dp.definition['reason']);package(dp.package_id)
        for cf in s.scalars(select(DistributionConfirmation).where(DistributionConfirmation.plan_id==dp.id).order_by(DistributionConfirmation.id)):
            add('distribution_confirmation',cf,{'id':cf.id,'plan_id':dp.id,'department':cf.department,**cf.snapshot},market=dp.market,revision=dp.version,owner=cf.snapshot['reviewer'],decided=cf.snapshot['confirmed_at'])
        for ap in s.scalars(select(LotDocumentApplication).where(LotDocumentApplication.plan_id==dp.id,LotDocumentApplication.lot_id.in_(selected)).order_by(LotDocumentApplication.version)):
            add('document_application',ap,distribution.app_dict(s,ap),market=dp.market,revision=ap.version,occurred=ap.snapshot['work_date'],owner=ap.snapshot['reviewer'],reason=ap.snapshot['reason'],decided=ap.snapshot['confirmed_at'])
        for de in s.scalars(select(DocumentDistributionEvent).where(DocumentDistributionEvent.plan_id==dp.id).order_by(DocumentDistributionEvent.created_at)):
            if de.application_id:
                ap=ivd.get(s,LotDocumentApplication,de.application_id)
                if ap.lot_id not in selected:continue
            add('distribution_review',de,{'id':de.id,'plan_id':dp.id,'kind':de.kind,**de.snapshot},market=dp.market,decided=de.created_at,owner=de.snapshot.get('reviewer'),reason=de.snapshot.get('reason'))
        for lid in sorted(selected):
            item=next(x for x in distribution.lot_detail(s,ivd.get(s,Lot,lid),date.today().isoformat())['items'] if x['plan']['id']==dp.id)
            if item['active_on_date'] and item['status'] in ['unconfirmed','mismatch']:
                unresolved.append({'id':'distribution:'+dp.id+':'+lid,'kind':'document_application','reason':item['status_label'],'owner':dp.definition['reviewer']})
    from . import ivd_shipping as shipping
    from .ivd_shipping_models import ShippingRequest
    for sr in s.scalars(select(ShippingRequest).where(ShippingRequest.product_id==a.product_id,ShippingRequest.market.in_(markets),ShippingRequest.lot_id.in_(selected_lots)).order_by(ShippingRequest.created_at)):
        sd=shipping.detail(s,sr);add('shipping_request',sr,sd,revision=sr.version,owner=sr.spec['requester'],occurred=sr.spec['scheduled_on'])
        for check in sd['verifications']:
            for doc in check['snapshot']['documents']:
                for proof in doc['evidence']:
                    if proof.get('record'):material_ids.add(proof['id'])
        if sr.state=='hold':unresolved.append({'id':sr.id,'kind':'shipping_request','reason':'출고 전 문서 검증 보류','owner':sr.spec['requester']})
    from . import ivd_holds as holds
    from .ivd_hold_models import QualityHold,StockPosition,StockMovement,QuarantineCount
    for qh in s.scalars(select(QualityHold).where(QualityHold.product_id==a.product_id,QualityHold.market.in_(markets),QualityHold.lot_id.in_(selected_lots)).order_by(QualityHold.created_at)):
        add('quality_hold',qh,holds.hold_dict(s,qh),owner=qh.requester,reason=qh.reason,decided=(qh.release_decision or {}).get('decided_at'))
        if qh.state in holds.ACTIVE:unresolved.append({'id':qh.id,'kind':'quality_hold','reason':'활성 품질 보류','owner':qh.requester})
    for pos in s.scalars(select(StockPosition).where(StockPosition.lot_id.in_(selected_lots)).order_by(StockPosition.id)):
        lot=ivd.get(s,Lot,pos.lot_id);add('stock_position',pos,{'id':pos.id,'inventory':holds.inventory(s,lot.id)},market=lot.market,revision=pos.version)
        for movement in s.scalars(select(StockMovement).where(StockMovement.position_id==pos.id).order_by(StockMovement.created_at)):
            add('stock_movement',movement,market=lot.market)
    audit_entries=entries(s,a.id)
    from . import ivd_partial_releases as partial
    from .ivd_partial_release_models import StorageUnit,UnitCorrection,ReleasedShipment
    for su in s.scalars(select(StorageUnit).join(StockPosition,StockPosition.id==StorageUnit.position_id).where(StockPosition.lot_id.in_(selected_lots)).order_by(StorageUnit.created_at)):
        market=ivd.get(s,Lot,ivd.get(s,StockPosition,su.position_id).lot_id).market
        add('storage_unit',su,partial.unit_dict(s,su),market=market)
        for cr in s.scalars(select(UnitCorrection).where(UnitCorrection.unit_id==su.id).order_by(UnitCorrection.version)):add('unit_correction',cr,partial.correction_dict(cr),market=market,revision=cr.version)
        for pr in partial.releases(s,su.id):
            add('partial_release',pr,partial.release_dict(s,pr),market=market,owner=pr.spec['requester'],decided=(pr.approval or {}).get('approved_at'))
            if pr.state=='needs_review':unresolved.append({'id':pr.id,'kind':'partial_release','reason':'부분 해제 잔량 재검토 필요','owner':pr.spec['requester']})
        for rs in s.scalars(select(ReleasedShipment).where(ReleasedShipment.unit_id==su.id)):add('released_shipment',rs,market=market)
    from . import ivd_dispositions as dispositions
    from .ivd_disposition_models import Disposition
    for dp in s.scalars(select(Disposition).join(StockPosition,StockPosition.id==Disposition.position_id).where(StockPosition.lot_id.in_(selected_lots)).order_by(Disposition.created_at)):
        lot=ivd.get(s,Lot,ivd.get(s,StockPosition,dp.position_id).lot_id)
        add('disposition',dp,dispositions.detail(s,dp),market=lot.market,owner=dp.spec['requester'],reason=dp.spec['reason'],decided=(dp.approval or {}).get('decided_at'))
    for e in audit_entries:
        if e['kind']=='supplement_link':package(e['package_id'])
    # Only materials reached through selected-market records are available for manual citation.
    for id in sorted(material_ids):
        ev=s.get(Evidence,id)
        if ev and ev.product_id==a.product_id:add('evidence',ev,ivd.evidence_dict(ev),revision=ev.revision)
    keys=set(nodes)
    assessments={}
    for e in audit_entries:
        if e['kind']=='assessment':assessments[e['target_key']]=e
    for key,e in assessments.items():
        if key in nodes:nodes[key].update(state=e['state'],state_label=STATES[e['state']],assessment=e)
    for kind in ['lot','document','capa','effectiveness','recall']:
        if not any(n['kind']==kind for n in nodes.values()):unresolved.append({'id':'gap:'+kind,'kind':kind,'reason':kind+' 연결 자료 없음','owner':a.owner})
    for market in markets:
        if not any(n['kind']=='market_reporting' and n['market']==market for n in nodes.values()):unresolved.append({'id':'gap:reporting:'+market,'kind':'market_reporting','market':market,'reason':'시장별 보고 검토 미연결','owner':a.owner})
    for u in unresolved:
        if u['id'] in assessments:u['assessment']=assessments[u['id']]
    unresolved=[u for u in unresolved if assessments.get(u['id'],{}).get('state')!='not_applicable']
    for e in audit_entries:
        if e['kind']=='question':
            answers=[x for x in audit_entries if x['kind']=='answer' and x['question_id']==e['id']]
            if not answers:unresolved.append({'id':e['id'],'kind':'question','reason':'감사 질문 답변 미등록','owner':e['owner'],'due_date':e['due_date']})
    for n in nodes.values():
        if n['state'] in ['missing','needs_check']:unresolved.append({'id':n['key'],'kind':n['kind'],'reason':n['assessment']['reason'],'owner':n['assessment']['reviewer']})
    timeline=sorted(nodes.values(),key=lambda n:(n['registered_at'] or '',n['kind'],n['id']))
    return {'audit_id':a.id,'scope':scope,'owner':a.owner,'created_at':a.created_at,'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,a.product_id).fictional else '내부 감사 검토용','timeline':timeline,'unresolved':unresolved,'audit_entries':audit_entries,'material_state_labels':STATES,'time_note':'occurred_at=원본 접수/발생 기준(미등록 시 null), registered_at=시스템 등록, decided_at=검토 기록 시각. 없는 시각은 추정하지 않음'}

@router.get('/audit-cases')
def list_cases():
    with Session() as s:return [row(a) for a in s.scalars(select(AuditCase).order_by(AuditCase.created_at.desc()))]
@router.get('/audit-cases/{id}')
def get_case(id:str):
    with Session() as s:
        a=ivd.get(s,AuditCase,id);d=trace(s,a);d['packages']=[{'id':p.id,'version':p.version,'created_at':p.created_at} for p in s.scalars(select(AuditPackage).where(AuditPackage.audit_id==id).order_by(AuditPackage.version))];return d

class Assessment(ivd.Actor):
    target_key:str
    state:Literal['linked','missing','needs_check','not_applicable']
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/audit-cases/{id}/assessments',status_code=201)
def assessment(id:str,body:Assessment):
    if not body.reason.strip():raise HTTPException(422,'검토 판단 사유 필수')
    with Session() as s:
        a=locked(s,id);d=trace(s,a)
        if body.target_key not in {n['key'] for n in d['timeline']}|{u['id'] for u in d['unresolved']}:raise HTTPException(422,'감사 범위에 없는 기록')
        e=add_entry(s,a,'assessment',body.model_dump());s.commit();return {'id':e.id}

class Question(ivd.Actor):
    text:str=Field(min_length=1,max_length=3000)
    owner:str=Field(min_length=1,max_length=100)
    due_date:date
class Answer(ivd.Actor):
    question_id:str
    text:str=Field(min_length=1,max_length=6000)
    record_keys:list[str]=Field(default_factory=list,max_length=100)
@router.post('/audit-cases/{id}/questions',status_code=201)
def question(id:str,body:Question):
    with Session() as s:
        a=locked(s,id);e=add_entry(s,a,'question',body.model_dump(mode='json'));s.commit();return {'id':e.id}
@router.post('/audit-cases/{id}/answers',status_code=201)
def answer(id:str,body:Answer):
    with Session() as s:
        a=locked(s,id);q=ivd.get(s,AuditEntry,body.question_id)
        if q.audit_id!=id or q.kind!='question':raise HTTPException(422,'다른 감사 질문')
        keys={n['key'] for n in trace(s,a)['timeline']}
        if not set(body.record_keys)<=keys:raise HTTPException(422,'제품·시장·로트 범위 밖 기록/증빙 인용 불가')
        e=add_entry(s,a,'answer',body.model_dump());s.commit();return {'id':e.id}

class SupplementInput(ivd.Actor):
    question_id:str
    package_id:str
    section:str
    reason:str=Field(min_length=1,max_length=3000)
    owner:str=Field(min_length=1,max_length=100)
    due_date:date
@router.post('/audit-cases/{id}/supplements',status_code=201)
def supplement(id:str,body:SupplementInput):
    with Session() as s:
        a=locked(s,id);q=ivd.get(s,AuditEntry,body.question_id);p=ivd.get(s,Package,body.package_id)
        if q.audit_id!=id or q.kind!='question':raise HTTPException(422,'다른 감사 질문')
        if p.product_id!=a.product_id or p.market not in a.scope['markets']:raise HTTPException(422,'다른 제품·시장 보완 패키지')
        allowed={n['id'] for n in trace(s,a)['timeline'] if n['kind']=='document_package'}
        # New package must descend from a connected package, preserving lot provenance.
        cursor=p;seen=set()
        while cursor.id not in allowed:
            if cursor.id in seen or not cursor.parent_id:raise HTTPException(422,'감사 로트/사건에 연결되지 않은 패키지')
            seen.add(cursor.id);cursor=ivd.get(s,Package,cursor.parent_id)
        ivd.editable(s,p.id)
        if body.section not in ivd.SECTIONS:raise HTTPException(422,'문서 섹션 없음')
        rid=ivd.uid();r=Supplement(id=rid,origin_id=rid,package_id=p.id,section=body.section,reason=body.reason,owner=body.owner,due_date=body.due_date.isoformat());s.add(r);ivd.event(s,p,body.reviewer,'supplement_requested',{'request_id':rid,'audit_id':id,'question_id':q.id,'reason':body.reason});e=add_entry(s,a,'supplement_link',{'question_id':q.id,'request_id':rid,'package_id':p.id,'reviewer':body.reviewer,'reason':body.reason,'owner':body.owner,'due_date':body.due_date.isoformat()});s.commit();return {'id':rid,'audit_entry_id':e.id,'status':'requested'}

class Freeze(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/audit-cases/{id}/freeze',status_code=201)
def freeze(id:str,body:Freeze,idempotency_key:str=Header(min_length=1,max_length=200)):
    if not body.reason.strip():raise HTTPException(422,'동결 검토 사유 필수')
    digest=fingerprint(body.model_dump())
    with Session() as s:
        a=locked(s,id);old=s.scalar(select(AuditPackage).where(AuditPackage.audit_id==id,AuditPackage.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'같은 멱등 키의 다른 요청')
            return {'id':old.id,'version':old.version,'reused':True}
        version=(s.scalar(select(func.max(AuditPackage.version)).where(AuditPackage.audit_id==id)) or 0)+1
        pid=ivd.uid();snapshot=trace(s,a);snapshot.update(package_id=pid,version=version,frozen_at=ivd.now(),frozen_by=body.reviewer,freeze_reason=body.reason,export_schema_version=3)
        p=AuditPackage(id=pid,audit_id=id,version=version,request_key=idempotency_key,request_hash=digest,snapshot=snapshot,created_at=ivd.now());s.add(p);s.commit();return {'id':pid,'version':version,'reused':False}
@router.get('/audit-packages/{id}')
def package_detail(id:str):
    with Session() as s:
        p=ivd.get(s,AuditPackage,id);return {'id':p.id,'version':p.version,'snapshot':p.snapshot}
@router.get('/audit-packages/{id}/zip')
def download(id:str):
    with Session() as s:
        p=ivd.get(s,AuditPackage,id);data,_=bundle(p.snapshot);return Response(data,media_type='application/zip',headers={'Content-Disposition':f'attachment; filename="audit-{p.id}-v{p.version}.zip"'})
@router.post('/audit-packages/{id}/check')
async def check(id:str,file:UploadFile=File(...)):
    data=await file.read(MAX_BYTES+1)
    with Session() as s:
        p=ivd.get(s,AuditPackage,id);_,expected=bundle(p.snapshot);return verify(data,expected)
@router.get('/audit-packages/{id}/compare/{other_id}')
def compare(id:str,other_id:str):
    with Session() as s:
        a=ivd.get(s,AuditPackage,id);b=ivd.get(s,AuditPackage,other_id)
        if a.audit_id!=b.audit_id:raise HTTPException(422,'같은 감사 범위의 버전만 비교할 수 있습니다')
        old={x['key']:x for x in a.snapshot['timeline']};new={x['key']:x for x in b.snapshot['timeline']}
        return {'before_id':a.id,'after_id':b.id,'added':sorted(new.keys()-old.keys()),'removed':sorted(old.keys()-new.keys()),'changed':[k for k in sorted(new.keys()&old.keys()) if new[k]!=old[k]],'unresolved_before':a.snapshot['unresolved'],'unresolved_after':b.snapshot['unresolved'],'audit_entries_changed':a.snapshot['audit_entries']!=b.snapshot['audit_entries']}
