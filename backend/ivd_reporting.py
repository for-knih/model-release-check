"""Human market-reporting review and local submission history; no authority transport."""
import copy,json,html
from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo,ZoneInfoNotFoundError
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from fastapi.responses import Response
from pydantic import Field,field_validator,model_validator
from sqlalchemy import select,update,func
from sqlalchemy.exc import IntegrityError
from .db import Session
from . import ivd,ivd_pms as pms,ivd_recall as recall,ivd_trends as trends
from .specs import fingerprint
from .ivd_models import Product,Evidence
from .ivd_pms_models import Complaint,Capa,Lot
from .ivd_recall_models import Recall
from .ivd_trend_models import QualitySignal
from .ivd_reporting_models import ReportingBasis,HolidayCalendar,ReportingRule,ReportingCase,ReportingDecision,ReportingDeadline,InternalReport,ReportingSubmission,ReportingAlert,ReportingEvent

router=APIRouter(prefix='/ivd',tags=['IVD 시장별 보고 검토·기한'])
DECISIONS={'needs_review':'검토 필요','required':'보고 필요','not_required':'보고 불필요'}
REPORT_STATES={'draft':'초안','internally_reviewed':'내부 검토','mock_submitted':'모의 제출 기록','submitted':'제출 기록'}
def clock():return datetime.now(timezone.utc)
def aware(v):
    if v is not None and (v.tzinfo is None or v.utcoffset() is None):raise ValueError('일시는 시간대 오프셋이 필요합니다')
    return v
def iso(v):return v.astimezone(timezone.utc).isoformat() if v else None
def tz_valid(v):
    try:ZoneInfo(v)
    except (ZoneInfoNotFoundError,ValueError):raise ValueError('유효한 IANA 시간대가 필요합니다')
    return v
def event(s,c,actor,action,record):s.add(ReportingEvent(case_id=c.id,actor=actor,action=action,snapshot=record,created_at=ivd.now()))
def lock(s,id):
    if not s.execute(update(ReportingCase).where(ReportingCase.id==id).values(epoch=ReportingCase.epoch+1)).rowcount:raise HTTPException(404,'시장 보고 검토 건 없음')
    return s.get(ReportingCase,id,populate_existing=True)
def latest(s,cls,id,phase=None):
    q=select(cls).where(cls.case_id==id)
    if phase:q=q.where(cls.phase==phase)
    return s.scalar(q.order_by(cls.version.desc()).limit(1))
def version(s,cls,id):return (s.scalar(select(func.max(cls.version)).where(cls.case_id==id)) or 0)+1
def source(s,kind,id):
    cls={'complaint':Complaint,'signal':QualitySignal,'recall':Recall}[kind];obj=ivd.get(s,cls,id)
    if kind=='complaint':detail=pms.complaint_detail(s,obj)
    elif kind=='signal':detail=trends.signal_dict(s,obj)
    else:detail=recall.detail(s,obj)
    return obj,detail
def check_fictional(s,c,snapshot):
    if snapshot['definition']['fictional'] and not ivd.get(s,Product,c.product_id).fictional:raise HTTPException(422,'가상 내부 근거·규칙은 가상 제품에만 적용할 수 있습니다')

class BasisInput(ivd.Actor):
    code:str=Field(pattern=r'^[A-Z0-9-]{1,80}$')
    version:int=Field(ge=1)
    market:Literal['KR','EU']
    source_id:str
    clause_or_page:str=Field(min_length=1,max_length=2000)
    application_reason:str=Field(min_length=1,max_length=3000)
    checked_on:date
    reporting_scope_verified:bool=False
    fictional:bool=True
class CalendarInput(ivd.Actor):
    code:str=Field(pattern=r'^[A-Z0-9-]{1,80}$')
    version:int=Field(ge=1)
    market:Literal['KR','EU']
    timezone:str
    coverage_from:date
    coverage_until:date
    holidays:list[date]=Field(default_factory=list,max_length=2000)
    reason:str=Field(min_length=1,max_length=3000)
    fictional:bool=True
    _tz=field_validator('timezone')(tz_valid)
    @model_validator(mode='after')
    def valid(self):
        if self.coverage_from>self.coverage_until or any(not self.coverage_from<=d<=self.coverage_until for d in self.holidays):raise ValueError('휴일 달력 적용 범위 오류')
        if len(self.holidays)!=len(set(self.holidays)):raise ValueError('휴일 중복')
        return self
