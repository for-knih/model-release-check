import copy,time
from sqlalchemy import select,func,update
from test_platform import client
from test_ai_versions import seed,genesis,register,evaluate,judge,approve,activate,post
from backend import shadow,security,ai_versions as versions
from backend.ivd_impact_review_models import ImpactDraft
from backend.ivd_models import Evidence

def policy(c,d,a,**opts):return post(c,'/shadow-policies',{'product_id':'IVD-HIV-DEMO','market':'EU','candidate_id':a['id'],'sample_basis_points':10000,'minimum_samples':1,'timeout_ms':30000,'reason':'합성 섀도 정책',**opts},d['qa'])
def request(c,d,key):return post(c,'/impact-reviews/'+d['review']['id']+'/shadow-jobs',{'request_id':key},d['author'],code=202)
def detail(c,d,r):
    x=c.get('/ivd/shadow-requests/'+r['id'],headers=d['qa']);assert x.status_code==200,x.text;return x.json()
def seed_shadow(client,monkeypatch,**opts):
    c,S=client;d=seed(c,S,monkeypatch);g,_,_,_=genesis(c,d);a=register(c,d,'A','omit_lot',g['id']);p=policy(c,d,a,**opts);return c,S,d,g,a,p

def test_real_shadow_comparison_qa_hold_signal_and_historical_report(client,monkeypatch):
    c,S,d,g,a,p=seed_shadow(client,monkeypatch,minimum_samples=2);r=request(c,d,'same-request');again=request(c,d,'same-request');assert r['job_id']==again['job_id'] and r['pair']['id']==again['pair']['id'] and r['selected']==again['selected']
    old_ref=next(id for id,ref in r['snapshot']['input']['allowed_evidence'].items() if ref['kind']=='evidence')
    with S() as s:source=s.get(Evidence,old_ref);source_key=source.evidence_key
    revised=c.post('/ivd/products/IVD-HIV-DEMO/evidence',headers=d['author'],json={'key':source_key,'title':'합성 증빙 개정','summary':'요청 등록 후 새 개정본','citation':'합성://r2','previous_id':old_ref});assert revised.status_code==201,revised.text
    assert detail(c,d,r)['snapshot']['input_digest']==r['snapshot']['input_digest']
    security.run_job(r['job_id']);business=detail(c,d,r)['business_job']['result']
    with S() as s:before=s.scalar(select(func.count()).select_from(ImpactDraft))
    shadow.run_shadow(r['pair']['id']);shadow.run_shadow(r['pair']['id']);data=detail(c,d,r)
    assert data['pair']['state']=='succeeded',data['pair']
    assert not data['comparison']['baseline']['missing_impact_ids'] and len(data['comparison']['candidate']['mandatory_missing_ids'])==1
    assert data['business_job']['result']==business and data['snapshot']['input_digest']==data['pair']['result']['input_snapshot_digest']
    with S() as s:assert s.scalar(select(func.count()).select_from(ImpactDraft))==before
    post(c,'/shadow-pairs/'+r['pair']['id']+'/reviews',{'verdict':'baseline_preferred','reason':'로트 적용 항목과 근거 원문 대조','evidence_ids':[d['document']['id']],'expected_token':data['comparison_token']},d['qa'],key='qa-shadow')
    metrics=c.get('/ivd/shadow-policies/'+p['id']+'/summary',headers=d['qa']).json();assert metrics['groups'][0]['quality_status']=='판정 보류'
    assert post(c,'/shadow-policies/'+p['id']+'/analyze',{'reason':'표본 부족 확인'},d['qa'])['signal'] is None
    r2=request(c,d,'second-request');security.run_job(r2['job_id']);shadow.run_shadow(r2['pair']['id'])
    summary=c.get('/ivd/shadow-policies/'+p['id']+'/summary',headers=d['qa']).json();group=summary['groups'][0];assert group['target_count']==group['comparison_completed_count']==2 and group['qa_completed_count']==1 and group['candidate_failure_rate']==0
    alert=post(c,'/shadow-policies/'+p['id']+'/analyze',{'reason':'필수 로트 누락'},d['qa']);assert alert['signal']
    ev=evaluate(c,d,a);judge(c,d,a,ev);hold=approve(c,d,a,ev,'hold');linked=post(c,'/shadow-signals/'+alert['signal']['id']+'/link',{'reason':'비교 근거로 후보 보류','decision_id':hold['id']},d['qa'],code=200);assert linked['state']=='linked'
    frozen=post(c,'/shadow-policies/'+p['id']+'/reports',{'reason':'당시 비교 결과 확정'},d['qa'],key='frozen-shadow');assert frozen['snapshot']['signals'][0]['snapshot']['action']['decision_id']==hold['id'];url='/ivd/shadow-reports/'+frozen['id']+'/export';old=c.get(url,headers=d['qa']).content
    b=register(c,d,'B','complete',g['id'],a['id']);be=evaluate(c,d,b);judge(c,d,b,be);bd=approve(c,d,b,be);activate(c,d,b,bd)
    assert c.get(url,headers=d['qa']).content==old
    assert c.get(url,headers=d['other']).status_code==404
    with S() as s:assert s.scalar(select(versions.ActiveSetting.active_version_id).where(versions.ActiveSetting.product_id=='IVD-HIV-DEMO',versions.ActiveSetting.market=='EU'))==b['id']

