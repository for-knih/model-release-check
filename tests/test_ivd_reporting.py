from datetime import datetime,timezone
from test_platform import client
from test_ivd_pms import setup,complaint
from test_ivd_recall import post
from backend import ivd_pms as pms

ANCHOR='2026-11-20T10:00:00+09:00'
def case(c,cp,market='EU',awareness=ANCHOR):return post(c,'/reporting-cases',{'source_kind':'complaint','source_id':cp['id'],'market':market,'owner':market+' QA','received_on':cp['received_on'],'awareness_at':awareness},201)
def basis(c,market='EU',v=1):return post(c,'/reporting-bases',{'code':'BASIS-'+market,'version':v,'market':market,'source_id':'EU-IVDR' if market=='EU' else 'KR-MFDS','clause_or_page':'가상 내부 검토 기준 §1','application_reason':'가상 제품 내부 검토 예시','checked_on':str(pms.today()),'fictional':True},201)
def calendar(c,market='EU',v=1):return post(c,'/reporting-calendars',{'code':'HOLIDAY-'+market,'version':v,'market':market,'timezone':'Asia/Seoul','coverage_from':'2020-01-01','coverage_until':'2030-12-31','holidays':['2026-11-23'],'reason':'합성 휴일 월요일','fictional':True},201)
def rule(c,b,kind='calendar',days=3,v=1,cal=None):return post(c,'/reporting-rules',{'code':'RULE-'+b['definition']['market'],'version':v,'market':b['definition']['market'],'basis_id':b['id'],'effective_from':'2000-01-01','effective_until':'2100-12-31','anchor':'awareness','period_days':days,'day_kind':kind,'timezone':'Asia/Seoul','calendar_id':cal['id'] if cal else None,'approval_reason':'가상 내부 기한 규칙 검토 승인','fictional':True},201)
def decision(c,ca,b,value='required'):return post(c,f"/reporting-cases/{ca['id']}/decisions",{'decision':value,'basis_id':b['id'],'clause_or_page':'가상 §1','application_reason':'가상 사건 적용 예시','reason':'근거 개정본·조항 확인','reviewed_on':str(pms.today())},201)
def apply(c,ca,r=None,phase='initial',**kw):return post(c,f"/reporting-cases/{ca['id']}/deadlines",{'rule_id':r['id'] if r else None,'phase':phase,'reason':'검토자 기산값·규칙 적용 승인',**kw},201)
def draft(c,ca,phase='initial',**kw):return post(c,f"/reporting-cases/{ca['id']}/reports",{'phase':phase,'note':'가상 내부 보고 초안',**kw},201)
def submit(c,r,e,key='submit',code=201):
    response=c.post(f"/ivd/internal-reports/{r['id']}/submissions",json={'reviewer':'QA','submitted_at':'2026-11-24T09:00:00+09:00','receipt_no':'MOCK-001','evidence_ids':[e],'mock':True,'followup_required':True,'reason':'로컬 모의 제출 이력'},headers={'Idempotency-Key':key});assert response.status_code==code,response.text;return response.json()

def test_market_decisions_deadlines_independent_and_source_reference(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);eu=case(c,cp);kr=case(c,cp,'KR');be=basis(c);bk=basis(c,'KR');re=rule(c,be);rk=rule(c,bk,days=1)
    decision(c,eu,be);apply(c,eu,re);before=c.get('/ivd/reporting-cases/'+eu['id']).json()
    decision(c,kr,bk,'not_required');apply(c,kr,rk)
    assert c.get('/ivd/reporting-cases/'+eu['id']).json()==before
    assert before['source_snapshot']['id']==cp['id'] and before['market']=='EU'
    post(c,f"/reporting-cases/{eu['id']}/decisions",{'decision':'required','basis_id':bk['id'],'clause_or_page':'§1','application_reason':'다른 시장','reason':'오연결','reviewed_on':str(pms.today())},422)

def test_missing_clock_and_rule_and_stale_clock_are_unconfirmed(client):
    c,_=client;p,l,e=setup(c);ca=case(c,complaint(c,p,l['number']),awareness=None)
    d=apply(c,ca);assert d['current_deadlines']['initial']['status']=='unconfirmed'
    b=basis(c);r=rule(c,b);d=apply(c,ca,r);assert '인지' in d['current_deadlines']['initial']['missing'][0]
    post(c,f"/reporting-cases/{ca['id']}/facts",{'awareness_at':ANCHOR,'reason':'조사에서 인지 시각 확인','evidence_ids':[e]})
    d=apply(c,ca,r);old=d['deadlines'][-1];assert d['current_deadlines']['initial']['due_at']=='2026-11-23T10:00:00+09:00'
    post(c,f"/reporting-cases/{ca['id']}/facts",{'awareness_at':'2026-11-21T10:00:00+09:00','reason':'인지 시각 정정'})
    d=c.get('/ivd/reporting-cases/'+ca['id']).json();assert d['current_deadlines']['initial']['status']=='unconfirmed' and old in d['deadlines']

