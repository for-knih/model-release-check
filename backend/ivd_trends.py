"""Deterministic internal quality signals. No automatic legal-reporting decision."""
import json,html
from datetime import date
from typing import Literal
from pydantic import Field,model_validator
from fastapi import APIRouter,HTTPException
from fastapi.responses import Response
from sqlalchemy import select,func,update
from sqlalchemy.exc import IntegrityError
from .db import Session
from . import ivd,ivd_pms as pms
from .specs import fingerprint
from .ivd_models import Product
from .ivd_pms_models import Lot,Complaint,ComplaintEvent,Capa,ComplaintCapa
from .ivd_recall_models import Shipment,ShipmentRevision,Recall
from .ivd_trend_models import TrendRule,QualitySignal,SignalReview,TrendReport

router=APIRouter(prefix='/ivd',tags=['IVD 불만 추세·품질 신호'])
class Query(ivd.Strict):
    product_id:str
    market:Literal['KR','EU']
    lot_ids:list[str]=Field(default_factory=list,max_length=200)
    problem_type:Literal['outdated_ifu','missing_lot_label','other']
    complaint_start:date
    complaint_end:date
    shipment_start:date
    shipment_end:date
    min_shipments:int=Field(default=100,ge=1)
    min_incidents:int=Field(default=2,ge=1)
    @model_validator(mode='after')
    def periods(self):
        if not self.complaint_start<=self.complaint_end<=pms.today():raise ValueError('불만 관찰 기간은 오늘까지 순서대로 지정하세요')
        if not self.shipment_start<=self.shipment_end<=self.complaint_end:raise ValueError('출고 기간은 불만 관찰 종료일 이전까지 지정하세요')
        return self

