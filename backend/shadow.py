"""Deterministically sampled, isolated shadow work. Never writes business drafts or approvals."""
import copy,json,hashlib,time,subprocess,sys,os,contextvars
from pathlib import Path
from datetime import date,timedelta
from typing import Literal
from fastapi import APIRouter,HTTPException,Header
from fastapi.responses import Response
from pydantic import Field,ValidationError
from sqlalchemy import ForeignKey,JSON,UniqueConstraint,select,func,case,and_,or_,false,update,event
from sqlalchemy.orm import Mapped,mapped_column,Session as ORMSession
from .db import Base,Session
from . import ivd,security,qa_feedback as qa,ai_versions as versions,ivd_impact_reviews as impact
from .ivd_impact_review_models import ImpactReview
from .ivd_models import Document,Evidence
from .specs import fingerprint

class ShadowPolicy(Base):
    __tablename__='ivd_shadow_policies'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    candidate_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    version:Mapped[int]
    config:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('product_id','market','version'),)
class ShadowRequest(Base):
    __tablename__='ivd_shadow_requests'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    account_id:Mapped[str]=mapped_column(ForeignKey('security_accounts.id'))
    review_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_reviews.id'))
    job_id:Mapped[str]=mapped_column(ForeignKey('security_ai_jobs.id'),unique=True)
    policy_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_policies.id'))
    baseline_version_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    request_key:Mapped[str]
    request_hash:Mapped[str]
    selected:Mapped[bool]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('account_id','request_key'),)
class ShadowPair(Base):
    __tablename__='ivd_shadow_pairs'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_requests.id'))
    candidate_id:Mapped[str]=mapped_column(ForeignKey('ivd_ai_versions.id'))
    state:Mapped[str]
    attempts:Mapped[int]
    missing_count:Mapped[int|None]=mapped_column(nullable=True)
    extra_count:Mapped[int|None]=mapped_column(nullable=True)
    invalid_count:Mapped[int|None]=mapped_column(nullable=True)
    mandatory_count:Mapped[int|None]=mapped_column(nullable=True)
    processing_ms:Mapped[float|None]=mapped_column(nullable=True)
    lease_until:Mapped[float|None]=mapped_column(nullable=True)
    claim_token:Mapped[str|None]=mapped_column(nullable=True)
    result:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    failure_reason:Mapped[str|None]=mapped_column(nullable=True)
    __table_args__=(UniqueConstraint('request_id','candidate_id'),)
class ShadowAttempt(Base):
    __tablename__='ivd_shadow_attempts'
    id:Mapped[str]=mapped_column(primary_key=True)
    pair_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_pairs.id'))
    number:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('pair_id','number'),)
class ShadowReview(Base):
    __tablename__='ivd_shadow_reviews'
    id:Mapped[str]=mapped_column(primary_key=True)
    pair_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_pairs.id'))
    version:Mapped[int]
    verdict:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('pair_id','version'),)
