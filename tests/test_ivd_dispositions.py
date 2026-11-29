import json
from datetime import datetime,timezone
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from pathlib import Path
from uuid import uuid4
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from test_platform import client
from test_ivd_holds import receive,hold,apply_hold,count,review,release,post_key
from test_ivd_pms import setup,complaint,post
from test_ivd_partial_shipping import prepared,slip
from test_ivd_distribution import apply
from test_ivd_shipping import approved
from test_ivd_audit import audit,freeze

AUTH={'Authorization':'Bearer test-qa'}
@pytest.fixture(autouse=True)
def qa_accounts(monkeypatch):monkeypatch.setenv('IVD_QA_TOKENS',json.dumps({'test-qa':'서버 QA'}))
def quarantined(c,quantity=25):
    p,l,e,dp,r=prepared(c);receive(c,l,e,quantity);cp=complaint(c,p,l['number']);h=apply_hold(c,hold(c,p,l,cp));count(c,h['inventory']['positions'][0],e,quantity,quantity);h=post(c,f"/quality-holds/{h['id']}/confirm-isolation",{'reason':'전량 격리 확인'});return p,l,e,dp,r,cp,h
def request(c,h,e,quantity=10,kind='destroy',key=None):
    b={'reviewer':'요청자','position_id':h['inventory']['positions'][0]['id'],'product_id':h['product_id'],'lot_id':h['lot_id'],'market':h['market'],'hold_id':h['id'],'kind':kind,'quantity':quantity,'requester':'요청자','evidence_ids':[e],'reason':'합성 처분 요청'}
    x=c.post('/ivd/dispositions',json=b,headers={'Idempotency-Key':key or uuid4().hex});assert x.status_code==201,x.text;return x.json()
def submit(c,d):return post(c,f"/dispositions/{d['id']}/submit",{'reason':'검토 요청'})
def approve(c,d,code=200,headers=AUTH):
    x=c.post(f"/ivd/dispositions/{d['id']}/approve",json={'reviewer':'위조 QA 이름','reason':'격리 수량·근거 검토'},headers=headers);assert x.status_code==code,x.text;return x.json()
def execute(c,d,e,q,key=None,previous=None,code=201,**extra):
    current=c.get('/ivd/dispositions/'+d['id']).json();when=(current['approval'] or {}).get('decided_at',datetime.now(timezone.utc).isoformat())
    b={'reviewer':'실행 확인자','quantity':q,'executed_at':when,'evidence_ids':[e],'reason':'합성 실행 증빙 확인','previous_id':previous,**extra};headers={'Idempotency-Key':key or uuid4().hex,**AUTH}
    x=c.post(f"/ivd/dispositions/{d['id']}/executions",json=b,headers=headers);assert x.status_code==code,x.text;return x.json()

def test_qa_required_partial_execution_reservation_and_idempotency(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c);d=request(c,h,e,key='same');assert request(c,h,e,key='same')['id']==d['id']
    execute(c,d,e,1,code=409);submit(c,d);approve(c,d,403,{});a=approve(c,d);assert a['approval']['reviewer']=='서버 QA' and a['balance']['additional_disposable_quantity']==15
    first=execute(c,d,e,4,'first');assert first['disposition']['balance']['book_quantity']==21 and first['disposition']['balance']['reserved_unexecuted_quantity']==6
    assert execute(c,d,e,4,'first')['execution_id']==first['execution_id'];execute(c,d,e,5,'first',code=409)
    done=execute(c,d,e,6);assert done['disposition']['state']=='completed' and done['disposition']['balance']['current_quarantine_quantity']==15
    execute(c,d,e,1,code=409);assert h['id'] in slip(c,r,1,'held',code=409)['hold_ids']

def test_cancel_unexecuted_reservation_and_release_blocked_until_cancel(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c);d=request(c,h,e);submit(c,d);approve(c,d);review(c,h,e)
    x=c.post(f"/ivd/quality-holds/{h['id']}/release",json={'reviewer':'QA','reason':'미실행 남음'});assert x.status_code==409 and d['id'] in str(x.json())
    d=post(c,f"/dispositions/{d['id']}/cancel",{'reason':'실행 전 취소'});assert d['balance']['additional_disposable_quantity']==25
    execute(c,d,e,1,code=409);review(c,h,e);assert release(c,h)['state']=='released'