def aggregate(s,q):
    product=ivd.get(s,Product,q.product_id)
    lots=s.scalars(select(Lot).where(Lot.product_id==product.id,Lot.market==q.market).order_by(Lot.id)).all()
    byid={l.id:l for l in lots}
    if q.lot_ids and not set(q.lot_ids)<=set(byid):raise HTTPException(422,'집계 제품·시장과 다른 로트가 포함됐습니다')
    ids=sorted(set(q.lot_ids) if q.lot_ids else byid)
    records=s.scalars(select(Complaint).where(Complaint.product_id==product.id,Complaint.market==q.market,Complaint.problem_type==q.problem_type,Complaint.received_on>=q.complaint_start.isoformat(),Complaint.received_on<=q.complaint_end.isoformat()).order_by(Complaint.id)).all()
    records=[c for c in records if c.lot_id is None or c.lot_id in ids]
    events=s.scalars(select(ComplaintEvent).where(ComplaintEvent.complaint_id.in_([c.id for c in records]),ComplaintEvent.action.in_(['received','lot_confirmed','duplicate_confirmed','duplicate_reset'])).order_by(ComplaintEvent.id)).all()
    eventmap={}
    for e in events:eventmap.setdefault(e.complaint_id,[]).append({'id':e.id,'actor':e.actor,'action':e.action,'payload':e.payload,'created_at':e.created_at})
    known=[c for c in records if c.lot_id];unknown=[c for c in records if not c.lot_id]
    def is_duplicate(c):return bool(c.duplicate_of and any(e['action']=='duplicate_confirmed' for e in eventmap.get(c.id,[])))
    cases=[c for c in known if not is_duplicate(c)]
    shipping=s.scalars(select(Shipment).where(Shipment.product_id==product.id,Shipment.market==q.market,Shipment.lot_id.in_(ids),Shipment.shipped_on>=q.shipment_start.isoformat(),Shipment.shipped_on<=q.shipment_end.isoformat()).order_by(Shipment.id)).all()
    sources=[]
    for x in shipping:
        rev=s.scalar(select(ShipmentRevision).where(ShipmentRevision.shipment_id==x.id,ShipmentRevision.version==x.revision))
        sources.append({'id':x.id,'revision_id':rev.id,'version':x.revision,'lot_id':x.lot_id,'quantity':x.quantity,'shipped_on':x.shipped_on,'slip_no':x.slip_no,'line_no':x.line_no,'customer':x.customer,'record':rev.snapshot})
    missing=[id for id in ids if not any(x.lot_id==id for x in shipping)];qty=sum(x.quantity for x in shipping) if shipping else None
    rate=None if missing or not qty else len(cases)/qty*1000
    held=[]
    if not ids:held.append('대상 로트 없음')
    if missing:held.append('출고 수량 누락 로트: '+','.join(missing))
    if not qty:held.append('출고 수량 누락 또는 0: 비율 산출 불가')
    if qty is not None and qty<q.min_shipments:held.append(f'최소 출고 수량 {q.min_shipments}개 미만 (관측 {qty})')
    if len(cases)<q.min_incidents:held.append(f'최소 사건 수 {q.min_incidents}건 미만 (관측 {len(cases)})')
    exclusions=[{'complaint_id':c.id,'reason':'로트 미확인: 로트 기준 분자·비율에서 제외'} for c in unknown]+[{'complaint_id':c.id,'reason':'검토자가 동일 사건으로 확정: 대표 건 '+c.duplicate_of} for c in known if is_duplicate(c)]
    grouped=[]
    for id in ids:
        cs=[c for c in known if c.lot_id==id];inc=[c for c in cases if c.lot_id==id];ss=[x for x in shipping if x.lot_id==id];n=sum(x.quantity for x in ss) if ss else None
        grouped.append({'lot_id':id,'lot_number':byid[id].number,'raw_receipts':len(cs),'incidents':len(inc),'shipment_quantity':n,'rate_per_1000':len(inc)/n*1000 if n else None,'complaint_ids':[c.id for c in cs]})
    spec=q.model_dump(mode='json');spec['lot_ids']=ids
    return {'watermark':'가상 제품 · 검토용 예시' if product.fictional else '내부 검토용','query':spec,'raw_receipts':len(records),'known_lot_receipts':len(known),'unconfirmed_lot_receipts':len(unknown),'all_incident_count':len(cases)+len(unknown),'incident_count':len(cases),'shipment_quantity':qty,'missing_lot_ids':missing,'rate_per_1000':rate,'rate_label':'산출 불가' if rate is None else f'{rate:.3f}건/1,000개','judgment':'판정 보류' if held else '내부 규칙 평가 가능','hold_reasons':held,'exclusions':exclusions,'groups':grouped,'incident_lot_count':len({c.lot_id for c in cases}),'incident_ids':[c.id for c in cases],
        'complaints':[{'id':c.id,'received_on':c.received_on,'lot_id':c.lot_id,'text':c.description,'problem_type':c.problem_type,'duplicate_of':c.duplicate_of,'duplicate_review_confirmed':is_duplicate(c),'evidence_ids':c.evidence_ids,'aggregation_history':eventmap.get(c.id,[])} for c in records],
        'shipments':sources,'lots':[{'id':id,'number':byid[id].number,'product_revision_id':byid[id].product_revision_id,'package_id':byid[id].package_id} for id in ids]}

@router.post('/trends/aggregate')
def get_aggregate(body:Query):
    with Session() as s:return aggregate(s,body)
class Compare(ivd.Strict):first:Query;second:Query
@router.post('/trends/compare')
def compare(body:Compare):
    with Session() as s:
        a,b=aggregate(s,body.first),aggregate(s,body.second)
        keys=['product_id','market','lot_ids','problem_type','min_shipments','min_incidents']
        compatible=all(a['query'][k]==b['query'][k] for k in keys)
        reasons=[]
        if not compatible:reasons.append('제품·시장·로트 집합·유형·표본 기준이 달라 직접 비교 제한')
        if a['hold_reasons'] or b['hold_reasons']:reasons.append('한 기간 이상의 표본 또는 분모 기준 미달: 판정 보류')
        return {'first':a,'second':b,'direct_comparison_allowed':not reasons,'reasons':reasons,'rate_delta':None if reasons else b['rate_per_1000']-a['rate_per_1000']}

