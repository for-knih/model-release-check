from datetime import date,timedelta
from uuid import uuid4
import json
import pytest
from test_platform import client
from test_ivd_dispositions import quarantined,request as disposition,submit,approve as approve_disposition,execute,AUTH,qa_accounts
from test_ivd_distribution import apply,create,ready
from test_ivd_shipping import approved
from test_ivd_partial_shipping import slip,approved_new_doc
from test_ivd_holds import hold,apply_hold
from test_ivd_pms import post
from test_ivd_audit import audit,freeze

def prepared(c):
    p,l,e,dp,old,cp,h=quarantined(c,25);d=disposition(c,h,e);submit(c,d);approve_disposition(c,d);execute(c,d,e,10)
    h=c.get('/ivd/quality-holds/'+h['id']).json();d=disposition(c,h,e,15,'document_rework');submit(c,d);approve_disposition(c,d)
    current=c.get('/ivd/lots/'+l['id']+'/document-applications').json()['items'][0]['actual'];a=apply(c,dp,l,dp['document_id'],e,current['id'],'replace');x=execute(c,d,e,15,document_id=dp['document_id'],application_id=a['id'])
    return p,l,e,dp,old,cp,h,a,x['execution_id']
def unit(c,h,e,qty=12,identified=True,key=None):
    return post_key(c,'/storage-units',{'position_id':h['inventory']['positions'][0]['id'],'code':'UNIT-'+uuid4().hex[:8],'quantity':qty,'identified':identified,'evidence_ids':[e],'reason':'실물 보관 단위 구분 확인'},key,201)
def post_key(c,path,body,key=None,code=200,qa=False):
    r=c.post('/ivd'+path,json={'reviewer':'QA',**body},headers={'Idempotency-Key':key or uuid4().hex,**(AUTH if qa else {})});assert r.status_code==code,r.text;return r.json().get('detail',r.json())
def correction(c,u,e,a,x,qty=12,previous=None,code=201):
    return post_key(c,f"/storage-units/{u['id']}/corrections",{'execution_id':x,'quantity':qty,'document_id':a['snapshot']['actual_document']['id'],'application_id':a['id'],'evidence_ids':[e],'reason':'구분된 단위의 문서 교체 실물 확인','previous_id':previous},code=code)
def release_request(c,u,cr,e,qty=12,key=None):return post_key(c,'/partial-releases',{'unit_id':u['id'],'correction_id':cr['id'],'quantity':qty,'evidence_ids':[e],'reason':'해당 단위만 부분 해제 요청','requester':'가상 요청자','basis_date':str(date.today())},key,201)
def approve(c,r,code=200):return post_key(c,f"/partial-releases/{r['id']}/approve",{'reason':'범위·수량·증빙 QA 검토'},qa=True,code=code)
def ship_request(c,p,l,r,qty=12,day=None,code=201):return post_key(c,'/shipping-requests',{'product_id':p['product']['id'],'lot_id':l['id'],'market':p['market'],'quantity':qty,'release_approval_id':r['id'],'scheduled_on':str(day or date.today()),'requester':'출고 요청자'},code=code)

def test_hiv_partial12_ship8_available4_quarantine3_and_old_zip(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);unit(c,h,e,3,False);cr=correction(c,u,e,a,x);r=release_request(c,u,cr,e,key='release-key')
    assert release_request(c,u,cr,e,key='release-key')['id']==r['id'];ship_request(c,p,l,r,code=409)
    r=approve(c,r);assert approve(c,r)['id']==r['id'];f=freeze(c,audit(c,p,cp));raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    sr=ship_request(c,p,l,r);approved(c,sr,'ship-approval');out=slip(c,sr,8,'released-eight')
    d=c.get('/ivd/lots/'+l['id']+'/partial-release-summary').json();assert (d['book_quantity'],d['available_quantity'],d['quarantined_quantity'])==(7,4,3)
    assert (d['confirmed_work_quantity'],d['approved_release_quantity'],d['released_shipped_quantity'])==(12,12,8)
    ship_request(c,p,l,r,5,code=409);slip(c,sr,5,'over-available',code=409)
    ledger=c.get('/ivd/shipments/'+out['shipment_id']).json()['authorization']['snapshot'];assert ledger['release_approval_id']==r['id'] and ledger['partial_release_basis']['execution_id']==x
    assert c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw

def test_mixed_unit_and_corrected_scope_overrun_are_rejected(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e,15,False)
    correction(c,u,e,a,x,16,code=409);cr=correction(c,u,e,a,x,12);r=release_request(c,u,cr,e);assert '재고 구분' in str(approve(c,r,409))
    post_key(c,f"/storage-units/{u['id']}/identify",{'reason':'혼재 해소 후 구분 표찰 확인','evidence_ids':[e]},qa=True)
    over=release_request(c,u,cr,e,13);assert '수량 초과' in str(approve(c,over,409));approve(c,r)

def test_second_active_hold_prevents_release_and_new_hold_requarantines(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);cr=correction(c,u,e,a,x);r=release_request(c,u,cr,e)
    other=apply_hold(c,hold(c,p,l,cp,'second'));assert other['id'] in str(approve(c,r,409))
def test_new_hold_requarantines_released_units_and_blocks_shipment(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c)
    u=unit(c,h,e);cr=correction(c,u,e,a,x);r=approve(c,release_request(c,u,cr,e));sr=ship_request(c,p,l,r);approved(c,sr,'new-request')
    other=apply_hold(c,hold(c,p,l,cp,'third'));assert other['id'] in slip(c,sr,1,'new-hold-deny',code=409)['hold_ids']
    rr=c.get('/ivd/partial-releases/'+r['id']).json();assert rr['state']=='needs_review' and rr['unit']['available']==0 and rr['unit']['quarantined']==12

def test_document_change_moves_remaining_to_review_and_preserves_slip(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);cr=correction(c,u,e,a,x);r=approve(c,release_request(c,u,cr,e));sr=ship_request(c,p,l,r);approved(c,sr,'release-shipping');first=slip(c,sr,8,'first-eight');before=c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']
    boundary=date.fromisoformat(dp['definition']['effective_until'])+timedelta(days=1)
    newpkg,newdoc=approved_new_doc(c,p);newplan=ready(c,create(c,newpkg,l,effective_from=str(boundary),effective_until=str(boundary+timedelta(days=30))))
    sr=post(c,f"/shipping-requests/{sr['id']}/revise",{'scheduled_on':str(boundary),'quantity':12,'reason':'표시사항 발효 경계 검토'})
    assert sr['state']=='hold' and sr['verifications'][-1]['snapshot']['partial_release']['changes']
    rr=c.get('/ivd/partial-releases/'+r['id']).json();assert rr['state']=='needs_review' and rr['unit']['available']==0
    assert c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']==before