class RuleInput(ivd.Actor):
    code:str=Field(pattern=r'^[A-Z0-9-]{1,80}$')
    version:int=Field(ge=1)
    market:Literal['KR','EU']
    basis_id:str
    effective_from:date
    effective_until:date
    anchor:Literal['received','awareness','selected']
    period_days:int=Field(ge=1,le=3650)
    day_kind:Literal['calendar','business']
    timezone:str
    calendar_id:str|None=None
    approval_reason:str=Field(min_length=1,max_length=3000)
    fictional:bool=True
    _tz=field_validator('timezone')(tz_valid)
    @model_validator(mode='after')
    def valid(self):
        if self.effective_from>self.effective_until:raise ValueError('규칙 적용 기간 오류')
        if self.day_kind=='business' and not self.calendar_id:raise ValueError('영업일 규칙은 휴일 달력 버전 필수')
        if self.day_kind=='calendar' and self.calendar_id:raise ValueError('달력일 규칙에는 휴일 달력을 적용하지 않습니다')
        return self
def versioned(s,cls,body,extra):
    d=body.model_dump(mode='json');old=s.scalar(select(cls).where(cls.code==body.code,cls.version==body.version))
    if old:
        if old.snapshot['definition']!=d:raise HTTPException(409,'기존 버전은 변경할 수 없습니다. 새 버전으로 등록하세요')
        return {'id':old.id,**old.snapshot}
    kw={}
    if cls==ReportingRule:kw={'basis_id':body.basis_id,'calendar_id':body.calendar_id}
    row=cls(id=ivd.uid(),code=body.code,version=body.version,market=body.market,snapshot={'definition':d,**extra,'registered_at':ivd.now()},**kw);s.add(row)
    try:s.commit()
    except IntegrityError:raise HTTPException(409,'동일 버전 동시 등록 충돌')
    return {'id':row.id,**row.snapshot}
@router.post('/reporting-bases',status_code=201)
def register_basis(body:BasisInput):
    if body.checked_on>pms.today():raise HTTPException(422,'근거 확인일은 현재까지의 기록만 등록하세요')
    with Session() as s:
        src=ivd.registry()['sources'].get(body.source_id)
        if not src or src['market']!=body.market:raise HTTPException(422,'공식 근거의 시장·문서 ID 불일치')
        if not body.fictional and (src['verification']!='verified' or not body.reporting_scope_verified):raise HTTPException(409,'미확인 공식 근거 또는 보고 조항 검토 미확정. 실제 판단 근거로 확정할 수 없습니다')
        return versioned(s,ReportingBasis,body,{'source':copy.deepcopy(src),'label':'가상 내부 근거 · 실제 규제 판단 아님' if body.fictional else '검토자가 보고 적용 범위를 확인한 근거'})
@router.post('/reporting-calendars',status_code=201)
def register_calendar(body:CalendarInput):
    with Session() as s:return versioned(s,HolidayCalendar,body,{'label':'가상 휴일 달력' if body.fictional else '검토자 등록 달력'})
@router.post('/reporting-rules',status_code=201)
def register_rule(body:RuleInput):
    with Session() as s:
        basis=ivd.get(s,ReportingBasis,body.basis_id);calendar=ivd.get(s,HolidayCalendar,body.calendar_id) if body.calendar_id else None
        if basis.market!=body.market or (not body.fictional and basis.snapshot['definition']['fictional']):raise HTTPException(422,'규칙의 시장·실제/가상 근거 불일치')
        if calendar and (calendar.market!=body.market or calendar.snapshot['definition']['timezone']!=body.timezone or (not body.fictional and calendar.snapshot['definition']['fictional'])):raise HTTPException(422,'휴일 달력의 시장·시간대·실제/가상 구분 불일치')
        return versioned(s,ReportingRule,body,{'basis':{'id':basis.id,**basis.snapshot},'calendar':{'id':calendar.id,**calendar.snapshot} if calendar else None,'label':'가상 내부 규칙' if body.fictional else '검토자가 승인한 규칙'})
@router.get('/reporting-config')
def config(market:Literal['KR','EU']|None=None):
    with Session() as s:
        def items(cls):
            q=select(cls)
            if market:q=q.where(cls.market==market)
            return [{'id':x.id,**x.snapshot} for x in s.scalars(q.order_by(cls.code,cls.version))]
        return {'bases':items(ReportingBasis),'calendars':items(HolidayCalendar),'rules':items(ReportingRule)}