def test_execution_correction_preserves_original_and_frozen_zip(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c);d=request(c,h,e);submit(c,d);approve(c,d);x=execute(c,d,e,10);f=freeze(c,audit(c,p,cp));raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    y=execute(c,d,e,8,previous=x['execution_id']);dd=y['disposition'];assert dd['balance']['book_quantity']==17 and dd['balance']['reserved_unexecuted_quantity']==2
    assert len(dd['executions'])==2 and dd['executions'][0]['effective'] is False and dd['executions'][0]['quantity']==10
    assert c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw
    assert any(n['kind']=='disposition' for n in c.get('/ivd/audit-packages/'+f['id']).json()['snapshot']['timeline'])
    import io,zipfile
    from backend.audit_zip import bundle
    snap=c.get('/ivd/audit-packages/'+f['id']).json()['snapshot']
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        summary=archive.read('summary.md').decode('utf-8');assert '격리 재고 처분' in summary and x['execution_id'] in summary and '서버 QA' in summary
    legacy={k:v for k,v in snap.items() if k!='export_schema_version'};legacy_raw,_=bundle(legacy)
    with zipfile.ZipFile(io.BytesIO(legacy_raw)) as archive:assert '## 격리 재고 처분' not in archive.read('summary.md').decode('utf-8')

def test_document_rework_keeps_stock_and_other_hold_blocks_shipping(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c,15);other=apply_hold(c,hold(c,p,l,cp,'other'));post(c,f"/quality-holds/{other['id']}/confirm-isolation",{'reason':'공유 격리'})
    d=request(c,h,e,15,'document_rework');submit(c,d);approve(c,d)
    current=c.get('/ivd/lots/'+l['id']+'/document-applications').json()['items'][0]['actual']
    execute(c,d,e,15,code=409,document_id=dp['document_id'],application_id=current['id'])
    new=apply(c,dp,l,dp['document_id'],e,previous=current['id'],key='replacement')
    done=execute(c,d,e,15,document_id=dp['document_id'],application_id=new['id']);assert done['disposition']['balance']['book_quantity']==15 and done['disposition']['balance']['current_quarantine_quantity']==15
    review(c,h,e);release(c,h);assert other['id'] in slip(c,r,1,'other-held',code=409)['hold_ids']
    review(c,other,e);release(c,other);slip(c,r,1,'old-approval',code=409)
    r=post(c,f"/shipping-requests/{r['id']}/verify",{'reason':'文書与解除重新確認'});approved(c,r,'after-release');slip(c,r,1,'reapproved')

def test_reserved_quantity_cannot_be_removed_by_manual_count(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c);d=request(c,h,e,20);submit(c,d);approve(c,d);pos=h['inventory']['positions'][0]
    x=c.post(f"/ivd/inventory/positions/{pos['id']}/quarantine-counts",json={'reviewer':'QA','physical_quantity':25,'quarantine_quantity':5,'previous_id':pos['count_id'],'confirmed_at':datetime.now(timezone.utc).isoformat(),'evidence_ids':[e],'reason':'예약 무시 시도'});assert x.status_code==409