class RuleInput(ivd.Strict):
    code:str=Field(pattern=r'^[A-Z0-9-]{1,80}$')
    version:int=Field(ge=1)
    title:str=Field(min_length=1,max_length=200)
    kind:Literal['rate','multi_lot']
    threshold:float=Field(gt=0,allow_inf_nan=False)
    min_shipments:int=Field(ge=1)
    min_incidents:int=Field(ge=1)
    effective_from:date
    effective_until:date
    @model_validator(mode='after')
    def valid(self):
        if self.effective_from>self.effective_until:raise ValueError('규칙 적용 기간 오류')
        if self.kind=='multi_lot' and (self.threshold<2 or not self.threshold.is_integer()):raise ValueError('반복 로트 기준은 2 이상의 정수')
        return self
def rule_dict(r):return {'id':r.id,**r.definition}
@router.post('/trend-rules',status_code=201)
def register_rule(body:RuleInput):
    with Session() as s:
        d=body.model_dump(mode='json');old=s.scalar(select(TrendRule).where(TrendRule.code==body.code,TrendRule.version==body.version))
        if old:
            if old.definition!=d:raise HTTPException(409,'규칙 버전은 불변입니다. 새 버전으로 등록하세요')
            return rule_dict(old)
        r=TrendRule(id=ivd.uid(),code=body.code,version=body.version,definition=d);s.add(r)
        try:s.commit()
        except IntegrityError:raise HTTPException(409,'동시 규칙 버전 등록 충돌')
        return rule_dict(r)
@router.post('/trend-rules/sample')
def sample_rules():
    return [register_rule(RuleInput(code=code,version=1,title=title,kind=kind,threshold=value,min_shipments=100,min_incidents=2,effective_from=date(2000,1,1),effective_until=date(2100,12,31))) for code,title,kind,value in [('TREND-RATE-001','내부 검토: 출고 1,000개당 사건 비율','rate',5),('TREND-LOTS-001','내부 검토: 같은 유형의 다중 로트 반복','multi_lot',2)]]
@router.get('/trend-rules')
def list_rules():
    with Session() as s:return [rule_dict(r) for r in s.scalars(select(TrendRule).order_by(TrendRule.code,TrendRule.version))]
class Detection(ivd.Strict):
    query:Query
    rule_ids:list[str]=Field(min_length=1,max_length=20)
def detect(s,body):
    agg=aggregate(s,body.query);evaluations=[];signals=[]
    for id in sorted(set(body.rule_ids)):
        rule=ivd.get(s,TrendRule,id);d=rule.definition;held=list(agg['hold_reasons']);n=agg['shipment_quantity']
        if not d['effective_from']<=agg['query']['complaint_start']<=agg['query']['complaint_end']<=d['effective_until']:held.append('규칙 적용 기간 밖의 관찰 기간')
        if n is None or n<d['min_shipments']:held.append(f"규칙 최소 출고 {d['min_shipments']}개 미달")
        if agg['incident_count']<d['min_incidents']:held.append(f"규칙 최소 사건 {d['min_incidents']}건 미달")
        observed=agg['rate_per_1000'] if d['kind']=='rate' else agg['incident_lot_count'];triggered=not held and observed is not None and observed>=d['threshold']
        ev={'rule':rule_dict(rule),'status':'held' if held else ('detected' if triggered else 'not_detected'),'observed':observed,'threshold':d['threshold'],'hold_reasons':list(dict.fromkeys(held)),'incident_ids':agg['incident_ids']};evaluations.append(ev)
        if triggered:
            sig=fingerprint({'rule':rule_dict(rule),'aggregation':agg});old=s.scalar(select(QualitySignal).where(QualitySignal.signature==sig))
            if not old:
                old=QualitySignal(id=ivd.uid(),rule_id=rule.id,product_id=body.query.product_id,market=body.query.market,signature=sig,snapshot={'automatic_detection':ev,'aggregation':agg,'legal_reporting':'자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조'},status='pending',created_at=ivd.now());s.add(old);s.flush()
            signals.append(signal_dict(s,old))
    return {'aggregation':agg,'rule_evaluations':evaluations,'signals':signals}