class ShadowSignal(Base):
    __tablename__='ivd_shadow_signals'
    id:Mapped[str]=mapped_column(primary_key=True)
    policy_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_policies.id'))
    signature:Mapped[str]=mapped_column(unique=True)
    state:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class ShadowReport(Base):
    __tablename__='ivd_shadow_reports'
    id:Mapped[str]=mapped_column(primary_key=True)
    policy_id:Mapped[str]=mapped_column(ForeignKey('ivd_shadow_policies.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
router=APIRouter(prefix='/ivd',tags=['AI 섀도 비교 · 합성 데이터 · 모의 평가'])
worker_context=contextvars.ContextVar('shadow_restricted_worker',default=False)
ALLOWED={'ivd_shadow_pairs','ivd_shadow_attempts','ivd_impact_review_guard','security_events'}
@event.listens_for(ORMSession,'before_flush')
def restricted_flush(s,*args):
    if worker_context.get() and any(x.__table__.name not in ALLOWED for x in list(s.new)+list(s.dirty)+list(s.deleted)):raise HTTPException(403,'섀도 워커는 업무 초안·QA·활성 설정을 변경할 수 없습니다')
@event.listens_for(ORMSession,'do_orm_execute')
def restricted_sql(state):
    if worker_context.get() and not state.is_select:
        table=getattr(state.statement,'table',None)
        if table is None or table.name not in ALLOWED:raise HTTPException(403,'섀도 워커 쓰기 범위 위반')
class PolicyInput(ivd.Actor):
    product_id:str
    market:Literal['KR','EU']
    candidate_id:str
    sample_basis_points:int=Field(default=10000,ge=0,le=10000)
    minimum_samples:int=Field(default=5,ge=1,le=10000)
    timeout_ms:int=Field(default=10000,ge=1,le=30000)
    concurrency_limit:int=Field(default=1,ge=1,le=8)
    maximum_failure_rate:float=Field(default=.2,ge=0,le=1)
    maximum_missing_items:int=Field(default=0,ge=0)
    required_kinds:list[Literal['document','distribution_plan','lot_application']]=Field(default_factory=lambda:['lot_application'],max_length=3)
    reason:str=Field(min_length=1,max_length=3000)
@router.post('/shadow-policies',status_code=201)
def create_policy(body:PolicyInput):
    reviewer=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);v=ivd.get(s,versions.AIVersion,body.candidate_id)
        if (v.product_id,v.market)!=(body.product_id,body.market) or not versions.config_ok(v) or v.config['response_schema_version']!=versions.SCHEMA:raise HTTPException(422,'후보 제품·시장·설정·스키마 불일치')
        n=(s.scalar(select(func.max(ShadowPolicy.version)).where(ShadowPolicy.product_id==body.product_id,ShadowPolicy.market==body.market)) or 0)+1
        p=ShadowPolicy(id=ivd.uid(),product_id=body.product_id,market=body.market,candidate_id=v.id,version=n,config={**body.model_dump(exclude={'reviewer'}),'reviewer':reviewer,'candidate_settings':{'mode':'managed','version_id':v.id,'config_hash':v.config_hash,'config':copy.deepcopy(v.config)},'sampling_algorithm':'sha256-request-policy-v1'},created_at=ivd.now());s.add(p);security.audit(s,'shadow_policy_created',p.id);s.commit();return qa.serialized(p)

def check_input(s,request):
    snap=request.snapshot['input']
    return check_snapshot(s,snap,request.product_id,request.market)

def check_snapshot(s,snap,product_id,market):
    p=security.principal.get()
    if p:security.scope(p,product_id,market)
    for id,ref in snap['allowed_evidence'].items():
        row=ivd.get(s,Document if ref['kind']=='document' else Evidence,id)
        if row.product_id!=product_id or row.revision!=ref['revision']:raise HTTPException(404,'등록한 원문 범위·개정본 접근 제한')
    return snap

def attach(s,p,job,r,policy=None,request_key=None,input_snapshot=None):
    from . import rollout
    rollout.track_existing(s,p,job,r,input_snapshot)
    policy=policy or s.scalar(select(ShadowPolicy).where(ShadowPolicy.product_id==r.snapshot['product_id'],ShadowPolicy.market==r.market).order_by(ShadowPolicy.version.desc()).limit(1))
    if not policy:return None
    pin=job.settings_snapshot
    if not pin or pin.get('mode')!='managed':return None
    input_snapshot=input_snapshot if input_snapshot is not None else r.snapshot
    key=request_key or job.id;digest=fingerprint({'review_id':r.id});old=s.scalar(select(ShadowRequest).where(ShadowRequest.account_id==p.id,ShadowRequest.request_key==key))
    if old:
        if old.request_hash!=digest:raise HTTPException(409,'같은 요청 ID에 다른 영향 검토')
        return old
    bucket=int(hashlib.sha256((key+'|'+policy.id).encode()).hexdigest()[:16],16)%10000;selected=bucket<policy.config['sample_basis_points']
    request=ShadowRequest(id=ivd.uid(),product_id=policy.product_id,market=policy.market,account_id=p.id,review_id=r.id,job_id=job.id,policy_id=policy.id,baseline_version_id=pin['version_id'],request_key=key,request_hash=digest,selected=selected,snapshot={'input':copy.deepcopy(input_snapshot),'input_digest':fingerprint(input_snapshot),'baseline_settings':copy.deepcopy(pin),'policy':qa.serialized(policy),'sampling_bucket':bucket,'sampling_threshold':policy.config['sample_basis_points'],'sampling_algorithm':'sha256-request-policy-v1','watermark':'합성 데이터 · 모의 평가'},created_at=ivd.now());s.add(request);s.flush()
    if selected:s.add(ShadowPair(id=ivd.uid(),request_id=request.id,candidate_id=policy.candidate_id,state='queued',attempts=0,result=None,failure_reason=None))
    security.audit(s,'shadow_sample_registered',request.id);return request
class RequestInput(ivd.Actor):
    request_id:str=Field(min_length=1,max_length=150)
@router.post('/impact-reviews/{id}/shadow-jobs',status_code=202)
def enqueue(id:str,body:RequestInput):
    p=security.principal.get()
    if not p:raise HTTPException(403,'서버 인증 필요')
    security.permission(p,'author')
    with Session() as s:
        impact.guard(s);r=ivd.get(s,ImpactReview,id);old=s.scalar(select(ShadowRequest).where(ShadowRequest.account_id==p.id,ShadowRequest.request_key==body.request_id))
        if old:
            if old.review_id!=id:raise HTTPException(409,'요청 ID 충돌')
            return request_dict(s,old)
        policy=s.scalar(select(ShadowPolicy).where(ShadowPolicy.product_id==r.snapshot['product_id'],ShadowPolicy.market==r.market).order_by(ShadowPolicy.version.desc()).limit(1))
        if not policy:raise HTTPException(409,'섀도 정책 등록 필요')
        pin=versions.pin_active(s,r.snapshot['product_id'],r.market)
        if pin.get('mode')!='managed':raise HTTPException(409,'승인·활성 AI 버전 필요')
        job=security.AIJob(id=ivd.uid(),account_id=p.id,review_id=id,version_id=pin['version_id'],settings_snapshot=pin,status='queued',result=None);s.add(job);s.flush();request=attach(s,p,job,r,policy,body.request_id);s.commit();return request_dict(s,request)
def frozen_for_job(s,job_id):
    r=s.scalar(select(ShadowRequest).where(ShadowRequest.job_id==job_id))
    if r:check_input(s,r)
    return copy.deepcopy(r.snapshot['input']) if r else None

def required_ids(snap,kinds):
    ids={d['document_revision_id'] for d in snap['candidates']} if 'document' in kinds else set()
    return ids|{x['id'] for d in snap['candidates'] for x in d['linked_records'] if x['kind'] in kinds}
def measurement(snap,result,policy):
    expected=qa.universe(snap);predicted=set(result.get('impact_item_ids',[]));missing=expected-predicted
    return {'missing_impact_ids':sorted(missing),'extra_impact_ids':sorted(predicted-expected),'invalid_evidence_count':result.get('invalid_evidence_count',0),'mandatory_missing_ids':sorted(missing & required_ids(snap,policy['required_kinds'])),'processing_ms':result.get('processing_ms'), 'wall_ms':result.get('wall_ms')}
def compare(s,request,pair):
    job=ivd.get(s,security.AIJob,request.job_id)
    if job.status!='succeeded' or pair.state!='succeeded':return None
    snap=request.snapshot['input'];policy=request.snapshot['policy']['config'];baseline=measurement(snap,job.result,policy);candidate=measurement(snap,pair.result,policy)
    return {'baseline':baseline,'candidate':candidate,'difference':{'missing':candidate['missing_impact_ids'],'extra':candidate['extra_impact_ids']},'basis':'고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님','input_digest':request.snapshot['input_digest']}
def latest_review(s,pair):return s.scalar(select(ShadowReview).where(ShadowReview.pair_id==pair.id).order_by(ShadowReview.version.desc()).limit(1))
def request_dict(s,r):
    check_input(s,r);job=ivd.get(s,security.AIJob,r.job_id);pair=s.scalar(select(ShadowPair).where(ShadowPair.request_id==r.id));comp=compare(s,r,pair) if pair else None;review=latest_review(s,pair) if pair else None
    data={**qa.serialized(r),'business_job':{'id':job.id,'status':job.status,'version_id':job.version_id,'result':copy.deepcopy(job.result)},'pair':qa.serialized(pair) if pair else None,'comparison':comp,'qa_review':qa.serialized(review) if review else None,'attempts':[qa.serialized(a) for a in s.scalars(select(ShadowAttempt).where(ShadowAttempt.pair_id==pair.id).order_by(ShadowAttempt.number))] if pair else []}
    data['comparison_token']=fingerprint({'input_digest':r.snapshot['input_digest'],'business':job.result,'pair':qa.serialized(pair) if pair else None,'review':qa.serialized(review) if review else None});return data
@router.get('/shadow-requests/{id}')
def get_request(id:str):
    with Session() as s:return request_dict(s,ivd.get(s,ShadowRequest,id))
@router.get('/shadow-requests')
def requests():
    with Session() as s:return [request_dict(s,r) for r in s.scalars(select(ShadowRequest).order_by(ShadowRequest.created_at))]

def isolated_predict(payload,timeout_ms):
    env={k:v for k,v in os.environ.items() if k in ('PATH','SYSTEMROOT','WINDIR','TEMP','TMP','PYTHONPATH')};env.update(PYTHONIOENCODING='utf-8',DATABASE_URL='sqlite://',APP_ENV='local')
    start=time.perf_counter()
    try:
        result=subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'scripts/shadow_predict.py')],input=json.dumps(payload,ensure_ascii=False),capture_output=True,text=True,encoding='utf-8',timeout=timeout_ms/1000,env=env)
        if result.returncode!=0:return None,'provider_error'
        envelope=json.loads(result.stdout)
        if envelope.get('error'):return None,envelope['error']
        data=envelope['result'];data['wall_ms']=(time.perf_counter()-start)*1000;return data,None
    except subprocess.TimeoutExpired:return None,'timeout'
    except (OSError,ValueError):return None,'worker_response_invalid'