@router.post('/reporting-config/sample')
def sample_config():
    result=[]
    for market in ['KR','EU']:
        b=register_basis(BasisInput(reviewer='가상 근거 검토자',code='DEMO-REPORT-BASIS-'+market,version=1,market=market,source_id='KR-MFDS' if market=='KR' else 'EU-IVDR',clause_or_page='가상 내부 검토 기준 §1 (실제 보고 조항 확정 아님)',application_reason='합성 제품·사건의 작업 흐름 시연',checked_on=date(2026,11,25),fictional=True))
        cal=None
        if market=='KR':cal=register_calendar(CalendarInput(reviewer='가상 달력 검토자',code='DEMO-REPORT-HOLIDAY-KR',version=1,market='KR',timezone='Asia/Seoul',coverage_from=date(2020,1,1),coverage_until=date(2035,12,31),holidays=[date(2026,11,23)],reason='2026-11-23은 영업일 경계 시연을 위한 가상 휴일',fictional=True))
        r=register_rule(RuleInput(reviewer='가상 규칙 승인자',code='DEMO-REPORT-RULE-'+market,version=1,market=market,basis_id=b['id'],effective_from=date(2020,1,1),effective_until=date(2035,12,31),anchor='awareness',period_days=2 if market=='KR' else 3,day_kind='business' if market=='KR' else 'calendar',timezone='Asia/Seoul' if market=='KR' else 'Europe/Brussels',calendar_id=cal['id'] if cal else None,approval_reason='가상 내부 규칙 승인: 실제 법정 기한 아님',fictional=True));result.append({'market':market,'basis':b,'calendar':cal,'rule':r})
    return result

class CaseInput(ivd.Actor):
    source_kind:Literal['complaint','signal','recall']
    source_id:str
    market:Literal['KR','EU']
    owner:str=Field(min_length=1,max_length=100)
    received_on:date
    awareness_at:datetime|None=None
    _aware=field_validator('awareness_at')(aware)
@router.post('/reporting-cases',status_code=201)
def create_case(body:CaseInput):
    if body.received_on>pms.today() or (body.awareness_at and body.awareness_at>clock()):raise HTTPException(422,'접수일·인지 일시는 실제 기록 가능한 현재까지입니다')
    with Session() as s:
        from . import qms_software,ivd_impact_reviews
        ivd_impact_reviews.guard(s)
        obj,snap=source(s,body.source_kind,body.source_id)
        old=s.scalar(select(ReportingCase).where(ReportingCase.source_kind==body.source_kind,ReportingCase.source_id==body.source_id,ReportingCase.market==body.market))
        if old:return case_detail(s,old)
        c=ReportingCase(id=ivd.uid(),product_id=obj.product_id,source_kind=body.source_kind,source_id=body.source_id,source_snapshot=snap,market=body.market,owner=body.owner,received_on=body.received_on.isoformat(),awareness_at=iso(body.awareness_at),decision='needs_review',evidence_ids=[],created_at=ivd.now());s.add(c);s.flush();event(s,c,body.reviewer,'review_referred',body.model_dump(mode='json'))
        if qms_software.deployed(s,c):qms_software.apply_to_case(s,c,body.reviewer,'QA 승인된 소프트웨어 규칙의 신규 건 적용')
        s.commit();return case_detail(s,c)
class CaseFacts(ivd.Actor):
    reason:str=Field(min_length=1,max_length=3000)
    received_on:date|None=None
    awareness_at:datetime|None=None
    owner:str|None=Field(default=None,min_length=1,max_length=100)
    evidence_ids:list[str]=Field(default_factory=list,max_length=50)
    _aware=field_validator('awareness_at')(aware)
@router.post('/reporting-cases/{case_id}/facts')
def update_facts(case_id:str,body:CaseFacts):
    with Session() as s:
        c=lock(s,case_id);before={'received_on':c.received_on,'awareness_at':c.awareness_at,'owner':c.owner,'evidence_ids':c.evidence_ids}
        if body.received_on:
            if body.received_on>pms.today():raise HTTPException(422,'미래 접수일 거부')
            c.received_on=body.received_on.isoformat()
        if 'awareness_at' in body.model_fields_set:
            if body.awareness_at and body.awareness_at>clock():raise HTTPException(422,'미래 인지일시 거부')
            c.awareness_at=iso(body.awareness_at)
        if body.owner:c.owner=body.owner
        pms.check_evidence(s,c.product_id,body.evidence_ids);c.evidence_ids=sorted(set(c.evidence_ids)|set(body.evidence_ids));event(s,c,body.reviewer,'facts_corrected',{'before':before,'record':body.model_dump(mode='json')});s.commit();return case_detail(s,c)
class DecisionInput(ivd.Actor):
    decision:Literal['needs_review','required','not_required']
    basis_id:str|None=None
    clause_or_page:str|None=Field(default=None,min_length=1,max_length=2000)
    application_reason:str|None=Field(default=None,min_length=1,max_length=3000)
    reason:str=Field(min_length=1,max_length=4000)
    reviewed_on:date
