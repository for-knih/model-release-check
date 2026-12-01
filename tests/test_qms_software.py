import copy
from datetime import date,datetime,timezone
from sqlalchemy import select,func
from test_platform import client
from test_ivd_pms import setup,complaint
from test_ivd_reporting import basis
from test_ai_versions import post
from test_security import account,grants,enable
from backend import qms_software as qms,security,ivd_reporting as reporting,ivd
from backend.ivd_reporting_models import ReportingRule,ReportingDeadline

def seed(c,S,mp):
 security._buckets.clear();p,lot,e=setup(c,'HIV','KR');cp=complaint(c,p,lot['number'],day=date(2026,11,23));b=basis(c,'KR')
 cal=post(c,'/reporting-calendars',{'code':'QMS-HOLIDAYS','version':1,'market':'KR','timezone':'Asia/Seoul','coverage_from':'2020-01-01','coverage_until':'2035-12-31','holidays':['2026-11-30'],'reason':'가상 제품 · 내부 검증 예시: 월요일 가상 휴일','fictional':True})
 def rule(v,start,days):return post(c,'/reporting-rules',{'code':'QMS-RULE-KR','version':v,'market':'KR','basis_id':b['id'],'effective_from':start,'effective_until':'2035-12-31','anchor':'awareness','period_days':days,'day_kind':'business','timezone':'Asia/Seoul','calendar_id':cal['id'],'approval_reason':'가상 제품 · 내부 검증 예시','fictional':True})
 base=rule(1,'2020-01-01',1);bad=rule(2,'2026-11-25',2);good=rule(3,'2026-11-24',2)
 old=post(c,'/reporting-cases',{'source_kind':'complaint','source_id':cp['id'],'market':'KR','owner':'가상 QA','received_on':'2026-11-23','awareness_at':'2026-11-23T10:00:00+09:00'})
 old=post(c,'/reporting-cases/'+old['id']+'/deadlines',{'rule_id':base['id'],'phase':'initial','reason':'기존 확정 근거 보존'})
 with S() as s:
  author=account(s,'qms-author',['author','qa'],grants(market='KR'));qa=account(s,'qms-qa',['qa'],grants(market='KR'));other=account(s,'qms-eu',['auditor'],grants(market='EU'))
 enable(mp)
 d={'product':p,'complaint':cp,'base':base,'bad':bad,'good':good,'old':old,'author':author,'qa':qa,'other':other}
 d['change']=post(c,'/software-changes',{'product_id':p['product']['id'],'market':'KR','baseline_rule_id':base['id'],'candidate_rule_id':bad['id'],'effective_from':'2026-11-24','reason':'1영업일 → 2영업일 변경 검증','preservation_case_ids':[old['id']]},author)
 return d

def detail(c,d,ch):
 r=c.get('/ivd/software-changes/'+ch['id'],headers=d['qa']);assert r.status_code==200,r.text;return r.json()
def run(c,d,ch,key,cases=None):return post(c,'/software-changes/'+ch['id']+'/runs',{} if cases is None else {'case_ids':cases},d['author'],key=key)
def decide(c,d,ch,r,key,code=201,h=None):
 g=detail(c,d,ch)['gate'];return post(c,'/software-changes/'+ch['id']+'/decisions',{'run_id':r['id'],'expected_token':g['review_token'],'choice':'approve','reason':'요구사항·실행 증빙 확인'},h or d['qa'],key=key,code=code)