def test_timeout_retries_and_revoked_permission_preserve_business(client,monkeypatch):
    c,S,d,g,a,p=seed_shadow(client,monkeypatch,timeout_ms=1)
    r=request(c,d,'timeout');security.run_job(r['job_id']);before=copy.deepcopy(detail(c,d,r)['business_job']['result']);shadow.run_shadow(r['pair']['id']);first=detail(c,d,r)
    assert first['pair']['state']=='failed' and first['pair']['failure_reason']=='timeout' and first['business_job']['result']==before
    shadow.run_shadow(r['pair']['id']);assert detail(c,d,r)['pair']['attempts']==1
    for _ in range(2):post(c,'/shadow-pairs/'+r['pair']['id']+'/retry',{'reason':'같은 고정 요청 재시도'},d['author'],code=200)
    shadow.run_shadow(r['pair']['id']);assert detail(c,d,r)['pair']['attempts']==2 and len(detail(c,d,r)['attempts'])==2
    group=c.get('/ivd/shadow-policies/'+p['id']+'/summary',headers=d['qa']).json()['groups'][0];assert group['comparison_metric_denominator']==0 and group['candidate_failed_count']==group['candidate_executed_denominator']==1
    revoked=request(c,d,'revoked')
    with S() as s:user=s.get(security.Account,'release-author');user.grants=[];s.commit()
    shadow.run_shadow(revoked['pair']['id'])
    with S() as s:assert s.get(shadow.ShadowPair,revoked['pair']['id']).state=='cancelled'
    assert c.get('/ivd/shadow-requests/'+r['id'],headers=d['author']).status_code==404

def test_sampling_limits_source_scope_and_read_only_worker(client,monkeypatch):
    import pytest
    from scripts.shadow_predict import predict
    c,S,d,g,a,p=seed_shadow(client,monkeypatch,sample_basis_points=0)
    off=request(c,d,'unselected');assert not off['selected'] and off['pair'] is None
    direct=post(c,'/impact-reviews/'+d['review']['id']+'/drafts',{'provider':'mock'},d['author']);assert direct['shadow_request_id'] and direct['used_setting_version_id']==g['id']
    fractional=policy(c,d,a,sample_basis_points=5000);sample=request(c,d,'fractional');assert sample['selected']==(sample['snapshot']['sampling_bucket']<5000) and request(c,d,'fractional')['id']==sample['id']
    policy(c,d,a,concurrency_limit=1);one=request(c,d,'running');two=request(c,d,'limited')
    with S() as s:row=s.get(shadow.ShadowPair,one['pair']['id']);row.state='running';row.lease_until=time.time()+100;row.attempts=1;row.claim_token='claimed';s.commit()
    shadow.run_shadow(two['pair']['id']);assert detail(c,d,two)['pair']['failure_reason']=='concurrency_limit'
    metrics=c.get('/ivd/shadow-policies/'+two['policy_id']+'/summary',headers=d['qa']).json();assert metrics['not_executed_reasons']['concurrency_limit']==1
    token=shadow.worker_context.set(True)
    try:
        with S() as s:
            with pytest.raises(Exception):s.execute(update(versions.ActiveSetting).values(epoch=999))
    finally:shadow.worker_context.reset(token)
    moved=request(c,d,'moved-proof')
    # An existing ID reassigned outside the frozen scope is inaccessible, not silently reused.
    with S() as s:
        from backend.ivd_models import Document
        row=s.get(Document,d['document']['id']);row.product_id='IVD-COVID-DEMO';row.revision=999;s.commit()
    shadow.run_shadow(moved['pair']['id'])
    assert c.get('/ivd/shadow-requests/'+moved['id'],headers=d['qa']).status_code==404
    with S() as s:assert s.get(shadow.ShadowPair,moved['pair']['id']).state=='cancelled'

def test_migration_preserves_legacy_jobs_and_guards_shadow_history(monkeypatch):
    import sys,pytest
    from pathlib import Path
    from uuid import uuid4
    from sqlalchemy import create_engine,text
    from alembic import command
    from alembic.config import Config
    from fastapi.testclient import TestClient
    from backend import db,main
    from test_ai_versions import seed_dataset,config
    from test_security import account,grants
    root=Path('reports')/('test-shadow-migration-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'migration.db'));S=db.sessionmaker(engine,expire_on_commit=False)
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection;command.upgrade(cfg,'head')
    for name,module in list(sys.modules.items()):
        if name.startswith('backend.') and hasattr(module,'Session'):monkeypatch.setattr(module,'Session',S)
    with TestClient(main.app) as c:data=seed_dataset(c)
    with S() as s:account(s,'old-job-owner',['author'],grants())
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection;command.downgrade(cfg,'0019')
        connection.execute(text("INSERT INTO security_ai_jobs (id,account_id,review_id,status,result) VALUES ('legacy-job','old-job-owner',:review,'queued',NULL)"),{'review':data['review']['id']});connection.commit();command.upgrade(cfg,'head')
        assert connection.execute(text("SELECT version_id,settings_snapshot,status FROM security_ai_jobs WHERE id='legacy-job'")).one()==(None,None,'queued')
        assert not connection.execute(text('PRAGMA foreign_key_check')).fetchall()
    with TestClient(main.app) as c:
        v=post(c,'/ai-versions',{'product_id':'IVD-HIV-DEMO','market':'EU','name':'합성 후보','config':config()})
        post(c,'/shadow-policies',{'product_id':'IVD-HIV-DEMO','market':'EU','candidate_id':v['id'],'reason':'합성 보존 확인'})
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        with pytest.raises(RuntimeError):command.downgrade(cfg,'0020')
        assert connection.execute(text('SELECT COUNT(*) FROM ivd_shadow_policies')).scalar()==1
    engine.dispose()