@router.post('/reporting-cases/{case_id}/decisions',status_code=201)
def decide(case_id:str,body:DecisionInput):
    with Session() as s:
        c=lock(s,case_id);basis=ivd.get(s,ReportingBasis,body.basis_id) if body.basis_id else None
        if body.decision!='needs_review' and (not basis or not body.clause_or_page or not body.application_reason):raise HTTPException(422,'판단자·근거 문서 개정본·조항/페이지·적용 사유가 필수입니다')
        if basis:
            if basis.market!=c.market:raise HTTPException(422,'다른 시장의 판단 근거 거부')
            check_fictional(s,c,basis.snapshot)
        if body.reviewed_on>pms.today():raise HTTPException(422,'미래 검토일 거부')
        record={**body.model_dump(mode='json'),'basis':{'id':basis.id,**basis.snapshot} if basis else None,'label':DECISIONS[body.decision],'regulatory_status':'가상 내부 검토 · 실제 법정 보고 판단 아님' if basis and basis.snapshot['definition']['fictional'] else '검토자 판단 기록','decided_at':ivd.now()}
        d=ReportingDecision(id=ivd.uid(),case_id=c.id,version=version(s,ReportingDecision,c.id),basis_id=body.basis_id,snapshot=record);s.add(d);c.decision=body.decision;event(s,c,body.reviewer,'market_decided',record);s.commit();return case_detail(s,c)

class DeadlineInput(ivd.Actor):
    phase:Literal['initial','followup']='initial'
    rule_id:str|None=None
    basis_override:datetime|None=None
    reason:str=Field(min_length=1,max_length=3000)
    _aware=field_validator('basis_override')(aware)
def calculate_deadline(c,rule,override):
    missing=[];basis=None;definition=rule.snapshot['definition'] if rule else None
    if not rule:missing.append('승인된 적용 규칙 누락')
    else:
        zone=ZoneInfo(definition['timezone']);anchor=definition['anchor']
        basis=override or (datetime.combine(date.fromisoformat(c.received_on),time.min,zone) if anchor=='received' else datetime.fromisoformat(c.awareness_at) if anchor=='awareness' and c.awareness_at else None)
        if basis is None:missing.append('조직 인지 일시 누락' if anchor=='awareness' else '검토자가 선택한 기산 일시 누락')
        else:
            basis=basis.astimezone(zone)
            if not definition['effective_from']<=basis.date().isoformat()<=definition['effective_until']:missing.append('기산일이 규칙 적용 기간 밖임')
    due=None
    if basis and not missing:
        due=basis;calendar=rule.snapshot['calendar'];holiday_def=calendar['definition'] if calendar else None;remaining=definition['period_days']
        for _ in range(remaining*10+366):
            if not remaining:break
            due=due+timedelta(days=1)
            if holiday_def and not holiday_def['coverage_from']<=due.date().isoformat()<=holiday_def['coverage_until']:
                missing.append('기한 계산 범위의 휴일 달력 적용기간 누락');break
            if definition['day_kind']=='calendar' or (due.weekday()<5 and due.date().isoformat() not in holiday_def['holidays']):remaining-=1
        if remaining and not missing:missing.append('휴일 달력으로 계산 가능한 범위 초과')
        if not missing and (due.replace(fold=0).utcoffset()!=due.replace(fold=1).utcoffset() or due.astimezone(timezone.utc).astimezone(zone).replace(tzinfo=None)!=due.replace(tzinfo=None)):missing.append('일광절약 시간 전환의 모호/존재하지 않는 시각: 수동 규칙 재검토 필요')
    return {'status':'unconfirmed' if missing else 'confirmed','label':'기한 미확정' if missing else '검토 승인 기준으로 산정','missing':missing,'basis_at':basis.isoformat() if basis else None,'basis_source':definition['anchor'] if definition else None,'basis_overridden':override is not None,'due_at':due.isoformat() if due and not missing else None,'due_at_utc':iso(due) if due and not missing else None,'time_inputs':{'received_on':c.received_on,'awareness_at':c.awareness_at},'rule':{'id':rule.id,**rule.snapshot} if rule else None}
@router.post('/reporting-cases/{case_id}/deadlines',status_code=201)
def apply_deadline(case_id:str,body:DeadlineInput):
    if body.basis_override and body.basis_override>clock():raise HTTPException(422,'확인한 기산 시각은 현재까지의 기록만 적용하세요')
    with Session() as s:
        from . import qms_software,ivd_impact_reviews
        ivd_impact_reviews.guard(s)
        c=lock(s,case_id)
        if body.phase=='initial' and qms_software.deployed(s,c):
            app=qms_software.deployed(s,c);selected=qms_software.choose(c,app.snapshot['configuration'])
            old=qms_software.latest_deadline(s,c)
            if not (old and old.snapshot.get('status')=='confirmed') and body.rule_id and body.rule_id!=selected['id']:raise HTTPException(409,'QA 적용된 규칙과 다른 개정본: 변경 검증 및 새 승인 필요')
            qms_software.apply_to_case(s,c,body.reviewer,body.reason,app);s.commit();return case_detail(s,c)
        rule=ivd.get(s,ReportingRule,body.rule_id) if body.rule_id else None
        if rule:
            if rule.market!=c.market:raise HTTPException(422,'다른 시장의 기한 규칙 거부')
            check_fictional(s,c,rule.snapshot)
        record={**calculate_deadline(c,rule,body.basis_override),'reviewer':body.reviewer,'change_reason':body.reason,'approved_at':ivd.now()}
        row=ReportingDeadline(id=ivd.uid(),case_id=c.id,version=version(s,ReportingDeadline,c.id),phase=body.phase,rule_id=body.rule_id,snapshot=record);s.add(row);event(s,c,body.reviewer,'deadline_revised',{'phase':body.phase,**record});s.commit();return case_detail(s,c)