@router.post('/trends/detect')
def run_detection(body:Detection):
    with Session() as s:
        try:d=detect(s,body);s.commit();return d
        except IntegrityError:s.rollback()
    # Unique signature arbitrates a simultaneous identical detection.
    with Session() as s:
        try:d=detect(s,body);s.commit();return d
        except IntegrityError:raise HTTPException(409,'동시 신호 탐지 충돌. 동일 요청으로 재조회하세요')
def signal_dict(s,x):return {'id':x.id,'rule_id':x.rule_id,'product_id':x.product_id,'market':x.market,'status':x.status,'snapshot':x.snapshot,'review':x.review,'created_at':x.created_at,'history':[r.decision for r in s.scalars(select(SignalReview).where(SignalReview.signal_id==x.id).order_by(SignalReview.id))]}
@router.get('/quality-signals')
def list_signals(product_id:str|None=None,market:str|None=None):
    with Session() as s:
        q=select(QualitySignal)
        if product_id:q=q.where(QualitySignal.product_id==product_id)
        if market:q=q.where(QualitySignal.market==market)
        return [signal_dict(s,x) for x in s.scalars(q.order_by(QualitySignal.created_at))]
@router.get('/quality-signals/{signal_id}')
def get_signal(signal_id:str):
    with Session() as s:return signal_dict(s,ivd.get(s,QualitySignal,signal_id))
class SignalDecision(ivd.Actor):
    status:Literal['investigating','action_linked','closed']
    reason:str=Field(min_length=1,max_length=4000)
    complaint_id:str|None=None
    capa_id:str|None=None
    recall_id:str|None=None
@router.post('/quality-signals/{signal_id}/reviews')
def review_signal(signal_id:str,body:SignalDecision):
    with Session() as s:
        x=s.get(QualitySignal,signal_id,with_for_update=True)
        if not x:raise HTTPException(404,'품질 신호 없음')
        allowed={'pending':{'investigating'},'investigating':{'investigating','action_linked','closed'},'action_linked':set(),'closed':set()}
        if body.status not in allowed[x.status]:raise HTTPException(409,'검토 대기 → 조사 중 → 조치 연결 또는 종결 순서로 기록하세요')
        if body.status=='action_linked' and not any([body.complaint_id,body.capa_id,body.recall_id]):raise HTTPException(422,'불만 조사·CAPA·회수 중 조치 근거를 연결하세요')
        links={}
        for cls,id in [(Complaint,body.complaint_id),(Capa,body.capa_id),(Recall,body.recall_id)]:
            if not id:continue
            target=ivd.get(s,cls,id)
            market_ok=(target.market==x.market) if cls!=Recall else x.market in {ivd.get(s,Lot,l).market for l in target.lot_ids}
            if target.product_id!=x.product_id or not market_ok:raise HTTPException(422,'다른 제품·시장의 조치 연결 거부')
            if cls==Complaint and id not in x.snapshot['aggregation']['incident_ids']:raise HTTPException(422,'신호 근거 사건의 불만 조사를 연결하세요')
            if cls==Capa:links['capa']={'id':id,'complaint_ids':list(s.scalars(select(ComplaintCapa.complaint_id).where(ComplaintCapa.capa_id==id)))}
            elif cls==Recall:links['recall']={'id':id,'version':target.latest_version}
        record={**body.model_dump(),'links':links,'decided_at':ivd.now()};expected=x.status
        if not s.execute(update(QualitySignal).where(QualitySignal.id==x.id,QualitySignal.status==expected).values(status=body.status,review=record)).rowcount:raise HTTPException(409,'신호 검토 상태 충돌')
        s.add(SignalReview(signal_id=x.id,decision=record,created_at=ivd.now()));s.commit();s.refresh(x);return signal_dict(s,x)