@pytest.mark.parametrize('mode',['two_releases','hold_first','shipment_first'])
def test_concurrent_partial_release_and_new_hold_shipping_boundary(monkeypatch,mode):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier,Event,get_ident
    from pathlib import Path
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine
    from backend import db,main,ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions,ivd_partial_releases,ivd_audit
    root=Path('reports')/('test-partial-release-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for m in [ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions,ivd_partial_releases,ivd_audit]:monkeypatch.setattr(m,'Session',sessions)
    with TestClient(main.app) as c:
        p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);cr=correction(c,u,e,a,x)
        if mode=='two_releases':
            rs=[release_request(c,u,cr,e,8),release_request(c,u,cr,e,8)];gate=Barrier(2)
            def run(r):
                gate.wait(timeout=5);return c.post('/ivd/partial-releases/'+r['id']+'/approve',json={'reviewer':'QA','reason':'동시 해제 승인'},headers=AUTH)
            with ThreadPoolExecutor(max_workers=2) as pool:responses=list(pool.map(run,rs))
            assert sorted(r.status_code for r in responses)==[200,409]
            summary=c.get('/ivd/lots/'+l['id']+'/partial-release-summary').json();assert summary['available_quantity']==8 and summary['quarantined_quantity']==7
        else:
            r=approve(c,release_request(c,u,cr,e));sr=ship_request(c,p,l,r);approved(c,sr,'race-shipping');new=hold(c,p,l,cp,'racing-hold');entered=Event();contender=Event();owner=[None];original=ivd_distribution.product_lock
            def coordinated(s,id):
                thread=get_ident()
                if owner[0] is not None and owner[0]!=thread:contender.set()
                original(s,id)
                if owner[0] is None:owner[0]=thread;entered.set();assert contender.wait(5)
            monkeypatch.setattr(ivd_distribution,'product_lock',coordinated)
            def ship():return c.post('/ivd/shipping-requests/'+sr['id']+'/record',json={'reviewer':'QA','reason':'동시 출고','quantity':8,'customer':'A','slip_no':'RACE','line_no':'1','shipped_on':str(date.today())},headers={'Idempotency-Key':'race-slip'})
            def hold_apply():return c.post('/ivd/quality-holds/'+new['id']+'/apply',json={'reviewer':'QA','reason':'동시 신규 보류'})
            with ThreadPoolExecutor(max_workers=2) as pool:
                af=pool.submit(hold_apply if mode=='hold_first' else ship);assert entered.wait(5);bf=pool.submit(ship if mode=='hold_first' else hold_apply);aa,bb=af.result(timeout=15),bf.result(timeout=15)
            ship_response=bb if mode=='hold_first' else aa;assert ship_response.status_code==(409 if mode=='hold_first' else 201),ship_response.text
            summary=c.get('/ivd/lots/'+l['id']+'/partial-release-summary').json();assert summary['available_quantity']==0 and summary['quarantined_quantity']==(15 if mode=='hold_first' else 7)
            assert summary['releases'][0]['state']=='needs_review'
    engine.dispose()

def test_partial_shipment_correction_updates_unit_and_preserves_original(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);cr=correction(c,u,e,a,x);r=approve(c,release_request(c,u,cr,e));sr=ship_request(c,p,l,r);approved(c,sr,'correct-shipping');first=slip(c,sr,8,'first');old_basis=c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']
    post_key(c,f"/shipping-requests/{sr['id']}/shipments/{first['shipment_id']}/corrections",{'expected_revision':1,'quantity':7,'reason':'전표 입력 오류 수량 정정','evidence_ids':[e]},code=201)
    summary=c.get('/ivd/lots/'+l['id']+'/partial-release-summary').json();assert (summary['available_quantity'],summary['quarantined_quantity'],summary['book_quantity'])==(5,3,8)
    assert c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']==old_basis

def test_new_application_requires_unit_reconfirmation_qa_and_new_shipping_approval(client):
    c,_=client;p,l,e,dp,old,cp,h,a,x=prepared(c);u=unit(c,h,e);cr=correction(c,u,e,a,x);r=release_request(c,u,cr,e)
    assert c.post('/ivd/partial-releases/'+r['id']+'/approve',json={'reviewer':'QA','reason':'위조 이름'}).status_code==403
    r=approve(c,r);sr=ship_request(c,p,l,r);approved(c,sr,'initial-qa');first=slip(c,sr,8,'initial8');old_basis=c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']
    next_actual=apply(c,dp,l,dp['document_id'],e,a['id'],'new-confirmation')
    scope=correction(c,u,e,next_actual,x,4,cr['id']);rr=c.get('/ivd/partial-releases/'+r['id']).json();assert rr['state']=='needs_review' and rr['unit']['available']==0
    reapproved=post_key(c,f"/partial-releases/{r['id']}/revalidate",{'correction_id':scope['id'],'basis_date':str(date.today()),'evidence_ids':[e],'reason':'잔량4의 새 적용·범위 확인'},qa=True);assert reapproved['available_quantity']==4
    sr=post(c,f"/shipping-requests/{sr['id']}/verify",{'reason':'새 QA 해제 근거 재검증'});approved(c,sr,'new-qa');slip(c,sr,4,'final4')
    summary=c.get('/ivd/lots/'+l['id']+'/partial-release-summary').json();assert (summary['book_quantity'],summary['available_quantity'],summary['quarantined_quantity'])==(3,0,3)
    assert c.get('/ivd/shipments/'+first['shipment_id']).json()['authorization']==old_basis