def run_shadow(id):
    with Session() as s:
        impact.guard(s);pair=ivd.get(s,ShadowPair,id);r=ivd.get(s,ShadowRequest,pair.request_id);p=s.get(security.Account,r.account_id)
        if pair.state!='queued':return
        token=security.principal.set(p);restricted=worker_context.set(True)
        try:
            if not p or not p.active:raise HTTPException(403,'revoked')
            security.permission(p,'author');check_input(s,r);versions.validate_pin(s,r.snapshot['policy']['config']['candidate_settings'],r.snapshot['input'])
            policy=r.snapshot['policy']['config'];now=time.time()
            # Expired claims never silently stay running after a worker crash.
            expired=list(s.scalars(select(ShadowPair).join(ShadowRequest,ShadowRequest.id==ShadowPair.request_id).where(ShadowRequest.product_id==r.product_id,ShadowRequest.market==r.market,ShadowPair.state=='running',ShadowPair.lease_until<now)))
            for old in expired:
                old.state='failed';old.failure_reason='worker_lease_expired';old.lease_until=None
                previous=s.scalar(select(ShadowAttempt.id).where(ShadowAttempt.pair_id==old.id,ShadowAttempt.number==old.attempts))
                if not previous:s.add(ShadowAttempt(id=ivd.uid(),pair_id=old.id,number=old.attempts,snapshot={'state':'failed','reason':'worker_lease_expired'},created_at=ivd.now()))
            s.flush()
            running=s.scalar(select(func.count()).select_from(ShadowPair).join(ShadowRequest,ShadowRequest.id==ShadowPair.request_id).where(ShadowRequest.product_id==r.product_id,ShadowRequest.market==r.market,ShadowPair.state=='running'))
            pair.attempts+=1
            if running>=policy['concurrency_limit']:
                pair.state='not_executed';pair.failure_reason='concurrency_limit';s.add(ShadowAttempt(id=ivd.uid(),pair_id=id,number=pair.attempts,snapshot={'state':'not_executed','reason':'concurrency_limit'},created_at=ivd.now()));security.audit(s,'shadow_not_executed',id);s.commit();return
            pair.state='running';pair.claim_token=ivd.uid();claim=pair.claim_token;pair.lease_until=now+policy['timeout_ms']/1000+5;pair.failure_reason=None
            payload={'input':copy.deepcopy(r.snapshot['input']),'settings':copy.deepcopy(policy['candidate_settings'])};timeout_ms=policy['timeout_ms'];number=pair.attempts;s.commit()
        except HTTPException:
            security.principal.set(None);pair.state='cancelled';pair.failure_reason='permission_or_source_scope_changed';security.audit_as(s,p,'shadow_cancelled',id,'denied');s.commit();return
        finally:worker_context.reset(restricted);security.principal.reset(token)
    # No business DB credentials, tools, approval functions or API tokens in the predictor child.
    isolated_token=worker_context.set(True)
    try:result,error=isolated_predict(payload,timeout_ms)
    except Exception:result,error=None,'worker_restriction_or_provider_error'
    finally:worker_context.reset(isolated_token)
    with Session() as s:
        impact.guard(s);pair=ivd.get(s,ShadowPair,id);r=ivd.get(s,ShadowRequest,pair.request_id);p=s.get(security.Account,r.account_id)
        if pair.state!='running' or pair.claim_token!=claim:return
        token=security.principal.set(p);restricted=worker_context.set(True)
        try:
            if not p.active:raise HTTPException(403,'revoked')
            security.permission(p,'author');check_input(s,r);versions.validate_pin(s,r.snapshot['policy']['config']['candidate_settings'],r.snapshot['input'])
            expected_settings=r.snapshot['policy']['config']['candidate_settings']
            if result and (result.get('input_snapshot_digest')!=r.snapshot['input_digest'] or result.get('used_setting_version_id')!=pair.candidate_id or result.get('model_id')!=expected_settings['config']['model_id'] or result.get('prompt_version')!=expected_settings['config']['prompt_revision'] or result.get('response_schema_version')!=expected_settings['config']['response_schema_version']):result,error=None,'input_or_version_mismatch'
            pair.state='failed' if error else 'succeeded';pair.result=result;pair.failure_reason=error;pair.lease_until=None
            if result:
                measured=measurement(r.snapshot['input'],result,r.snapshot['policy']['config']);pair.missing_count=len(measured['missing_impact_ids']);pair.extra_count=len(measured['extra_impact_ids']);pair.invalid_count=measured['invalid_evidence_count'];pair.mandatory_count=len(measured['mandatory_missing_ids']);pair.processing_ms=result['processing_ms']
            s.add(ShadowAttempt(id=ivd.uid(),pair_id=id,number=number,snapshot={'state':pair.state,'reason':error,'result':copy.deepcopy(result),'input_digest':r.snapshot['input_digest'],'candidate_version_id':pair.candidate_id},created_at=ivd.now()));security.audit(s,'shadow_'+pair.state,id);s.commit()
        except HTTPException:
            security.principal.set(None);pair.state='cancelled';pair.result=None;pair.lease_until=None;pair.failure_reason='permission_or_source_scope_changed';security.audit_as(s,p,'shadow_cancelled',id,'denied');s.commit()
        finally:worker_context.reset(restricted);security.principal.reset(token)
