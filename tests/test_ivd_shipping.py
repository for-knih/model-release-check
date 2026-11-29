from datetime import date,datetime,timedelta,timezone
from sqlalchemy import select
from test_platform import client
from test_ivd_pms import setup,post,complaint
from test_ivd_distribution import create,ready,pending,definition,apply
from test_ivd_changes import baseline
from test_ivd_audit import audit,freeze
from backend.ivd_distribution_models import LotDocumentApplication

def policy(c,p,types=None,version=1):return post(c,'/shipping-policies',{'product_id':p['product']['id'],'market':p['market'],'version':version,'required_types':types or ['ifu'],'reason':'가상 내부 출고 필수 문서 설정'},201)
def request(c,p,l,key='request',day=None,quantity=10):
    body={'product_id':p['product']['id'],'market':p['market'],'lot_id':l['id'],'scheduled_on':str(day or date.today()),'quantity':quantity,'requester':'출고 요청자','reviewer':'QA'}
    r=c.post('/ivd/shipping-requests',json=body,headers={'Idempotency-Key':key});return r

def approved(c,r,key='approve',code=201):
    body={'verification_id':r['verifications'][-1]['id'],'reviewer':'내부 출고 검토자','reason':'문서별 검증 근거를 명시 검토'}
    x=c.post(f"/ivd/shipping-requests/{r['id']}/approve",json=body,headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json().get('detail',x.json())
def record(c,r,key='record',code=201):
    body={'reviewer':'출고 담당자','reason':'내부 승인된 수량·기준일 확인','customer':'가상 거래처','slip_no':'GATE-001','line_no':'1','shipped_on':r['spec']['scheduled_on']}
    x=c.post(f"/ivd/shipping-requests/{r['id']}/record",json=body,headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json().get('detail',x.json())

def test_no_plan_missing_departments_and_conflicting_plan_blockers(client):
    c,_=client;p,l,e=setup(c);policy(c,p);r=request(c,p,l).json();assert r['state']=='hold' and r['verifications'][-1]['snapshot']['documents'][0]['status']=='criteria_needed'
    dp=create(c,p,l);pending(c,dp);r=post(c,f"/shipping-requests/{r['id']}/verify",{'reason':'부서 확인 누락 재검증'});assert any('부서' in x['reason'] for x in r['verifications'][-1]['snapshot']['blockers'])
    for dep in dp['definition']['departments']:post(c,f"/distribution-plans/{dp['id']}/confirmations",{'department':dep,'document_id':dp['document_id'],'confirmed_at':datetime.now(timezone.utc).isoformat()},201)
    post(c,f"/distribution-plans/{dp['id']}/state",{'state':'ready','reason':'확인 완료'})
    other=create(c,p,l);r=post(c,f"/shipping-requests/{r['id']}/verify",{'reason':'겹치는 미확정 계획 발견'});doc=r['verifications'][-1]['snapshot']['documents'][0];assert doc['status']=='criteria_needed' and set(x['id'] for x in doc['plans'])=={dp['id'],other['id']}

def test_missing_proof_is_not_a_pass(client):
    c,sessions=client;p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));a=apply(c,dp,l,dp['document_id'],e)
    # Legacy/corrupt evidence-free application cannot be registered through the new application API.
    with sessions() as s:
        row=s.get(LotDocumentApplication,a['id']);row.snapshot={**row.snapshot,'evidence_ids':[]};s.commit()
    r=request(c,p,l).json();assert r['state']=='hold';doc=r['verifications'][-1]['snapshot']['documents'][0];assert doc['status']=='unconfirmed' and any('증빙 누락' in s for s in doc['reasons'])

def test_explicit_approval_then_record_idempotency_and_legacy_history(client):
    c,_=client;p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e)
    r=request(c,p,l).json();assert r['state']=='awaiting_approval';record(c,r,code=409)
    assert request(c,p,l).json()['id']==r['id'];assert request(c,p,l,quantity=11).status_code==409
    a=approved(c,r);assert approved(c,r)['approval_id']==a['approval_id'];ship=record(c,r);assert record(c,r)['shipment_id']==ship['shipment_id']
    lines='product_id,lot_number,customer,market,shipped_on,quantity,slip_no,line_no\n'+f"{p['product']['id']},{l['number']},과거 거래처,EU,{date.today()},3,LEGACY-001,1\n"
    f={'file':('legacy.csv',lines.encode())};preview=c.post('/ivd/shipments/preview',files=f).json();assert c.post('/ivd/shipments/import',files=f,data={'reviewer':'QA','expected_hash':preview['file_hash']}).status_code==201
    ships=c.get('/ivd/shipments').json();assert len(ships)==2 and len(a['request']['approvals'])==1
    assert next(x for x in ships if x['id']==ship['shipment_id'])['shipping_request_id']==r['id']
    assert next(x for x in ships if x['slip_no']=='LEGACY-001')['approval_label']=='과거 출고 기록 · 승인 이력 없음'
    assert c.post('/ivd/shipments/'+ship['shipment_id']+'/corrections',json={'reviewer':'QA','expected_version':1,'quantity':2,'reason':'우회 정정'}).status_code==409

