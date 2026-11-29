from datetime import date,timedelta
from uuid import uuid4
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
import pytest
from sqlalchemy import create_engine
from fastapi.testclient import TestClient
from test_platform import client
from test_ivd_shipping import policy,request,approved
from test_ivd_distribution import create,ready,apply
from test_ivd_pms import setup,post,complaint
from test_ivd_changes import baseline
from test_ivd_audit import audit,freeze
from test_ivd_recall import receipt

def prepared(c,quantity=100):
    p,l,e=setup(c);policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e);r=request(c,p,l,quantity=quantity).json();approved(c,r);return p,l,e,dp,r

def slip(c,r,qty,key,customer='거래처 A',day=None,code=201):
    body={'reviewer':'QA','reason':'합성 부분 출고 확인','customer':customer,'slip_no':'PART-'+key,'line_no':'1','quantity':qty,'shipped_on':str(day or date.fromisoformat(r['spec']['scheduled_on']))}
    x=c.post(f"/ivd/shipping-requests/{r['id']}/record",json=body,headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json().get('detail',x.json())
def cancel(c,r,qty,key='cancel',code=201):
    x=c.post(f"/ivd/shipping-requests/{r['id']}/cancel-remaining",json={'reviewer':'QA','reason':'합성 미출고 잔량 취소','quantity':qty},headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json().get('detail',x.json())
def recall(c,p,l,cp):
    rr=post(c,'/recalls',{'product_id':p['product']['id'],'complaint_id':cp['id'],'lot_ids':[l['id']],'reason':'가상 회수 검토','contact':'가상 담당','owner':'QA'},201)
    preview=c.get(f"/ivd/recalls/{rr['id']}/target-preview").json();return post(c,f"/recalls/{rr['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'유효 출고 전표 확인'})

def test_partial_100_40_35_cancel_25_and_idempotency(client):
    c,_=client;p,l,e,dp,r=prepared(c);a=slip(c,r,40,'A');assert slip(c,r,40,'A')['shipment_id']==a['shipment_id'];slip(c,r,41,'A',code=409);slip(c,r,40,'A',customer='다른 거래처',code=409);slip(c,r,0,'zero',code=422)
    slip(c,r,35,'B','거래처 B');slip(c,r,26,'over',code=409);x=cancel(c,r,25);assert cancel(c,r,25)['id']==x['id'];cancel(c,r,24,code=409)
    d=c.get('/ivd/shipping-requests/'+r['id']).json();assert d['state']=='closed' and d['quantity_balance']=={'approved_quantity':100,'effective_shipped_quantity':75,'cancelled_quantity':25,'remaining_quantity':0,'physical_return_quantity':0,'formula':'승인 수량 − 누적 유효 출고 수량 − 취소한 미출고 수량'}
    cp=complaint(c,p,l['number']);rr=recall(c,p,l,cp);assert rr['totals']['target']==75 and sorted(a['target'] for a in rr['accounts'])==[35,40]
    assert len(d['shipment_links'])==2 and all(x['approval_basis']['verification']['result']=='pass' for x in d['shipment_links'])

def test_correction_recall_versions_and_return_are_separate(client):
    c,_=client;p,l,e,dp,r=prepared(c);a=slip(c,r,40,'A');b=slip(c,r,35,'B','거래처 B');cp=complaint(c,p,l['number']);rr=recall(c,p,l,cp);old=rr['revisions'][0]
    au=audit(c,p,cp);f=freeze(c,au);raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    payload={'reviewer':'QA','reason':'입력 오류 35→30 확정','expected_revision':1,'quantity':30,'evidence_ids':[e]}
    path=f"/ivd/shipping-requests/{r['id']}/shipments/{b['shipment_id']}/corrections"
    assert c.post(path,json={**payload,'quantity':100},headers={'Idempotency-Key':'over-fix'}).status_code==409
    fixed=c.post(path,json=payload,headers={'Idempotency-Key':'fix'});assert fixed.status_code==201,fixed.text;assert c.post(path,json=payload,headers={'Idempotency-Key':'fix'}).json()['id']==fixed.json()['id']
    preview=c.get('/ivd/recalls/'+rr['id']+'/target-preview').json();assert preview['changes'][0]['delta']==-5
    current=c.get('/ivd/recalls/'+rr['id']).json();assert current['totals']['target']==75 and current['revisions'][0]==old
    rr=post(c,f"/recalls/{rr['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'입력 정정 차이 검토'});assert rr['totals']['target']==70 and rr['revisions'][0]==old
    account=next(a for a in rr['accounts'] if a['customer']=='거래처 A');rc=receipt(c,rr,account,[e],5,key='physical')
    link=c.post(f"/ivd/shipping-requests/{r['id']}/returns",json={'reviewer':'QA','reason':'기존 실물 회수 연결','receipt_id':rc['id'],'quantity':5},headers={'Idempotency-Key':'return'});assert link.status_code==201,link.text
    d=c.get('/ivd/shipping-requests/'+r['id']).json();assert d['quantity_balance']['effective_shipped_quantity']==70 and d['quantity_balance']['physical_return_quantity']==5 and d['quantity_balance']['remaining_quantity']==30
    assert c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw
    ledger=c.get('/ivd/shipments/'+b['shipment_id']).json();assert [x['quantity'] for x in ledger['history']]==[35,30] and ledger['corrections'][0]['snapshot']['before']['quantity']==35

def approved_new_doc(c,p):
    doc=c.post('/ivd/products/'+p['product']['id']+'/documents',json={'section':'labeling','content':'가상 신규 표시 개정','citation':'가상://new'}).json();work=post(c,f"/packages/{p['id']}/versions",{'documents':{'labeling':doc['id']}},201);m=next(x for x in work['mappings'] if x['section']=='labeling')
    assert c.patch(f"/ivd/packages/{work['id']}/requirements/{m['key']}",json={'reviewer':'QA','rationale':'합성 신규 개정 승인','document_id':doc['id'],'evidence_ids':[x['id'] for x in m['evidence']],'applicability':'applicable','state':'satisfied'}).status_code==200
    return post(c,f"/packages/{work['id']}/complete",{}),doc

def test_actual_day_change_rechecks_remaining_and_preserves_first_basis(client):
    c,_=client;p,l,e=setup(c);policy(c,p);yesterday=date.today()-timedelta(days=1);dp=ready(c,create(c,p,l,effective_from=str(yesterday-timedelta(days=1)),effective_until=str(yesterday)))
    apply(c,dp,l,dp['document_id'],e,work=str(yesterday));r=request(c,p,l,quantity=100,day=yesterday).json();approved(c,r);first=slip(c,r,40,'first',day=yesterday);basis=c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']
    p2,doc=approved_new_doc(c,p);nextplan=ready(c,create(c,p2,l,effective_from=str(date.today())))
    failed=slip(c,r,35,'later',day=date.today(),code=409);assert failed['request']['verifications'][-1]['snapshot']['basis_date']==str(date.today())
    apply(c,nextplan,l,doc['id'],e,previous=c.get('/ivd/lots/'+l['id']+'/document-applications').json()['items'][0]['history'][-1]['id'],key='next-actual')
    r=post(c,f"/shipping-requests/{r['id']}/revise",{'scheduled_on':str(date.today()),'quantity':100,'reason':'잔량 실제 출고일 재검토'});approved(c,r,'reapprove');slip(c,r,35,'later-ok',day=date.today())
    assert c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']==basis

def test_partial_quantities_are_market_separated(client):
    c,_=client;kp,kl,e=setup(c,'COVID','KR');ep=baseline(c,'COVID','EU');el=post(c,'/lots',{'product_id':ep['product']['id'],'market':'EU','number':kl['number'],'package_id':ep['id']},201)
    for p,l,key,qty in [(kp,kl,'KR',40),(ep,el,'EU',35)]:
        policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e,key='actual-'+key);r=request(c,p,l,key=key,quantity=100).json();approved(c,r,key='approve-'+key);slip(c,r,qty,key)
        assert c.get('/ivd/shipping-requests/'+r['id']).json()['quantity_balance']['remaining_quantity']==100-qty

@pytest.mark.parametrize('kind',['two_shipments','ship_and_cancel','same_key_retry'])
def test_real_concurrent_quantity_boundary(monkeypatch,kind):
    from backend import db,main,ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit
    root=Path('reports')/('test-partial-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for module in [ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit]:monkeypatch.setattr(module,'Session',sessions)
    with TestClient(main.app) as c:
        p,l,e,dp,r=prepared(c);barrier=Barrier(2)
        def execute(i):
            barrier.wait(timeout=5)
            if kind=='ship_and_cancel' and i==1:return c.post(f"/ivd/shipping-requests/{r['id']}/cancel-remaining",json={'reviewer':'QA','reason':'동시 잔량 취소','quantity':50},headers={'Idempotency-Key':'race-cancel'})
            key='same' if kind=='same_key_retry' else str(i)
            return c.post(f"/ivd/shipping-requests/{r['id']}/record",json={'reviewer':'QA','reason':'동시 부분 출고','customer':'A','quantity':60 if kind=='same_key_retry' else 70,'slip_no':'RACE-'+key,'line_no':'1','shipped_on':str(date.today())},headers={'Idempotency-Key':key})
        with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(execute,[0,1]))
        if kind=='same_key_retry':assert [x.status_code for x in results]==[201,201] and results[0].json()['shipment_id']==results[1].json()['shipment_id']
        else:assert sorted(x.status_code for x in results)==[201,409],[x.text for x in results]
        b=c.get('/ivd/shipping-requests/'+r['id']).json()['quantity_balance'];assert b['effective_shipped_quantity']+b['cancelled_quantity']+b['remaining_quantity']==100 and b['remaining_quantity']>=0
    engine.dispose()