class RetryInput(ivd.Actor):reason:str=Field(min_length=1,max_length=3000)
@router.post('/shadow-pairs/{id}/retry')
def retry(id:str,body:RetryInput):
    with Session() as s:
        impact.guard(s);pair=ivd.get(s,ShadowPair,id);r=ivd.get(s,ShadowRequest,pair.request_id);check_input(s,r)
        if pair.state=='queued':return qa.serialized(pair)
        if pair.state not in ('failed','not_executed') or pair.attempts>=3:raise HTTPException(409,'재시도 대상이 아니거나 최대 3회 시도 초과')
        pair.state='queued';pair.failure_reason=None;pair.result=None;security.audit(s,'shadow_retry_registered',id);s.commit();return qa.serialized(pair)

class ReviewInput(ivd.Actor):
    verdict:Literal['baseline_preferred','candidate_preferred','equal','hold']
    reason:str=Field(min_length=1,max_length=3000)
    evidence_ids:list[str]=Field(min_length=1,max_length=100)
    expected_token:str
@router.post('/shadow-pairs/{id}/reviews',status_code=201)
def review_pair(id:str,body:ReviewInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    reviewer=qa.qa(body.reviewer);digest=fingerprint({'pair_id':id,**body.model_dump(),'reviewer':reviewer})
    with Session() as s:
        impact.guard(s);pair=ivd.get(s,ShadowPair,id);r=ivd.get(s,ShadowRequest,pair.request_id);snap=check_input(s,r);data=request_dict(s,r)
        old=s.scalar(select(ShadowReview).where(ShadowReview.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'QA 검토 멱등 키 충돌')
            return qa.serialized(old)
        if not data['comparison']:raise HTTPException(409,'업무·후보 비교 완료 후 QA 검토 가능')
        if data['comparison_token']!=body.expected_token:raise HTTPException(409,'비교 결과 또는 QA 이력이 변경됨')
        if not set(body.evidence_ids)<=set(snap['allowed_evidence']):raise HTTPException(422,'요청 당시 허용 근거 개정본만 인용할 수 있습니다')
        n=(s.scalar(select(func.max(ShadowReview.version)).where(ShadowReview.pair_id==id)) or 0)+1
        row=ShadowReview(id=ivd.uid(),pair_id=id,version=n,verdict=body.verdict,snapshot={**body.model_dump(exclude={'reviewer','expected_token'}),'reviewer':reviewer,'references':{id:snap['allowed_evidence'][id] for id in body.evidence_ids},'input_digest':r.snapshot['input_digest'],'comparison':data['comparison']},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(row);security.audit(s,'shadow_qa_reviewed',row.id);s.commit();return qa.serialized(row)

def summary_sql(s,policy,start=None,end=None):
    conditions=[ShadowRequest.policy_id==policy.id]
    p=security.principal.get()
    if p:conditions.append(or_(false(),*[and_(ShadowRequest.product_id==g['product_id'],ShadowRequest.market==g['market']) for g in p.grants]))
    if start:conditions.append(ShadowRequest.created_at>=start.isoformat()+'T00:00:00+00:00')
    if end:conditions.append(ShadowRequest.created_at<(end+timedelta(days=1)).isoformat()+'T00:00:00+00:00')
    if start and end and start>end:raise HTTPException(422,'기간 오류')
    complete=and_(ShadowPair.state=='succeeded',security.AIJob.status=='succeeded')
    latest=select(ShadowReview.verdict).where(ShadowReview.pair_id==ShadowPair.id).order_by(ShadowReview.version.desc()).limit(1).correlate(ShadowPair).scalar_subquery()
    stmt=select(ShadowRequest.baseline_version_id,ShadowRequest.market,func.count(ShadowRequest.id),func.sum(case((ShadowRequest.selected,1),else_=0)),func.sum(case((complete,1),else_=0)),func.sum(case((ShadowPair.state=='failed',1),else_=0)),func.sum(case((ShadowPair.state.in_(['failed','succeeded']),1),else_=0)),func.sum(case((and_(complete,latest.in_(['baseline_preferred','candidate_preferred','equal'])),1),else_=0)),func.sum(case((ShadowPair.state=='not_executed',1),else_=0)),func.sum(case((ShadowPair.state=='cancelled',1),else_=0)),func.sum(case((ShadowPair.state.in_(['queued','running']),1),else_=0)),*[func.sum(case((complete,column),else_=0)) for column in (ShadowPair.missing_count,ShadowPair.extra_count,ShadowPair.invalid_count,ShadowPair.mandatory_count)],func.avg(case((complete,ShadowPair.processing_ms)))).select_from(ShadowRequest).outerjoin(ShadowPair,and_(ShadowPair.request_id==ShadowRequest.id,ShadowPair.candidate_id==policy.candidate_id)).join(security.AIJob,security.AIJob.id==ShadowRequest.job_id).where(*conditions).group_by(ShadowRequest.baseline_version_id,ShadowRequest.market)
    groups=[]
    for base,market,total,target,n,failed,executed,reviewed,not_run,cancelled,pending,missing,extra,invalid,mandatory,avg_ms in s.execute(stmt):
        groups.append({'baseline_version_id':base,'candidate_version_id':policy.candidate_id,'market':market,'registered_requests':int(total),'target_count':int(target or 0),'comparison_completed_count':int(n or 0),'comparison_metric_denominator':int(n or 0),'candidate_failed_count':int(failed or 0),'candidate_executed_denominator':int(executed or 0),'candidate_failure_rate':failed/executed if executed else None,'qa_completed_count':int(reviewed or 0),'not_executed_count':int(not_run or 0),'cancelled_count':int(cancelled or 0),'candidate_pending_count':int(pending or 0),'candidate_missing_item_count':int(missing or 0),'candidate_extra_item_count':int(extra or 0),'candidate_invalid_evidence_count':int(invalid or 0),'candidate_mandatory_missing_count':int(mandatory or 0),'candidate_average_processing_ms':avg_ms})
    requests=list(s.scalars(select(ShadowRequest).where(*conditions).order_by(ShadowRequest.created_at)))
    evidence=[];not_run_reasons={};attempt_failures=0
    for r in requests:
        check_input(s,r);pair=s.scalar(select(ShadowPair).where(ShadowPair.request_id==r.id))
        if not pair:continue
        comp=compare(s,r,pair)
        if pair.state in ('not_executed','cancelled'):not_run_reasons[pair.failure_reason]=not_run_reasons.get(pair.failure_reason,0)+1
        attempts=list(s.scalars(select(ShadowAttempt).where(ShadowAttempt.pair_id==pair.id)));attempt_failures+=sum(a.snapshot['state']=='failed' for a in attempts)
        evidence.append({'request_id':r.id,'pair_id':pair.id,'state':pair.state,'reason':pair.failure_reason,'baseline_version_id':r.baseline_version_id,'comparison':comp})
    for group in groups:
        # Aggregated metric columns and all denominators above are SQL values, one row per pair.
        group['quality_status']='판정 보류' if group['comparison_completed_count']<policy.config['minimum_samples'] else '내부 검토 필요' if group['candidate_missing_item_count']>policy.config['maximum_missing_items'] or group['candidate_invalid_evidence_count'] or group['candidate_mandatory_missing_count'] else '기준 충족'
        group['quality_reason']='최소 비교 표본 '+str(policy.config['minimum_samples'])+'건 미달' if group['quality_status']=='판정 보류' else '고정 후보·근거 ID 기준의 내부 검토 지표'
        group['failure_rate_status']='판정 보류' if group['candidate_executed_denominator']<policy.config['minimum_samples'] else '내부 검토 필요' if group['candidate_failure_rate']>policy.config['maximum_failure_rate'] else '기준 충족'
    return {'policy_id':policy.id,'policy_version':policy.version,'product_id':policy.product_id,'market':policy.market,'candidate_version_id':policy.candidate_id,'period':{'start':str(start) if start else None,'end':str(end) if end else None,'timezone':'UTC'},'groups':groups,'evidence_cases':evidence,'not_executed_reasons':not_run_reasons,'historical_failed_attempts':attempt_failures,'empty_status':'판정 보류 · 표본 없음' if not groups else None,'watermark':'합성 데이터 · 모의 평가'}
@router.get('/shadow-policies')
def policies():
    with Session() as s:return [qa.serialized(p) for p in s.scalars(select(ShadowPolicy).order_by(ShadowPolicy.created_at))]
@router.get('/shadow-policies/{id}/summary')
def summary(id:str,start:date|None=None,end:date|None=None):
    with Session() as s:return summary_sql(s,ivd.get(s,ShadowPolicy,id),start,end)
@router.post('/shadow-policies/{id}/analyze',status_code=201)
def analyze(id:str,body:RetryInput):
    qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);p=ivd.get(s,ShadowPolicy,id);data=summary_sql(s,p);alert=any(g['quality_status']=='내부 검토 필요' or g['failure_rate_status']=='내부 검토 필요' for g in data['groups'])
        if not alert:return {'signal':None,'assessment':data}
        digest=fingerprint(data);old=s.scalar(select(ShadowSignal).where(ShadowSignal.signature==digest))
        if not old:old=ShadowSignal(id=ivd.uid(),policy_id=id,signature=digest,state='pending',snapshot={'assessment':data,'reason':body.reason,'next_action':'별도 QA가 후보 승인·보류 또는 활성 버전 이슈/복귀 화면에서 판단'},created_at=ivd.now());s.add(old);security.audit(s,'shadow_signal_created',old.id);s.commit()
        return {'signal':qa.serialized(old),'assessment':data}
class LinkInput(RetryInput):decision_id:str
@router.post('/shadow-signals/{id}/link')
def link(id:str,body:LinkInput):
    reviewer=qa.qa(body.reviewer)
    with Session() as s:
        impact.guard(s);signal=ivd.get(s,ShadowSignal,id);p=ivd.get(s,ShadowPolicy,signal.policy_id);decision=ivd.get(s,versions.ReleaseDecision,body.decision_id)
        if decision.version_id!=p.candidate_id:raise HTTPException(422,'신호 후보와 다른 승인·보류 결정')
        action={'version_id':p.candidate_id,'decision_id':decision.id,'decision':decision.decision,'reviewer':reviewer,'reason':body.reason,'linked_at':ivd.now()}
        previous=signal.snapshot.get('action')
        if previous and all(previous.get(k)==action[k] for k in ('decision_id','reviewer','reason')):return qa.serialized(signal)
        signal.state='linked';signal.snapshot={**signal.snapshot,'action':action,'actions':[*signal.snapshot.get('actions',[]),action]};security.audit(s,'shadow_signal_linked',id);s.commit();return qa.serialized(signal)
@router.get('/shadow-signals')
def signals():
    with Session() as s:return [qa.serialized(x) for x in s.scalars(select(ShadowSignal).order_by(ShadowSignal.created_at))]
@router.post('/shadow-policies/{id}/reports',status_code=201)
def freeze(id:str,body:RetryInput,idempotency_key:str=Header(min_length=1,max_length=200)):
    reviewer=qa.qa(body.reviewer);digest=fingerprint({'policy_id':id,'reason':body.reason,'reviewer':reviewer})
    with Session() as s:
        impact.guard(s);p=ivd.get(s,ShadowPolicy,id);old=s.scalar(select(ShadowReport).where(ShadowReport.request_key==idempotency_key))
        if old:
            if old.request_hash!=digest:raise HTTPException(409,'보고서 멱등 키 충돌')
            return qa.serialized(old)
        data=summary_sql(s,p);requests=list(s.scalars(select(ShadowRequest).where(ShadowRequest.policy_id==id)));report=ShadowReport(id=ivd.uid(),policy_id=id,snapshot={'policy':qa.serialized(p),'summary':data,'comparisons':[request_dict(s,r) for r in requests],'signals':[qa.serialized(signal) for signal in s.scalars(select(ShadowSignal).where(ShadowSignal.policy_id==id))],'reviewer':reviewer,'reason':body.reason,'frozen_at':ivd.now(),'watermark':'합성 데이터 · 모의 평가'},request_key=idempotency_key,request_hash=digest,created_at=ivd.now());s.add(report);security.audit(s,'shadow_report_frozen',report.id);s.commit();return qa.serialized(report)
@router.get('/shadow-reports/{id}/export')
def export(id:str,format:Literal['json','markdown']='json'):
    with Session() as s:
        report=ivd.get(s,ShadowReport,id)
        for r in report.snapshot['comparisons']:check_input(s,ivd.get(s,ShadowRequest,r['id']))
        data=qa.serialized(report)
    if format=='json':return data
    return Response('# AI 섀도 평가 보고서\n\n합성 데이터 · 모의 평가\n\n```json\n'+json.dumps(data,ensure_ascii=False,indent=2)+'\n```',media_type='text/markdown; charset=utf-8')

@router.post('/shadow-requests/{id}/dispatch',status_code=202)
def dispatch(id:str,body:RetryInput):
    p=security.principal.get()
    if not p:raise HTTPException(403,'인증 필요')
    with Session() as s:
        r=ivd.get(s,ShadowRequest,id)
        if r.account_id!=p.id:raise HTTPException(403,'요청자만 작업을 재전송할 수 있습니다')
        pair=s.scalar(select(ShadowPair).where(ShadowPair.request_id==id));job=ivd.get(s,security.AIJob,r.job_id);baseline_needed=job.status=='queued';candidate_needed=bool(pair and pair.state=='queued');job_id=job.id;pair_id=pair.id if pair else None;attempt=pair.attempts if pair else 0
    mode=os.getenv('SHADOW_QUEUE_MODE','local');result={}
    def submit(kind,id):
        if mode=='rq':
            from redis import Redis
            from rq import Queue
            q=Queue(connection=Redis.from_url(os.getenv('REDIS_URL','redis://localhost:6379/0'),socket_connect_timeout=2,socket_timeout=2))
            q.enqueue('backend.security.run_job' if kind=='baseline' else 'backend.shadow.run_shadow',id,job_id=('office-' if kind=='baseline' else 'shadow-')+id+'-'+str(attempt),job_timeout=60)
        else:
            subprocess.Popen([sys.executable,'-m','backend.shadow_worker',kind,id],cwd=Path(__file__).resolve().parents[1],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    if baseline_needed:
        try:submit('baseline',job_id);result['baseline']='queued'
        except Exception:raise HTTPException(503,'업무 큐 등록 실패 · 같은 요청 ID로 재시도 가능')
    else:result['baseline']='already_registered_or_finished'
    if candidate_needed:
        try:submit('candidate',pair_id);result['candidate']='queued'
        except Exception:
            with Session() as s:
                impact.guard(s);row=ivd.get(s,ShadowPair,pair_id)
                if row.state=='queued':row.state='not_executed';row.failure_reason='queue_registration_failed';security.audit(s,'shadow_queue_failed',pair_id,'failed');s.commit()
            result['candidate']='queue_registration_failed; business job preserved'
    else:result['candidate']='not_selected_or_already_registered'
    return result

def register_direct(s,p,review,settings,snapshot):
    policy=s.scalar(select(ShadowPolicy).where(ShadowPolicy.product_id==snapshot['product_id'],ShadowPolicy.market==snapshot['market']).order_by(ShadowPolicy.version.desc()).limit(1))
    if not policy:return None
    job=security.AIJob(id=ivd.uid(),account_id=p.id,review_id=review.id,version_id=settings['version_id'],settings_snapshot=copy.deepcopy(settings),status='running',result=None);s.add(job);s.flush()
    return attach(s,p,job,review,policy,input_snapshot=snapshot)
