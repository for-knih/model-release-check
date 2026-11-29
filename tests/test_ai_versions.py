import json,copy
import pytest
from sqlalchemy import select,func
from test_platform import client
from test_ivd_impact_reviews import setup
from test_security import account,grants,enable
from backend import ai_versions as versions,security,qa_feedback as qa

def post(c,path,body,h=None,code=201,key=None):
    headers={**(h or {})}
    if key:headers['Idempotency-Key']=key
    x=c.post('/ivd'+path,json={'reviewer':'fixture-qa',**body},headers=headers);assert x.status_code==code,x.text;return x.json()
def seed_dataset(c):
    p,doc,e,plan,app,ch,r=setup(c);sources=[(r,doc,[doc['id'],plan['id'],app['id']])]
    x=c.post('/ivd/change-rules',json={'field':'name','market':'EU','section':'overview','version':1,'reason':'가상 개요서 명칭 규칙'});assert x.status_code==201,x.text
    overview=next(m['document'] for m in p['mappings'] if m['section']=='overview')
    for n in range(2):
        x=c.post('/ivd/changes',json={'product_id':p['product']['id'],'base_revision_id':p['product_revision_id'],'baseline_packages':{'EU':p['id']},'changes':[{'field':'name','before':p['product']['name'],'after':'가상 선택 명칭 '+str(n)}],'reason':'가상 비필수 개요서 사례','requester':'fixture-author'});assert x.status_code==201,x.text
        review=post(c,'/changes/'+x.json()['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[overview['id']]});sources.append((review,overview,[overview['id']]))
    ds=post(c,'/qa-regression-datasets',{'product_id':p['product']['id'],'market':'EU','name':'가상 필수 로트·선택 개요서 회귀'})
    cases=[]
    for n,(review,document,expected) in enumerate(sources):
        draft=post(c,'/impact-reviews/'+review['id']+'/drafts',{'provider':'mock','mock_omit_lot_reason':n==0})
        f=post(c,'/impact-drafts/'+draft['id']+'/feedback',{'item_index':0,'action':'modify','corrected_text':'설명서와 로트 적용 재검토' if n==0 else '제품 개요서 명칭 확인','reason':'합성 QA 확인','evidence_ids':[document['id']],'error_types':['missing_impact'],'human_judgement':'does_not_support'})
        post(c,'/review-feedback/'+f['id']+'/adopt',{'reason':'가상 회귀 채택'},code=200)
        case=post(c,'/review-feedback/'+f['id']+'/regression-case',{'dataset_id':ds['id'],'impact_item_ids':expected,'evidence_ids':[document['id']],'reason':'독립된 원본 ID를 기대 항목으로 등록'});cases.append(case['case_id'])
    frozen=post(c,'/qa-regression-datasets/'+ds['id']+'/freeze',{'reason':'합성 QA 사례 고정'},code=200)
    return {'package':p,'review':r,'document':doc,'dataset':frozen,'critical_case':cases[0],'cases':cases}
def seed(c,S,monkeypatch):
    data=seed_dataset(c)
    with S() as s:
        data['author']=account(s,'release-author',['author','qa'],grants());data['qa']=account(s,'release-qa',['qa'],grants());data['other']=account(s,'release-kr',['qa'],grants(market='KR'))
    enable(monkeypatch)
    data['policy']=post(c,'/ai-release-policies',{'dataset_id':data['dataset']['id'],'mandatory_case_ids':[data['critical_case']],'judgement_case_ids':[data['critical_case']],'min_pass_cases':1,'reason':'가상 내부 데모 기준; 선택 사례는 비필수'},data['qa'])
    return data
def config(variant='complete',name='v1'):return {'model_id':'mock-impact-'+name,'prompt_revision':'prompt-'+name,'prompt_text':'가상 검토용 근거 기반 설명','response_schema_version':'impact-draft-v1','inference':{'provider':'mock','variant':variant,'temperature':0,'max_tokens':1000}}
def register(c,d,name,variant,base=None,parent=None):return post(c,'/ai-versions',{'product_id':'IVD-HIV-DEMO','market':'EU','name':name,'baseline_id':base,'parent_id':parent,'config':config(variant,name)},d['author'])
def evaluate(c,d,v):return post(c,'/ai-versions/'+v['id']+'/evaluations',{'policy_id':d['policy']['id']},d['qa'])
def detail(c,d,v,e=None):return c.get('/ivd/ai-versions/'+v['id']+('?evaluation_id='+e['id'] if e else ''),headers=d['qa']).json()
def judge(c,d,v,e):
    g=detail(c,d,v,e)['gate'];return post(c,'/ai-version-evaluations/'+e['id']+'/judgements',{'case_id':d['critical_case'],'verdict':'supports','evidence_ids':[d['document']['id']],'reason':'가상 QA가 초안·인용·로트 기록을 대조','expected_token':g['review_token']},d['qa'])
def approve(c,d,v,e,choice='approve',key=None,headers=None,code=201):
    g=detail(c,d,v,e)['gate'];return post(c,'/ai-versions/'+v['id']+'/decisions',{'evaluation_id':e['id'],'decision':choice,'reason':'별도 합성 QA '+choice,'expected_token':g['review_token']},headers or d['qa'],code=code,key=key or v['id']+'-'+choice)
def activate(c,d,v,decision,key=None,code=201):
    scope=detail(c,d,v)['scope'];return post(c,'/ai-versions/'+v['id']+'/activate',{'decision_id':decision['id'],'expected_active_version_id':scope['active_version_id'],'expected_epoch':scope['epoch'],'reason':'승인 근거 재확인 후 활성화'},d['qa'],code=code,key=key or v['id']+'-activate')
def genesis(c,d):
    v=register(c,d,'G','only_lot');e=evaluate(c,d,v);judge(c,d,v,e);decision=approve(c,d,v,e);t=activate(c,d,v,decision);return v,e,decision,t

def test_mandatory_failure_then_approve_activate_pin_and_rollback(client,monkeypatch):
    c,S=client;d=seed(c,S,monkeypatch);g,ge,gd,gt=genesis(c,d)
    before=c.post('/security/impact-jobs',json={'review_id':d['review']['id']},headers=d['author']).json()
    a=register(c,d,'A','omit_lot',g['id']);ae=evaluate(c,d,a);judge(c,d,a,ae)
    run=ae['snapshot']['run_snapshot'];assert run['baseline']['metrics']['structural_pass_cases']==1 and run['candidate']['metrics']['structural_pass_cases']==2
    gated=detail(c,d,a,ae)['gate'];assert not gated['can_apply'] and any(x['case_id']==d['critical_case'] and x['code']=='mandatory_case_failed' for x in gated['blockers'])
    approve(c,d,a,ae,code=409);hold=approve(c,d,a,ae,'hold')
    b=register(c,d,'B','complete',g['id'],a['id']);be=evaluate(c,d,b)
    assert any(x['code']=='basis_review_pending' for x in detail(c,d,b,be)['gate']['blockers'])
    judge(c,d,b,be);bd=approve(c,d,b,be);bt=activate(c,d,b,bd)
    after=c.post('/security/impact-jobs',json={'review_id':d['review']['id']},headers=d['author']).json()
    scope=detail(c,d,b)['scope'];issue=post(c,'/ai-active-settings/'+scope['id']+'/issues',{'case_ids':[d['critical_case']],'reason':'가상 운영 이슈'},d['author'])
    body={'target_version_id':g['id'],'issue_id':issue['id'],'reason':'합성 이슈로 이전 승인 버전 복귀','expected_active_version_id':b['id'],'expected_epoch':scope['epoch']}
    rb=post(c,'/ai-active-settings/'+scope['id']+'/rollback',body,d['qa'],key='rollback');assert post(c,'/ai-active-settings/'+scope['id']+'/rollback',body,d['qa'],key='rollback')['id']==rb['id']
    restored=c.post('/security/impact-jobs',json={'review_id':d['review']['id']},headers=d['author']).json()
    for job in (before,after,restored):security.run_job(job['id'])
    actual=[c.get('/security/impact-jobs/'+j['id'],headers=d['author']).json() for j in (before,after,restored)]
    assert [x['result']['used_setting_version_id'] for x in actual]==[g['id'],b['id'],g['id']]
    assert be['snapshot']['run_snapshot']['candidate']['metrics']['structural_pass_cases']==3
    assert c.get('/ivd/ai-versions/'+b['id'],headers=d['other']).status_code==404
    assert c.get('/ivd/ai-version-evaluations/'+be['id'],headers=d['qa']).json()['snapshot']['candidate_config']==b['config']

def test_changed_config_self_approval_and_incomplete_evaluation(client,monkeypatch):
    c,S=client;d=seed(c,S,monkeypatch);v=register(c,d,'G','only_lot')
    assert any(x['code']=='evaluation_incomplete' for x in detail(c,d,v)['gate']['blockers'])
    e=evaluate(c,d,v);judge(c,d,v,e);approve(c,d,v,e,headers=d['author'],code=403)
    with S() as s:row=s.get(versions.AIVersion,v['id']);row.config={**row.config,'prompt_revision':'tampered'};s.commit()
    blocked=detail(c,d,v,e)['gate'];assert not blocked['can_apply'] and any(x['code']=='evaluation_config_changed' for x in blocked['blockers'])
    approve(c,d,v,e,code=409)
    payload={'product_id':'IVD-HIV-DEMO','market':'EU','name':'secret','config':{**config(),'api_key':'must-not-store'}}
    assert c.post('/ivd/ai-versions',headers=d['author'],json={'reviewer':'x',**payload}).status_code==422

def test_real_concurrent_activation_one_winner_and_exact_replay(monkeypatch):
    from pathlib import Path
    from uuid import uuid4
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    import sys
    from sqlalchemy import create_engine
    from fastapi.testclient import TestClient
    from backend import db,main
    root=Path('reports')/('test-version-race-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':20});db.Base.metadata.create_all(engine);S=db.sessionmaker(engine,expire_on_commit=False)
    for name,module in list(sys.modules.items()):
        if name.startswith('backend.') and hasattr(module,'Session'):monkeypatch.setattr(module,'Session',S)
    with TestClient(main.app) as c:
        d=seed(c,S,monkeypatch);g,_,_,_=genesis(c,d);b=register(c,d,'B','complete',g['id']);other=register(c,d,'C','complete',g['id']);decisions=[]
        for v in (b,other):
            e=evaluate(c,d,v);judge(c,d,v,e);decisions.append(approve(c,d,v,e))
        scope=detail(c,d,b)['scope'];bodies=[{'reviewer':'fixture-qa','decision_id':decision['id'],'expected_active_version_id':g['id'],'expected_epoch':scope['epoch'],'reason':'동시 활성화'} for decision in decisions];barrier=Barrier(2)
        def finish(i):
            barrier.wait(timeout=10);return c.post('/ivd/ai-versions/'+(b,other)[i]['id']+'/activate',json=bodies[i],headers={**d['qa'],'Idempotency-Key':'activation-race-'+str(i)})
        with ThreadPoolExecutor(max_workers=2) as pool:responses=[f.result(timeout=45) for f in [pool.submit(finish,0),pool.submit(finish,1)]]
        assert sorted(x.status_code for x in responses)==[201,409],[(x.status_code,x.text) for x in responses]
        winner=next(i for i,x in enumerate(responses) if x.status_code==201);replay=c.post('/ivd/ai-versions/'+(b,other)[winner]['id']+'/activate',json=bodies[winner],headers={**d['qa'],'Idempotency-Key':'activation-race-'+str(winner)});assert replay.status_code==201 and replay.json()['id']==responses[winner].json()['id']
        with S() as s:assert s.scalar(select(func.count()).select_from(versions.VersionTransition))==2
    engine.dispose()