def story(c,S,mp):
 d=seed(c,S,mp);bad=d['change'];failed=run(c,d,bad,'bad-run');assert next(x for x in failed['snapshot']['results'] if x['case_id']=='CUTOVER-ON')['passed'] is False
 boundary=next(x for x in failed['snapshot']['results'] if x['case_id']=='CUTOVER-ON');assert boundary['expected']['due_at']=='2026-11-26T10:00:00+09:00' and boundary['actual']['due_at']=='2026-11-25T10:00:00+09:00'
 decide(c,d,bad,failed,'failed-approval',code=409)
 good=post(c,'/software-changes/'+bad['id']+'/versions',{'candidate_rule_id':d['good']['id'],'reason':'적용 시작일 경계 오류 수정: 후보 개정본 3'},d['author']);decide(c,d,good,failed,'old-evidence',code=409)
 missing=run(c,d,good,'partial-run',['CUTOVER-BEFORE']);assert any(x['requirement_id']=='REQ-SW-DUE-003' for x in detail(c,d,good)['gate']['blockers']);decide(c,d,good,missing,'partial-approval',code=409)
 passed=run(c,d,good,'all-run');assert all(x['passed'] for x in passed['snapshot']['results']);decide(c,d,good,passed,'self',code=403,h=d['author'])
 decision=decide(c,d,good,passed,'qa-approval');assert decide(c,d,good,passed,'qa-approval')['id']==decision['id']
 snapshot=c.get('/ivd/software-decisions/'+decision['id']+'/export',headers=d['qa']).content
 g=detail(c,d,good)['gate'];body={'decision_id':decision['id'],'expected_epoch':g['setting']['epoch'],'reason':'QA 승인 검증 패키지 적용'}
 post(c,'/software-changes/'+bad['id']+'/apply',body,d['qa'],key='wrong-application-proof',code=409)
 applied=post(c,'/software-changes/'+good['id']+'/apply',body,d['qa'],key='apply');assert post(c,'/software-changes/'+good['id']+'/apply',body,d['qa'],key='apply')['id']==applied['id']
 old=post(c,'/reporting-cases/'+d['old']['id']+'/validated-deadline',{'reason':'적용 이후 기존 확정 건 보존 확인'},d['qa']);assert old['id']==d['old']['deadlines'][-1]['id'] and old['due_at']=='2026-11-24T10:00:00+09:00'
 # A real new source/case gets the validated candidate automatically.
 cp=c.post('/ivd/complaints',headers=d['author'],json={'reviewer':'author','product_id':'IVD-HIV-DEMO','market':'KR','lot_number':None,'received_on':'2026-11-24','problem_type':'outdated_ifu','description':'가상 제품 · 내부 검증 예시','observed_facts':'가상 변경 검증','owner':'담당자','due_date':'2026-12-30','synthetic':True});assert cp.status_code==201,cp.text
 new=post(c,'/reporting-cases',{'source_kind':'complaint','source_id':cp.json()['id'],'market':'KR','owner':'QA','received_on':'2026-11-24','awareness_at':'2026-11-24T10:00:00+09:00'},d['author']);assert new['current_deadlines']['initial']['due_at']=='2026-11-26T10:00:00+09:00' and new['current_deadlines']['initial']['rule']['id']==d['good']['id']
 assert c.get('/ivd/software-decisions/'+decision['id']+'/export',headers=d['qa']).content==snapshot
 assert c.get('/ivd/software-changes/'+good['id'],headers=d['other']).status_code==404
 with S() as s:assert s.scalar(select(func.count()).select_from(qms.SWApplication))==1 and s.scalar(select(func.count()).select_from(qms.SWDecision))==1
 return {'data':d,'failed':failed,'missing':missing,'passed':passed,'change':good,'decision':decision,'application':applied,'old_deadline':old,'new_case':new}

def test_qms_failed_cutover_new_revision_qa_apply_and_preserved_deadline(client,monkeypatch):
 c,S=client;story(c,S,monkeypatch)

def test_qms_candidate_drift_and_run_idempotency(client,monkeypatch):
 c,S=client;d=seed(c,S,monkeypatch);good=post(c,'/software-changes/'+d['change']['id']+'/versions',{'candidate_rule_id':d['good']['id'],'reason':'수정 후보'},d['author']);r=run(c,d,good,'full');assert run(c,d,good,'full')['id']==r['id']
 post(c,'/software-changes/'+good['id']+'/runs',{'case_ids':['MISSING-RULE']},d['author'],key='full',code=409)
 with S() as s:
  rule=s.get(ReportingRule,d['good']['id']);rule.snapshot={**rule.snapshot,'definition':{**rule.snapshot['definition'],'period_days':3}};s.commit()
 assert any('재검증' in b['reason'] for b in detail(c,d,good)['gate']['blockers']);decide(c,d,good,r,'drift',code=409)
