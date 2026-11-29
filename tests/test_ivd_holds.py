from datetime import datetime,timezone,date
from pathlib import Path
from uuid import uuid4
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier,Event
import pytest
from sqlalchemy import create_engine
from fastapi.testclient import TestClient
from test_platform import client
from test_ivd_pms import setup,post,complaint,capa
from test_ivd_shipping import policy,request,approved
from test_ivd_distribution import ready,create,apply
from test_ivd_partial_shipping import prepared,slip
from test_ivd_changes import baseline
from test_ivd_audit import audit,freeze

def receive(c,l,e,qty=100,key='stock'):
    return post_key(c,'/inventory/receipts',{'lot_id':l['id'],'warehouse':'가상 창고','location':'A-1','quantity':qty,'evidence_ids':[e],'reason':'합성 입고 확인'},key,201)
def post_key(c,path,body,key,code=200):
    x=c.post('/ivd'+path,json={'reviewer':'QA',**body},headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json().get('detail',x.json())
def hold(c,p,l,cp,key='hold'):
    return post_key(c,'/quality-holds',{'product_id':p['product']['id'],'lot_id':l['id'],'market':p['market'],'source_kind':'complaint','source_id':cp['id'],'reason':'가상 품질 조사 보류','requester':'QA'},key,201)
def apply_hold(c,h):return post(c,'/quality-holds/'+h['id']+'/apply',{'reason':'보류 적용 확정'})
def count(c,pos,e,physical=25,quarantined=25,previous=None,why=''):
    return post(c,f"/inventory/positions/{pos['id']}/quarantine-counts",{'physical_quantity':physical,'quarantine_quantity':quarantined,'previous_id':previous,'confirmed_at':datetime.now(timezone.utc).isoformat(),'evidence_ids':[e],'reason':'합성 실물 격리 확인','investigation_reason':why},201)
def review(c,h,e):return post(c,'/quality-holds/'+h['id']+'/release-review',{'reason':'합성 조사 자료 검토','investigation_result':'가상 포장 조사 완료','difference_disposition':'장부·실물 대사 확인','evidence_ids':[e]})
def release(c,h):return post(c,'/quality-holds/'+h['id']+'/release',{'reason':'근거·수량·증빙 검토 후 해제'})

def test_hiv_stock25_isolation_outbound75_and_recall_link(client):
    c,_=client;p,l,e,dp,r=prepared(c);receive(c,l,e);slip(c,r,40,'A');slip(c,r,35,'B','거래처 B');cp=complaint(c,p,l['number']);h=hold(c,p,l,cp);assert hold(c,p,l,cp)['id']==h['id'];h=apply_hold(c,h);assert h['applied']['shipped']['total']==75
    b=slip(c,r,1,'blocked',code=409);assert h['id'] in b['hold_ids'];pos=h['inventory']['positions'][0];assert pos['book_quantity']==25
    count(c,pos,e);post(c,f"/quality-holds/{h['id']}/confirm-isolation",{'reason':'잔량25 전량 격리 확인'})
    h=post(c,f"/quality-holds/{h['id']}/recall-review",{'reason':'기출고75 검토 의뢰'},201);pv=c.get('/ivd/recalls/'+h['recall_id']+'/target-preview').json();assert sorted(x['target'] for x in pv['snapshot']['targets'])==[35,40]
    post(c,f"/recalls/{h['recall_id']}/confirm-targets",{'expected_fingerprint':pv['fingerprint'],'reason':'기출고 전표 확인'})
    assert c.get('/ivd/inventory/lots/'+l['id']).json()['quarantine_total']==25

def test_inventory_missing_release_blocked_and_zero_opening(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);h=apply_hold(c,hold(c,p,l,cp));assert h['inventory']['status']=='재고 확인 필요'
    x=c.post(f"/ivd/quality-holds/{h['id']}/confirm-isolation",json={'reviewer':'QA','reason':'누락 확인'});assert x.status_code==409 and '재고' in x.json()['detail']['blockers'][0]['reason']
    inv=post_key(c,'/inventory/receipts',{'kind':'opening','lot_id':l['id'],'warehouse':'빈 창고','location':'Z','quantity':0,'evidence_ids':[e],'reason':'실물·장부0 개시 확인'},'zero',201);count(c,inv['positions'][0],e,0,0)
    post(c,f"/quality-holds/{h['id']}/confirm-isolation",{'reason':'빈 재고 확인'});review(c,h,e);assert release(c,h)['state']=='released'

def test_double_holds_no_double_count_release_does_not_unblock_other_hold(client):
    c,_=client;p,l,e,dp,r=prepared(c);receive(c,l,e,20);cp=complaint(c,p,l['number']);h1=apply_hold(c,hold(c,p,l,cp,'one'));h2=apply_hold(c,hold(c,p,l,cp,'two'));count(c,h1['inventory']['positions'][0],e,20,20)
    for h in [h1,h2]:post(c,f"/quality-holds/{h['id']}/confirm-isolation",{'reason':'공유된 실제20 격리 확인'})
    inv=c.get('/ivd/inventory/lots/'+l['id']).json();assert inv['quarantine_total']==20 and len(inv['active_hold_ids'])==2
    review(c,h1,e);release(c,h1);assert h2['id'] in slip(c,r,1,'blocked1',code=409)['hold_ids']
    review(c,h2,e);release(c,h2);assert c.get('/ivd/inventory/lots/'+l['id']).json()['quarantine_total']==0
    assert c.post(f"/ivd/shipping-requests/{r['id']}/record",json={'reviewer':'QA','reason':'옛 승인 사용','quantity':1,'customer':'A','slip_no':'OLD','line_no':'1','shipped_on':str(date.today())},headers={'Idempotency-Key':'old'}).status_code==409
    r=post(c,f"/shipping-requests/{r['id']}/verify",{'reason':'해제 후 문서·증빙 재검증'});approved(c,r,'new-approval');slip(c,r,1,'allowed')

def test_market_separation_and_warehouse_insufficient_quantity(client):
    c,_=client;kp,kl,e=setup(c,'COVID','KR');ep=baseline(c,'COVID','EU');el=post(c,'/lots',{'product_id':ep['product']['id'],'market':'EU','number':kl['number'],'package_id':ep['id']},201)
    requests={}
    for p,l,key in [(kp,kl,'KR'),(ep,el,'EU')]:
        policy(c,p);dp=ready(c,create(c,p,l));apply(c,dp,l,dp['document_id'],e,key='actual-'+key);r=request(c,p,l,key=key,quantity=100).json();approved(c,r,key='approve-'+key);receive(c,l,e,10,'inventory-'+key);requests[key]=r
    h=apply_hold(c,hold(c,kp,kl,complaint(c,kp,kl['number'])));assert h['id'] in slip(c,requests['KR'],1,'kr-deny',code=409)['hold_ids']
    slip(c,requests['EU'],1,'eu-ok');assert c.get('/ivd/inventory/lots/'+el['id']).json()['book_total']==9
    slip(c,requests['EU'],10,'eu-over',code=409)

def test_quarantine_correction_release_snapshot_and_frozen_zip(client):
    c,_=client;p,l,e=setup(c);receive(c,l,e,25);cp=complaint(c,p,l['number']);h=apply_hold(c,hold(c,p,l,cp));pos=h['inventory']['positions'][0];inv=count(c,pos,e,24,24,why='합성 실물1 차이 조사');post(c,f"/quality-holds/{h['id']}/confirm-isolation",{'reason':'실물24 격리, 차이 조사 중'})
    review(c,h,e);x=c.post(f"/ivd/quality-holds/{h['id']}/release",json={'reviewer':'QA','reason':'차이 미해결'});assert x.status_code==409 and any('차이' in b['reason'] for b in x.json()['detail']['blockers'])
    a=audit(c,p,cp);f=freeze(c,a);raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    post_key(c,f"/inventory/positions/{pos['id']}/adjustments",{'expected_version':pos['version'],'quantity':24,'evidence_ids':[e],'reason':'조사 근거로 장부1 정정'},'fix',201)
    inv=count(c,pos,e,24,24,previous=inv['positions'][0]['count_id']);review(c,h,e);released=release(c,h);assert released['release_decision']['evidence'][0]['revision']==1 and released['state']=='released'
    assert len(inv['positions'][0]['history'])==2 and c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw

@pytest.mark.parametrize('winner',['hold','shipment'])
def test_real_ship_hold_order_is_serialized(monkeypatch,winner):
    from backend import db,main,ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit,ivd_holds
    root=Path('reports')/('test-hold-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for module in [ivd,ivd_pms,ivd_changes,ivd_distribution,ivd_shipping,ivd_recall,ivd_audit,ivd_holds]:monkeypatch.setattr(module,'Session',sessions)
    with TestClient(main.app) as c:
        p,l,e,dp,r=prepared(c);receive(c,l,e,100);h=hold(c,p,l,complaint(c,p,l['number']));entered=Event();contender=Event();original=ivd_holds.lock_lot;calls=[0]
        def coordinated(s,id):
            calls[0]+=1
            if calls[0]==2:contender.set()
            result=original(s,id)
            if calls[0]==1:entered.set();assert contender.wait(5)
            return result
        # The contender signals at its first product-lock attempt, before SQLite waits.
        from sqlalchemy import event as sql_event
        def observe(conn,cursor,statement,parameters,context,executemany):
            if entered.is_set() and statement.lstrip().upper().startswith('UPDATE IVD_PRODUCTS'):contender.set()
        sql_event.listen(engine,'before_cursor_execute',observe);monkeypatch.setattr(ivd_holds,'lock_lot',coordinated)
        def ship():return c.post(f"/ivd/shipping-requests/{r['id']}/record",json={'reviewer':'QA','reason':'동시 출고','quantity':40,'customer':'A','slip_no':'RACE','line_no':'1','shipped_on':str(date.today())},headers={'Idempotency-Key':'race'})
        def hold_apply():return c.post(f"/ivd/quality-holds/{h['id']}/apply",json={'reviewer':'QA','reason':'동시 보류'})
        with ThreadPoolExecutor(max_workers=2) as pool:
            first=pool.submit(hold_apply if winner=='hold' else ship);assert entered.wait(5)
            second=pool.submit(ship if winner=='hold' else hold_apply);a=first.result(timeout=10);b=second.result(timeout=10)
        ship_response=b if winner=='hold' else a;assert ship_response.status_code==(409 if winner=='hold' else 201),ship_response.text
        state=c.get('/ivd/quality-holds/'+h['id']).json();assert state['applied']['shipped']['total']==(0 if winner=='hold' else 40)
        monkeypatch.setattr(ivd_holds,'lock_lot',original)
        assert h['id'] in slip(c,r,1,'later',code=409)['hold_ids']
    engine.dispose()

def test_hold_blocks_legacy_csv_bypass(client):
    from test_ivd_recall import csv_bytes
    c,_=client;p,l,e=setup(c);h=apply_hold(c,hold(c,p,l,complaint(c,p,l['number'])))
    preview=c.post('/ivd/shipments/preview',files={'file':('bypass.csv',csv_bytes(p,l))}).json()
    assert not preview['can_import'] and h['id'] in str(preview['errors'])

@pytest.mark.parametrize('kind',['capa','signal'])
def test_hold_reuses_capa_or_signal_source(client,kind):
    from backend.ivd_trend_models import TrendRule,QualitySignal
    from backend import ivd
    c,sessions=client;p,l,e=setup(c);cp=complaint(c,p,l['number'])
    if kind=='capa':source=capa(c,cp)['id']
    else:
        with sessions() as s:
            s.add(TrendRule(id='hold-rule',code='HOLD-DEMO',version=1,definition={}));s.flush();s.add(QualitySignal(id='hold-signal',rule_id='hold-rule',product_id=p['product']['id'],market=p['market'],signature='hold-signal-signature',snapshot={'aggregation':{'lots':[{'id':l['id']}],'incident_ids':[cp['id']]}},status='pending',created_at=ivd.now()));s.commit()
        source='hold-signal'
    h=post_key(c,'/quality-holds',{'product_id':p['product']['id'],'lot_id':l['id'],'market':p['market'],'source_kind':kind,'source_id':source,'reason':'기존 근거 재사용','requester':'QA'},'source',201)
    assert h['source_id']==source and apply_hold(c,h)['state']=='applied'