def test_changed_ground_at_approval_requires_another_review(client):
    c,_=client;p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));a=apply(c,dp,l,dp['document_id'],e);r=request(c,p,l).json()
    apply(c,dp,l,dp['document_id'],e,previous=a['id'],key='new-confirmation')
    result=approved(c,r,code=409)['request'];assert result['state']=='awaiting_approval' and len(result['verifications'])==2 and not result['approvals']
    approved(c,result,key='second-review')

def test_approval_stale_after_proof_revision_blocks_shipping_and_preserves_zip(client):
    c,_=client;p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));a=apply(c,dp,l,dp['document_id'],e);cp=complaint(c,p,l['number']);r=request(c,p,l).json();approved(c,r)
    au=audit(c,p,cp);f=freeze(c,au);raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    ev=c.post('/ivd/products/'+p['product']['id']+'/evidence',json={'key':'pms-proof','title':'가상 새 증빙','summary':'확인 개정','citation':'가상://확인/r2','previous_id':e}).json()
    result=record(c,r,code=409)['request'];assert result['state']=='hold' and any('새 개정본' in b['reason'] for b in result['verifications'][-1]['snapshot']['blockers'])
    apply(c,dp,l,dp['document_id'],ev['id'],previous=a['id'],key='updated-proof');r=post(c,f"/shipping-requests/{r['id']}/verify",{'reason':'최신 증빙 재확인'});assert r['state']=='awaiting_approval';approved(c,r,key='reapprove');record(c,r,key='new-record')
    assert c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw

def test_market_and_scheduled_date_boundaries_are_independent(client):
    c,_=client;kp,kl,e=setup(c,'COVID','KR');ep=baseline(c,'COVID','EU');el=post(c,'/lots',{'product_id':ep['product']['id'],'market':'EU','number':kl['number'],'package_id':ep['id']},201);policy(c,kp);policy(c,ep)
    kr=ready(c,create(c,kp,kl));eu=ready(c,create(c,ep,el,effective_from=str(date.today()+timedelta(days=1))))
    apply(c,kr,kl,kr['document_id'],e)
    k=request(c,kp,kl,key='kr').json();u=request(c,ep,el,key='eu').json();assert k['state']=='awaiting_approval' and u['state']=='hold'
    before=k['verifications'];u=post(c,f"/shipping-requests/{u['id']}/revise",{'scheduled_on':str(date.today()+timedelta(days=1)),'quantity':10,'reason':'발효일 경계 변경'});assert u['version']==2 and u['verifications'][-1]['snapshot']['documents'][0]['status']=='unconfirmed'
    assert c.get('/ivd/shipping-requests/'+k['id']).json()['verifications']==before

def test_policy_revision_invalidates_prior_approval(client):
    c,_=client;p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e);r=request(c,p,l).json();approved(c,r);policy(c,p,['ifu','labeling'],2)
    changed=record(c,r,code=409)['request'];assert changed['state']=='hold' and changed['verifications'][-1]['snapshot']['policy']['version']==2

def test_approval_transaction_serializes_concurrent_evidence_revision(monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event
    from pathlib import Path
    from uuid import uuid4
    from sqlalchemy import create_engine,event as sql_event
    from fastapi.testclient import TestClient
    from backend import db,main,ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit
    root=Path('reports')/('test-shipping-'+uuid4().hex);root.mkdir(parents=True)
    engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':10});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for module in [ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit]:monkeypatch.setattr(module,'Session',sessions)
    inside=Event();attempted=Event();finished=Event()
    original=ivd_shipping.grounds
    def locked_ground(s,r):
        inside.set();assert attempted.wait(5),'증빙 쓰기 시도 없음'
        assert not finished.wait(.1),'승인 커밋 전에 근거 개정이 완료됨'
        return original(s,r)
    def observe(conn,cursor,statement,parameters,context,executemany):
        if inside.is_set() and statement.lstrip().upper().startswith('UPDATE IVD_PRODUCTS'):attempted.set()
    with TestClient(main.app) as c:
        p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e);r=request(c,p,l).json()
        sql_event.listen(engine,'before_cursor_execute',observe);monkeypatch.setattr(ivd_shipping,'grounds',locked_ground)
        def writer():
            try:return c.post('/ivd/products/'+p['product']['id']+'/evidence',json={'key':'pms-proof','previous_id':e,'title':'동시 증빙 개정','summary':'가상 자료','citation':'가상://race'})
            finally:finished.set()
        with ThreadPoolExecutor(max_workers=2) as pool:
            first=pool.submit(approved,c,r,'race-approve');assert inside.wait(5)
            second=pool.submit(writer);assert first.result(timeout=10)['approval_id'];assert second.result(timeout=10).status_code==201
        monkeypatch.setattr(ivd_shipping,'grounds',original)
        assert record(c,r,code=409)['request']['state']=='hold'
    engine.dispose()