def deadline_info(c,d):
    if not d:return {'status':'unconfirmed','label':'기한 미확정','missing':['해당 보고 단계의 기한 기록 누락']}
    result={'id':d.id,'version':d.version,'phase':d.phase,**copy.deepcopy(d.snapshot)}
    if result['status']=='confirmed' and not result['basis_overridden']:
        anchor=result['basis_source'];key='received_on' if anchor=='received' else 'awareness_at' if anchor=='awareness' else None
        if key and getattr(c,key)!=result['time_inputs'][key]:result.update(status='unconfirmed',label='기한 미확정',missing=['기초 시각 정정 후 기한 재검토 필요'])
    return result

def context(s,c):
    obj,raw=source(s,c.source_kind,c.source_id);complaints=[];lot_ids=set();capas=[];recall_ids=set()
    if c.source_kind=='complaint':complaints=[obj]
    elif c.source_kind=='signal':
        complaints=[ivd.get(s,Complaint,id) for id in raw['snapshot']['aggregation']['incident_ids']];lot_ids.update(raw['snapshot']['aggregation']['query']['lot_ids'])
        if obj.review and obj.review.get('capa_id'):capas.append(pms.capa_detail(s,ivd.get(s,Capa,obj.review['capa_id'])))
        if obj.review and obj.review.get('recall_id'):recall_ids.add(obj.review['recall_id'])
    else:
        if obj.complaint_id:complaints=[ivd.get(s,Complaint,obj.complaint_id)]
        lot_ids.update(obj.lot_ids)
        recall_ids.add(obj.id)
        if obj.capa_id:capas=[pms.capa_detail(s,ivd.get(s,Capa,obj.capa_id))]
    cases=[pms.complaint_detail(s,x) for x in complaints]
    for x in cases:
        if x['lot']:lot_ids.add(x['lot']['id'])
        capas.extend(x['capas'])
    capas=list({x['id']:x for x in capas}.values());proof=set(c.evidence_ids)
    for ca in capas:recall_ids.update(x['id'] for x in ca.get('recalls',[]))
    recalls=[]
    for id in sorted(recall_ids):
        r=ivd.get(s,Recall,id)
        if r.product_id==c.product_id:recalls.append(recall.detail(s,r));lot_ids.update(r.lot_ids)
    def evidence_walk(v):
        if isinstance(v,dict):
            for key,value in v.items():
                if key.endswith('evidence_ids') and isinstance(value,list):proof.update(x for x in value if isinstance(x,str))
                else:evidence_walk(value)
        elif isinstance(v,list):
            for x in v:evidence_walk(x)
    evidence_walk([raw,cases,capas,recalls]);materials=[]
    for id in sorted(proof):
        e=s.get(Evidence,id)
        if e and e.product_id==c.product_id:materials.append({'id':e.id,'revision':e.revision,'key':e.evidence_key,'title':e.title,'summary':e.summary,'citation':e.citation})
    lots=[pms.lot_dict(ivd.get(s,Lot,id)) for id in sorted(lot_ids)];allowed={c.source_id,c.product_id,c.id}|{x['id'] for x in cases+capas+materials+lots+recalls}
    for lot in lots:
        allowed.update([lot['package_id'],lot['product_revision_id']])
        for m in lot['snapshot']['mappings']:
            if m['document']:allowed.add(m['document']['id'])
    pending=[]
    for cp in cases:
        if not cp['lot']:pending.append(cp['id']+': 로트 확인 중')
        if not cp['confirmed_cause']:pending.append(cp['id']+': 원인 조사 중')
    return {'source_kind':c.source_kind,'source_id':c.source_id,'source_record':raw,'complaints':cases,'lots':lots,'capas':capas,'recalls':recalls,'evidence_revisions':materials,'pending_items':pending,'allowed_citation_ids':sorted(allowed)}

class Fact(ivd.Strict):
    text:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=30)
class DraftInput(ivd.Actor):
    phase:Literal['initial','followup']
    additional_facts:list[Fact]=Field(default_factory=list,max_length=50)
    action_updates:list[Fact]=Field(default_factory=list,max_length=50)
    note:str=Field(default='',max_length=3000)
