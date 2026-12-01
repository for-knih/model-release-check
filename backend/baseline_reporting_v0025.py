"""Frozen, limited reporting/evidence baseline compatible with schema 0025.
This is an explicit compatibility build, not a claim to restore an old full PMS binary.
"""
import os,json,sqlite3,hashlib
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4
from datetime import date,datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from fastapi import FastAPI,Header,HTTPException
from pydantic import BaseModel,ConfigDict
APP_VERSION='reporting-baseline-0025.1'
app=FastAPI(title='0025 호환 기준 보고·증빙 앱',version=APP_VERSION)
def connection():
 p=Path(os.environ['REHEARSAL_DATABASE_PATH']).resolve();root=Path('reports/migration-sandboxes').resolve()
 if not p.is_relative_to(root):raise HTTPException(403,'등록된 합성 DB만 허용')
 if not p.exists():raise HTTPException(404,'복원 DB 없음')
 c=sqlite3.connect(p);c.row_factory=sqlite3.Row
 if c.execute('select version_num from alembic_version').fetchone()[0]!='0025':c.close();raise HTTPException(503,'기준 앱은 스키마 0025만 지원합니다')
 if c.execute('select count(*) from ivd_products where fictional=0').fetchone()[0]:c.close();raise HTTPException(403,'합성 제품만 허용')
 return c
def account(c,header):
 token=header.removeprefix('Bearer ');row=c.execute('select * from security_accounts where token_hash=? and active=1',(hashlib.sha256(token.encode()).hexdigest(),)).fetchone() if header.startswith('Bearer ') else None
 if not row:raise HTTPException(401,'인증 필요')
 user={**dict(row),'roles':json.loads(row['roles']),'grants':json.loads(row['grants'])}
 if not set(user['roles'])&{'author','qa','auditor','admin'}:raise HTTPException(403,'조회 권한 필요')
 return user
def scope(user,pid,market):
 if not any(g['product_id']==pid and g['market']==market for g in user['grants']):raise HTTPException(404,'자료 없음')
def audit(c,user,action,target,outcome='succeeded'):
 id=str(uuid4());c.execute('insert into security_events(id,actor,occurred_at,action,target,outcome,trace_id,revision) values(?,?,?,?,?,?,?,?)',(id,user['id'],datetime.now(timezone.utc).isoformat(),action,target,outcome,id,'0025'));return id
def iso(v):return v.astimezone(timezone.utc).isoformat() if v else None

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

@app.get('/health')
def health():
 with connection() as c:return {'app_version':APP_VERSION,'schema_version':'0025','mode':'frozen reporting/evidence compatibility build','synthetic_only':True}
@app.get('/ivd/reporting-cases/{id}')
def get_case(id:str,authorization:str=Header(default='')):
 with connection() as c:
  user=account(c,authorization);case=c.execute('select * from ivd_reporting_cases where id=?',(id,)).fetchone()
  if not case:raise HTTPException(404,'보고 건 없음')
  scope(user,case['product_id'],case['market']);audit(c,user,'baseline_case_read',id);c.commit();rows=c.execute('select * from ivd_reporting_deadlines where case_id=? order by version',(id,)).fetchall();return {'id':id,'product_id':case['product_id'],'market':case['market'],'evidence_ids':json.loads(case['evidence_ids']),'deadlines':[{'id':r['id'],'version':r['version'],'snapshot':json.loads(r['snapshot'])} for r in rows],'app_version':APP_VERSION}
@app.get('/ivd/evidence/{id}')
def get_evidence(id:str,market:str,authorization:str=Header(default='')):
 with connection() as c:
  user=account(c,authorization);e=c.execute('select * from ivd_evidence where id=?',(id,)).fetchone()
  if not e:raise HTTPException(404,'증빙 없음')
  scope(user,e['product_id'],market)
  if os.getenv('REHEARSAL_BASELINE_FAIL_EVIDENCE')=='1':
   audit(c,user,'baseline_evidence_read',id,'failed');c.commit();raise HTTPException(503,'합성 장애 주입: 복원 후 증빙 API 사용 불가')
  audit(c,user,'baseline_evidence_read',id);c.commit()
  return dict(e)