def test_actual_concurrent_disposition_approvals_do_not_overreserve(monkeypatch):
    from backend import db,main,ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions
    root=Path('reports')/('test-disposition-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for m in [ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions]:monkeypatch.setattr(m,'Session',sessions)
    with TestClient(main.app) as c:
        p,l,e,dp,r,cp,h=quarantined(c,20);ds=[request(c,h,e,15),request(c,h,e,15)]
        for d in ds:submit(c,d)
        barrier=Barrier(2)
        def run(d):
            barrier.wait(timeout=5);return c.post(f"/ivd/dispositions/{d['id']}/approve",json={'reviewer':'QA','reason':'동시 예약'},headers=AUTH)
        with ThreadPoolExecutor(max_workers=2) as pool:responses=list(pool.map(run,ds))
        assert sorted(x.status_code for x in responses)==[200,409]
        b=c.get('/ivd/inventory/positions/'+ds[0]['position_id']+'/disposition-balance').json();assert b['reserved_unexecuted_quantity']==15 and b['additional_disposable_quantity']==5
        winner=next(x.json() for x in responses if x.status_code==200);cancel=post(c,f"/dispositions/{winner['id']}/cancel",{'reason':'예약 취소'});assert cancel['balance']['additional_disposable_quantity']==20
    engine.dispose()

@pytest.mark.parametrize('mode',['execution_cancel','approval_release'])
def test_disposition_and_release_share_the_same_transaction_lock(monkeypatch,mode):
    from backend import db,main,ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions
    root=Path('reports')/('test-disposition-race-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for m in [ivd,ivd_changes,ivd_pms,ivd_recall,ivd_distribution,ivd_shipping,ivd_holds,ivd_dispositions]:monkeypatch.setattr(m,'Session',sessions)
    with TestClient(main.app) as c:
        p,l,e,dp,r,cp,h=quarantined(c,20);d=request(c,h,e,10);submit(c,d)
        if mode=='execution_cancel':approve(c,d)
        else:review(c,h,e)
        gate=Barrier(2)
        def first():
            gate.wait(timeout=5)
            if mode=='execution_cancel':return c.post(f"/ivd/dispositions/{d['id']}/executions",json={'reviewer':'QA','quantity':4,'executed_at':datetime.now(timezone.utc).isoformat(),'evidence_ids':[e],'reason':'동시 실행 확인'},headers={'Idempotency-Key':'race'})
            return c.post(f"/ivd/dispositions/{d['id']}/approve",json={'reviewer':'QA','reason':'동시 예약'},headers=AUTH)
        def second():
            gate.wait(timeout=5)
            path=f"/dispositions/{d['id']}/cancel" if mode=='execution_cancel' else f"/quality-holds/{h['id']}/release"
            return c.post('/ivd'+path,json={'reviewer':'QA','reason':'동시 취소 또는 해제'})
        with ThreadPoolExecutor(max_workers=2) as pool:
            af=pool.submit(first);bf=pool.submit(second);a,b=af.result(timeout=15),bf.result(timeout=15)
        state=c.get('/ivd/dispositions/'+d['id']).json()
        if mode=='execution_cancel':
            assert a.status_code in [201,409] and b.status_code==200
            assert state['state']=='cancelled' and state['balance']['reserved_unexecuted_quantity']==0
            assert state['balance']['book_quantity']==20-state['executed_quantity']
        else:
            assert sorted([a.status_code,b.status_code])==[200,409]
            hs=c.get('/ivd/quality-holds/'+h['id']).json()['state']
            assert (hs=='released' and state['state']=='pending') or (hs=='release_review' and state['state']=='approved')
    engine.dispose()

def test_supplier_return_and_correction_require_qa_and_proof(client):
    c,_=client;p,l,e,dp,r,cp,h=quarantined(c);d=request(c,h,e,5,'supplier_return');submit(c,d);approve(c,d)
    x=execute(c,d,e,5);assert x['disposition']['balance']['book_quantity']==20 and x['disposition']['balance']['executed_by_type']['supplier_return']==5
    b={'reviewer':'가짜 QA','quantity':4,'previous_id':x['execution_id'],'executed_at':x['disposition']['approval']['decided_at'],'evidence_ids':[e],'reason':'정정 근거'}
    assert c.post(f"/ivd/dispositions/{d['id']}/executions",json=b,headers={'Idempotency-Key':'no-auth'}).status_code==403
    b['previous_id']=None;b['evidence_ids']=[]
    assert c.post(f"/ivd/dispositions/{d['id']}/executions",json=b,headers={'Idempotency-Key':'no-proof',**AUTH}).status_code==422
    b['evidence_ids']=[e];b['previous_id']=x['execution_id'];b['executed_at']='2026-01-01T00:00:00+00:00'
    assert c.post(f"/ivd/dispositions/{d['id']}/executions",json=b,headers={'Idempotency-Key':'pre-approval',**AUTH}).status_code==422