class DuplicateReset(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/complaints/{complaint_id}/duplicate-reset')
def reset_duplicate(complaint_id:str,body:DuplicateReset):
    with Session() as s:
        c=ivd.get(s,Complaint,complaint_id);old=c.duplicate_of
        if old is None:return pms.complaint_detail(s,c)
        c.duplicate_of=None;pms.complaint_event(s,c,body.reviewer,'duplicate_reset',{'previous_representative_id':old,**body.model_dump()});s.commit();return pms.complaint_detail(s,c)

class ReportInput(Detection):reviewer:str=Field(min_length=1,max_length=100);reason:str=Field(min_length=1,max_length=3000)
def markdown(d):
    a=d['aggregation'];safe=lambda v:html.escape(str(v)).replace('|','&#124;').replace('\n',' ')
    lines=['# IVD 불만 추세·품질 신호 기간 보고서',a['watermark'],f"보고서 {d['id']} / v{d['version']} / 확정 검토자 {safe(d['reviewer'])}",f"제품 {a['query']['product_id']} / 시장 {a['query']['market']} / 유형 {a['query']['problem_type']}",f"불만 관찰 {a['query']['complaint_start']} ~ {a['query']['complaint_end']}",f"출고 기간 {a['query']['shipment_start']} ~ {a['query']['shipment_end']}",f"접수 {a['raw_receipts']} / 전체 사건 {a['all_incident_count']} / 비율 분자 사건 {a['incident_count']} / 로트 미확인 {a['unconfirmed_lot_receipts']}",f"분모 출고 {a['shipment_quantity']} / 출고 1,000개당 {a['rate_label']} / {a['judgment']}",'- 보류 사유: '+safe(a['hold_reasons']),'- 확정 사유: '+safe(d['reason']),'','## 로트별 추적','| 로트 | 접수 | 사건 | 출고 | 1,000개당 |','|---|---:|---:|---:|---:|']
    for g in a['groups']:lines.append('| '+' | '.join(safe(g[k]) for k in ['lot_number','raw_receipts','incidents','shipment_quantity','rate_per_1000'])+' |')
    for key in ['rule_evaluations','signals','aggregation']:
        lines+=['',f'## {key}','```json',json.dumps(d[key],ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```']
    return '\n'.join(lines)+'\n'
@router.post('/trend-reports',status_code=201)
def confirm_report(body:ReportInput):
    with Session() as s:
        try:
            d=detect(s,body);family=fingerprint({k:v for k,v in d['aggregation']['query'].items() if k not in ['min_shipments','min_incidents']});version=(s.scalar(select(func.max(TrendReport.version)).where(TrendReport.family_key==family)) or 0)+1
            id=ivd.uid();d.update({'id':id,'version':version,'reviewer':body.reviewer,'reason':body.reason,'confirmed_at':ivd.now()});r=TrendReport(id=id,family_key=family,version=version,snapshot=d,markdown=markdown(d),created_at=ivd.now());s.add(r);s.commit();return {'id':id,'version':version,'json_url':f'/ivd/trend-reports/{id}?format=json','markdown_url':f'/ivd/trend-reports/{id}?format=markdown'}
        except IntegrityError:raise HTTPException(409,'동시 보고서 확정 충돌. 다시 확정하세요')
@router.get('/trend-reports/{report_id}')
def download_report(report_id:str,format:Literal['json','markdown']='json'):
    with Session() as s:
        r=ivd.get(s,TrendReport,report_id);return Response(r.markdown if format=='markdown' else json.dumps(r.snapshot,ensure_ascii=False,indent=2),media_type='text/markdown' if format=='markdown' else 'application/json',headers={'Content-Disposition':f'attachment; filename="ivd-trend-{r.id}.{ "md" if format=="markdown" else "json" }"'})

@router.get('/trend-reports')
def list_reports(product_id:str|None=None,market:str|None=None):
    with Session() as s:
        rows=[]
        for r in s.scalars(select(TrendReport).order_by(TrendReport.created_at.desc())):
            q=r.snapshot['aggregation']['query']
            if product_id and q['product_id']!=product_id:continue
            if market and q['market']!=market:continue
            rows.append({'id':r.id,'version':r.version,'query':q,'reviewer':r.snapshot['reviewer'],'created_at':r.created_at,'json_url':f'/ivd/trend-reports/{r.id}?format=json','markdown_url':f'/ivd/trend-reports/{r.id}?format=markdown'})
        return rows