def test_business_day_weekend_holiday_and_calendar_version_preserved(client):
    c,_=client;p,l,e=setup(c);ca=case(c,complaint(c,p,l['number']));b=basis(c);cal=calendar(c);r=rule(c,b,kind='business',days=1,cal=cal)
    d=apply(c,ca,r);clock=d['current_deadlines']['initial'];assert clock['due_at']=='2026-11-24T10:00:00+09:00'
    assert clock['rule']['calendar']['definition']['version']==1
    calendar(c,v=2);r2=rule(c,b,kind='calendar',days=1,v=2);d2=apply(c,ca,r2)
    assert d2['current_deadlines']['initial']['due_at']=='2026-11-21T10:00:00+09:00' and d2['deadlines'][0]['rule']==clock['rule']

def test_alert_job_is_idempotent_by_case_revision_and_window(client):
    c,_=client;p,l,e=setup(c);ca=case(c,complaint(c,p,l['number']));b=basis(c);apply(c,ca,rule(c,b,days=7))
    body={'as_of':'2026-11-26T10:00:00+09:00','simulation':True}
    a=post(c,'/reporting-alert-jobs',body);again=post(c,'/reporting-alert-jobs',body)
    assert a['created_count']==1 and again['created_count']==0 and again['reused_count']==1
    inbox=c.get('/ivd/reporting-inbox',params={'owner':'EU QA','band':'due_48h','as_of':body['as_of']}).json();assert inbox['items'][0]['id']==ca['id']
    late=post(c,'/reporting-alert-jobs',{'as_of':'2026-11-28T10:00:00+09:00','simulation':True});assert late['created_count']==1

def test_submission_requires_proof_and_review_and_does_not_send(client):
    c,_=client;p,l,e=setup(c);ca=case(c,complaint(c,p,l['number']));b=basis(c);decision(c,ca,b);apply(c,ca,rule(c,b));r=draft(c,ca)
    submit(c,r,e,code=409)
    post(c,f"/internal-reports/{r['id']}/review",{'reason':'등록 사실과 근거 확인'})
    no_proof=c.post(f"/ivd/internal-reports/{r['id']}/submissions",json={'reviewer':'QA','submitted_at':ANCHOR,'mock':True,'reason':'증빙 없음'},headers={'Idempotency-Key':'missing'});assert no_proof.status_code==422
    sent=submit(c,r,e);assert sent['state']=='mock_submitted' and not sent['submission']['external_transmission']
    assert submit(c,r,e)==sent
    assert c.get('/ivd/reporting-inbox',params={'band':'followup_pending'}).json()['items'][0]['id']==ca['id']

def test_rule_revision_preserves_submitted_report_and_followup_diff(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);ca=case(c,cp);b=basis(c);decision(c,ca,b);r1=rule(c,b);apply(c,ca,r1);r=draft(c,ca)
    post(c,f"/internal-reports/{r['id']}/review",{'reason':'기초 이력 확인'});submit(c,r,e)
    old=c.get(f"/ivd/internal-reports/{r['id']}/export").json()
    r2=rule(c,b,v=2,days=7);apply(c,ca,r2,'followup')
    post(c,f"/complaints/{cp['id']}/investigation",{'observed_facts':'추가 합성 포장 조사 확인','hypothesis':'포장 개정 구분 누락 가능성'})
    follow=draft(c,ca,'followup',additional_facts=[{'text':'추가 합성 조사 자료 확인','evidence_ids':[cp['id']]}])
    assert follow['previous_report_id']==r['id'] and 'additional_facts' in follow['snapshot']['comparison']['changed_sections']
    assert follow['snapshot']['deadline']['rule']['definition']['version']==2
    assert c.get(f"/ivd/internal-reports/{r['id']}/export").json()==old
    assert '모의 제출' in c.get(f"/ivd/internal-reports/{r['id']}/export?format=markdown").text
    draft_bad=c.post(f"/ivd/reporting-cases/{ca['id']}/reports",json={'reviewer':'QA','phase':'followup','additional_facts':[{'text':'오근거','evidence_ids':['unrelated']}]});assert draft_bad.status_code==422

def test_unverified_official_basis_and_naive_datetime_rejected(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number'])
    body={'code':'REAL-KR','version':1,'market':'KR','source_id':'KR-MFDS','clause_or_page':'검토 조항','application_reason':'실제 적용 주장','checked_on':str(pms.today()),'reporting_scope_verified':True,'fictional':False}
    post(c,'/reporting-bases',body,409)
    response=c.post('/ivd/reporting-cases',json={'reviewer':'QA','source_kind':'complaint','source_id':cp['id'],'market':'EU','owner':'QA','received_on':cp['received_on'],'awareness_at':'2026-11-20T10:00:00'});assert response.status_code==422

def test_signal_and_recall_referrals_start_without_automatic_decision(client):
    from test_ivd_recall import prepared
    from test_ivd_trends import query,rules,detection
    c,_=client;p,l,e,cp,ca,re,_=prepared(c)
    sig=detection(c,query(p,l),rules(c,'REFERRAL')).json()['signals'][0]
    for kind,id in [('signal',sig['id']),('recall',re['id'])]:
        d=post(c,'/reporting-cases',{'source_kind':kind,'source_id':id,'market':'EU','owner':'QA','received_on':cp['received_on'],'awareness_at':ANCHOR},201)
        assert d['decision']=='needs_review' and not d['decisions'] and d['current_deadlines']['initial']['status']=='unconfirmed'