class ComplaintInput(BaseModel):
 model_config=ConfigDict(extra='forbid')
 product_id:str
 market:str
 description:str
@app.post('/ivd/complaints',status_code=201)
def create_complaint(body:ComplaintInput,authorization:str=Header(default='')):
 with connection() as c:
  user=account(c,authorization);scope(user,body.product_id,body.market)
  if 'author' not in user['roles']:raise HTTPException(403,'작성 권한 필요')
  id=str(uuid4());values={'id':id,'received_on':'2026-11-24','product_id':body.product_id,'market':body.market,'claimed_lot':None,'lot_id':None,'problem_type':'outdated_ifu','description':body.description,'evidence_ids':'[]','owner':user['id'],'due_date':'2026-12-30','status':'needs_confirmation','observed_facts':'합성 복구 업무 검증','hypothesis':None,'confirmed_cause':None,'reporting_review':None,'duplicate_of':None,'synthetic':1,'created_at':datetime.now(timezone.utc).isoformat()};c.execute('insert into ivd_complaints('+','.join(values)+') values('+','.join('?' for _ in values)+')',list(values.values()));audit(c,user,'baseline_complaint_created',id);c.commit();return {'id':id}
class CaseInput(BaseModel):
 model_config=ConfigDict(extra='forbid')
 product_id:str
 market:str
 source_id:str
 awareness_at:str='2026-11-24T10:00:00+09:00'
@app.post('/ivd/reporting-cases',status_code=201)
def create_case(body:CaseInput,authorization:str=Header(default='')):
 with connection() as c:
  user=account(c,authorization);scope(user,body.product_id,body.market)
  if 'author' not in user['roles']:raise HTTPException(403,'작성 권한 필요')
  source=c.execute('select * from ivd_complaints where id=? and product_id=?',(body.source_id,body.product_id)).fetchone()
  if not source:raise HTTPException(422,'동일 제품의 원본 불만 필요')
  case_id=str(uuid4());stamp=datetime.now(timezone.utc).isoformat();case={'id':case_id,'product_id':body.product_id,'source_kind':'complaint','source_id':body.source_id,'source_snapshot':json.dumps({'id':body.source_id,'synthetic':True}),'market':body.market,'owner':user['id'],'received_on':'2026-11-24','awareness_at':body.awareness_at,'decision':'needs_review','evidence_ids':'[]','followup_pending':0,'epoch':0,'created_at':stamp};c.execute('insert into ivd_reporting_cases('+','.join(case)+') values('+','.join('?' for _ in case)+')',list(case.values()));row=c.execute('select id from ivd_sw_settings where product_id=? and market=?',(body.product_id,body.market)).fetchone();applications=c.execute('select snapshot from ivd_sw_applications where setting_id=?',(row['id'],)).fetchall() if row else [];configs=[json.loads(a['snapshot'])['configuration'] for a in applications];configs.sort(key=lambda x:x['effective_from']);config=configs[-1] if configs else None;selected=None
  if config:
   local=datetime.fromisoformat(stamp).astimezone(ZoneInfo(config['candidate']['snapshot']['definition']['timezone'])).date().isoformat();selected=config['candidate'] if local>=max(config['effective_from'],config['candidate']['snapshot']['definition']['effective_from']) else config['baseline']
  deadline=calculate_deadline(SimpleNamespace(**case),SimpleNamespace(id=selected['id'],snapshot=selected['snapshot']) if selected else None,None);did=str(uuid4());c.execute('insert into ivd_reporting_deadlines(id,case_id,version,phase,rule_id,snapshot) values(?,?,?,?,?,?)',(did,case_id,1,'initial',selected['id'] if selected else None,json.dumps(deadline,ensure_ascii=False)));audit(c,user,'baseline_case_created',case_id);c.commit();return {'id':case_id,'deadline_id':did,**deadline,'app_version':APP_VERSION}