def report_dict(s,r):
    sub=s.scalar(select(ReportingSubmission).where(ReportingSubmission.report_id==r.id))
    return {'id':r.id,'case_id':r.case_id,'version':r.version,'phase':r.phase,'previous_report_id':r.previous_report_id,'state':r.state,'state_label':REPORT_STATES[r.state],'snapshot':r.snapshot,'internal_review':r.internal_review,'submission':{'id':sub.id,**sub.snapshot} if sub else None,'created_at':r.created_at}
@router.post('/reporting-cases/{case_id}/reports',status_code=201)
def create_report(case_id:str,body:DraftInput):
    with Session() as s:
        c=lock(s,case_id);ctx=context(s,c);d=latest(s,ReportingDecision,c.id);deadline=latest(s,ReportingDeadline,c.id,body.phase)
        submitted=s.scalars(select(InternalReport).where(InternalReport.case_id==c.id,InternalReport.state.in_(['submitted','mock_submitted'])).order_by(InternalReport.version)).all();previous=submitted[-1] if submitted else None
        if body.phase=='followup' and not previous:raise HTTPException(409,'후속 보고서는 이전 제출 기록이 필요합니다')
        if body.phase=='initial' and previous:raise HTTPException(409,'초기 제출 이력이 있습니다. 후속 보고서를 작성하세요')
        for f in body.additional_facts+body.action_updates:
            if not set(f.evidence_ids)<=set(ctx['allowed_citation_ids']):raise HTTPException(422,'현재 보고 건에 연결되지 않은 문장 근거 ID')
        before=previous.snapshot if previous else None
        fields={'registered_complaints':ctx['complaints'],'registered_capas':ctx['capas'],'additional_facts':[f.model_dump() for f in body.additional_facts],'action_updates':[f.model_dump() for f in body.action_updates]}
        changed=[key for key,value in fields.items() if before and fingerprint(before['facts'][key])!=fingerprint(value)]
        snap={'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,c.product_id).fictional else '내부 검토용','market':c.market,'product_id':c.product_id,'source_kind':c.source_kind,'source_id':c.source_id,'owner':c.owner,'received_on':c.received_on,'awareness_at':c.awareness_at,'decision':{'id':d.id,'version':d.version,**d.snapshot} if d else {'decision':'needs_review','label':'검토 필요'},'deadline':deadline_info(c,deadline),'context':ctx,'facts':fields,'comparison':{'previous_submitted_report_id':previous.id if previous else None,'changed_sections':changed,'previous_facts':before['facts'] if before else None,'current_facts':fields},'note':body.note,'created_by':body.reviewer}
        row=InternalReport(id=ivd.uid(),case_id=c.id,version=version(s,InternalReport,c.id),phase=body.phase,previous_report_id=previous.id if previous else None,decision_id=d.id if d else None,deadline_id=deadline.id if deadline else None,state='draft',snapshot=snap,created_at=ivd.now());s.add(row);s.flush();event(s,c,body.reviewer,'report_drafted',{'report_id':row.id,'phase':body.phase,'version':row.version});s.commit();return report_dict(s,row)
class InternalReview(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
def review_blockers(s,c,r):
    blocked=[];d=latest(s,ReportingDecision,c.id);deadline=latest(s,ReportingDeadline,c.id,r.phase)
    if c.decision!='required':blocked.append('현재 보고 필요 판단 미확정 또는 보고 불필요')
    if not d or r.decision_id!=d.id:blocked.append('현재 판단 개정본과 보고서의 기준 불일치: 새 초안 필요')
    info=deadline_info(c,deadline)
    if info['status']!='confirmed':blocked+=info['missing']
    if not deadline or r.deadline_id!=deadline.id:blocked.append('현재 기한 개정본과 보고서의 기준 불일치: 새 초안 필요')
    if r.version!=s.scalar(select(func.max(InternalReport.version)).where(InternalReport.case_id==c.id)):blocked.append('최신 초안을 검토하세요')
    return blocked
@router.post('/internal-reports/{report_id}/review')
def review_report(report_id:str,body:InternalReview):
    with Session() as s:
        row=ivd.get(s,InternalReport,report_id);c=lock(s,row.case_id);s.refresh(row)
        if row.state!='draft':raise HTTPException(409,'초안 상태에서만 내부 검토를 기록할 수 있습니다')
        pending=review_blockers(s,c,row)
        if pending:raise HTTPException(409,{'message':'내부 검토 제한','blockers':pending})
        row.internal_review={**body.model_dump(),'reviewed_at':ivd.now()};row.state='internally_reviewed';event(s,c,body.reviewer,'internally_reviewed',{'report_id':row.id,**row.internal_review});s.commit();return report_dict(s,row)
class SubmissionInput(ivd.Actor):
    submitted_at:datetime
    receipt_no:str|None=Field(default=None,min_length=1,max_length=300)
    evidence_ids:list[str]=Field(default_factory=list,max_length=30)
    mock:bool
    followup_required:bool=True
    reason:str=Field(min_length=1,max_length=3000)
    _aware=field_validator('submitted_at')(aware)
    @model_validator(mode='after')
    def proof(self):
        if not self.receipt_no and not self.evidence_ids:raise ValueError('접수번호 또는 제출 증빙이 필요합니다')
        return self
@router.post('/internal-reports/{report_id}/submissions',status_code=201)
def record_submission(report_id:str,body:SubmissionInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    with Session() as s:
        r=ivd.get(s,InternalReport,report_id);c=lock(s,r.case_id);s.refresh(r);digest=fingerprint({'report_id':report_id,**body.model_dump(mode='json')})
        old=s.scalar(select(ReportingSubmission).where(ReportingSubmission.case_id==c.id,ReportingSubmission.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'같은 제출 요청 키의 내용 충돌')
            return report_dict(s,r)
        if r.state!='internally_reviewed':raise HTTPException(409,'내부 검토 후 실제/모의 제출 이력을 기록하세요')
        pending=review_blockers(s,c,r)
        if pending:raise HTTPException(409,{'message':'제출 기록 제한','blockers':pending})
        if body.submitted_at>clock():raise HTTPException(422,'실제 제출일시는 현재까지의 이력만 등록하세요')
        fictional=ivd.get(s,Product,c.product_id).fictional
        if fictional!=body.mock:raise HTTPException(422,'가상 제품은 모의 제출만, 실제 제품은 실제 이력으로 구분하여 기록하세요')
        pms.check_evidence(s,c.product_id,body.evidence_ids);record={**body.model_dump(mode='json'),'label':'모의 제출' if body.mock else '담당자 등록 제출 이력','report_version':r.version,'phase':r.phase,'recorded_at':ivd.now(),'external_transmission':False,'after_recorded_deadline':body.submitted_at>datetime.fromisoformat(r.snapshot['deadline']['due_at_utc'])}
        sub=ReportingSubmission(id=ivd.uid(),case_id=c.id,report_id=r.id,request_key=idempotency_key,request_hash=digest,snapshot=record);s.add(sub);r.state='mock_submitted' if body.mock else 'submitted';c.followup_pending=body.followup_required;c.evidence_ids=sorted(set(c.evidence_ids)|set(body.evidence_ids));event(s,c,body.reviewer,'submission_recorded',{'report_id':r.id,**record});s.commit();return report_dict(s,r)

def bands(s,c,as_of):
    phase='followup' if c.followup_pending else 'initial';d=latest(s,ReportingDeadline,c.id,phase);info=deadline_info(c,d);info['phase']=phase;out=[]
    complete=bool(d and s.scalar(select(InternalReport.id).where(InternalReport.case_id==c.id,InternalReport.phase==phase,InternalReport.deadline_id==d.id,InternalReport.state.in_(['submitted','mock_submitted'])).limit(1)))
    if c.decision!='not_required' and not complete:
        if info['status']!='confirmed':out.append('unconfirmed')
        else:
            seconds=(datetime.fromisoformat(info['due_at_utc'])-as_of).total_seconds()
            if seconds<0:out.append('overdue')
            elif seconds<=48*3600:out.append('due_48h')
            elif seconds<=7*86400:out.append('due_7d')
    if c.followup_pending:out.append('followup_pending')
    return out,info
@router.get('/reporting-inbox')
def inbox(owner:str|None=None,market:Literal['KR','EU']|None=None,band:str|None=None,as_of:datetime|None=None):
    if as_of:
        try:aware(as_of)
        except ValueError as e:raise HTTPException(422,str(e))
    now=as_of or clock()
    with Session() as s:
        q=select(ReportingCase)
        if owner:q=q.where(ReportingCase.owner==owner)
        if market:q=q.where(ReportingCase.market==market)
        result=[]
        for c in s.scalars(q.order_by(ReportingCase.created_at)):
            flags,info=bands(s,c,now)
            if band and band not in flags:continue
            result.append({'id':c.id,'source_kind':c.source_kind,'source_id':c.source_id,'market':c.market,'owner':c.owner,'decision':c.decision,'decision_label':DECISIONS[c.decision],'bands':flags,'deadline':info,'followup_pending':c.followup_pending})
        return {'as_of':now.isoformat(),'items':result}
class AlertJob(ivd.Actor):
    as_of:datetime|None=None
    simulation:bool=False
    _aware=field_validator('as_of')(aware)
@router.post('/reporting-alert-jobs')
def alert_job(body:AlertJob):
    now=body.as_of or clock()
    if now>clock() and not body.simulation:raise HTTPException(422,'미래 알림 기준일은 명시적 가상 시뮬레이션에서만 허용합니다')
    with Session() as s:
        ids=list(s.scalars(select(ReportingCase.id).order_by(ReportingCase.id)));created=[];reused=0
        for id in ids:
            c=lock(s,id)
            if body.simulation and not ivd.get(s,Product,c.product_id).fictional:continue
            flags,info=bands(s,c,now)
            for flag in flags:
                key=fingerprint([c.id,info.get('id','none'),info['phase'],flag]);old=s.scalar(select(ReportingAlert).where(ReportingAlert.signature==key))
                if old:reused+=1;continue
                row=ReportingAlert(id=ivd.uid(),case_id=c.id,signature=key,snapshot={'band':flag,'deadline_id':info.get('id'),'as_of':now.isoformat(),'owner_at_creation':c.owner,'simulation':body.simulation,'actor':body.reviewer,'created_at':ivd.now()});s.add(row);created.append(row.id);s.flush()
        try:s.commit()
        except IntegrityError:raise HTTPException(409,'동일 알림 동시 작업 충돌. 같은 작업을 재실행하면 기존 알림을 사용합니다')
        return {'created_count':len(created),'reused_count':reused,'alert_ids':created,'external_messages_sent':0}

def case_detail(s,c):
    decisions=s.scalars(select(ReportingDecision).where(ReportingDecision.case_id==c.id).order_by(ReportingDecision.version)).all();deadlines=s.scalars(select(ReportingDeadline).where(ReportingDeadline.case_id==c.id).order_by(ReportingDeadline.version)).all()
    return {'id':c.id,'product_id':c.product_id,'market':c.market,'owner':c.owner,'source_kind':c.source_kind,'source_id':c.source_id,'source_snapshot':c.source_snapshot,'received_on':c.received_on,'awareness_at':c.awareness_at,'decision':c.decision,'decision_label':DECISIONS[c.decision],'followup_pending':c.followup_pending,'evidence_ids':c.evidence_ids,'watermark':'가상 제품 · 검토용 예시' if ivd.get(s,Product,c.product_id).fictional else '내부 검토용',
        'decisions':[{'id':x.id,'version':x.version,**x.snapshot} for x in decisions],'deadlines':[{'id':x.id,'version':x.version,'phase':x.phase,**x.snapshot} for x in deadlines],'current_deadlines':{phase:deadline_info(c,latest(s,ReportingDeadline,c.id,phase)) for phase in ['initial','followup']},
        'reports':[{'id':r.id,'version':r.version,'phase':r.phase,'state':r.state,'state_label':REPORT_STATES[r.state]} for r in s.scalars(select(InternalReport).where(InternalReport.case_id==c.id).order_by(InternalReport.version))],
        'alerts':[{'id':a.id,**a.snapshot} for a in s.scalars(select(ReportingAlert).where(ReportingAlert.case_id==c.id).order_by(ReportingAlert.id))],
        'history':[{'id':e.id,'actor':e.actor,'action':e.action,'record':e.snapshot,'created_at':e.created_at} for e in s.scalars(select(ReportingEvent).where(ReportingEvent.case_id==c.id).order_by(ReportingEvent.id))]}
@router.get('/reporting-cases/{case_id}')
def get_case(case_id:str):
    with Session() as s:return case_detail(s,ivd.get(s,ReportingCase,case_id))
@router.get('/internal-reports/{report_id}')
def get_report(report_id:str):
    with Session() as s:return report_dict(s,ivd.get(s,InternalReport,report_id))
def markdown(d):
    snap=d['snapshot'];safe=lambda v:html.escape(str(v)).replace('|','&#124;').replace('\n',' ')
    lines=['# IVD 시장별 보고 검토 · 내부 보고서',snap['watermark'],f"보고서 {d['id']} / v{d['version']} / {d['phase']} / {d['state_label']}",f"시장 {snap['market']} / 제품 {snap['product_id']} / 원본 {snap['source_kind']} {snap['source_id']}",'- 접수일: '+safe(snap['received_on']),'- 조직 인지 일시: '+safe(snap['awareness_at']),'- 판단: '+safe(snap['decision']),'- 기한 산정: '+safe(snap['deadline']),'','기관 전송 기능 없음. 모의 제출은 실제 제출과 구분합니다.']
    for key,value in [('사건·제품·로트·조사·조치·증빙',snap['context']),('추가 사실·변경 조치',snap['facts']),('이전 제출본과 비교',snap['comparison']),('내부 검토',d['internal_review']),('제출 이력',d['submission'])]:lines+=['','## '+key,'```json',json.dumps(value,ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```']
    return '\n'.join(lines)+'\n'
@router.get('/internal-reports/{report_id}/export')
def export_report(report_id:str,format:Literal['json','markdown']='json'):
    with Session() as s:
        d=report_dict(s,ivd.get(s,InternalReport,report_id));return Response(markdown(d) if format=='markdown' else json.dumps(d,ensure_ascii=False,indent=2),media_type='text/markdown' if format=='markdown' else 'application/json',headers={'Content-Disposition':f'attachment; filename="market-report-{report_id}.{ "md" if format=="markdown" else "json" }"'})
