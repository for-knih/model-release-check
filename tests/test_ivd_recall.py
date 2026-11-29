from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4
from pathlib import Path
import csv,io
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine,select,update
from sqlalchemy.exc import IntegrityError
from backend import db,main,ivd,ivd_pms as pms,ivd_recall as recall
from backend.ivd_recall_models import RecallAccount
from test_platform import client
from test_ivd_pms import setup,complaint,capa

def post(c,path,body=None,code=200):
    r=c.post('/ivd'+path,json={'reviewer':'QA',**(body or {})});assert r.status_code==code,r.text;return r.json()
def csv_bytes(p,lot,quantities=(60,40)):
    out=io.StringIO();w=csv.writer(out);w.writerow(recall.HEADERS)
    for i,q in enumerate(quantities):w.writerow([p['product']['id'],lot['number'],f'가상 거래처 {i+1}',p['market'],str(pms.today()),q,'SLIP-TEST',i+1])
    return out.getvalue().encode('utf-8-sig')
def upload(c,content):
    preview=c.post('/ivd/shipments/preview',files={'file':('shipping.csv',content)}).json()
    r=c.post('/ivd/shipments/import',files={'file':('shipping.csv',content)},data={'expected_hash':preview['file_hash'],'reviewer':'QA'})
    return preview,r
def prepared(c):
    p,lot,e=setup(c);cp=complaint(c,p,lot['number']);ca=capa(c,cp);data=csv_bytes(p,lot);_,r=upload(c,data);assert r.status_code==201,r.text
    r=post(c,'/recalls',{'product_id':p['product']['id'],'complaint_id':cp['id'],'capa_id':ca['id'],'lot_ids':[lot['id']],'reason':'가상 이전 설명서 로트 확인','contact':'가상 담당 000-0000','owner':'QA'},201)
    preview=c.get('/ivd/recalls/'+r['id']+'/target-preview').json()
    d=post(c,f"/recalls/{r['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'원장 확인'})
    return p,lot,e,cp,ca,d,data
def receipt(c,d,a,e,physical,onsite=0,key=None,previous=None,code=201):
    r=c.post(f"/ivd/recalls/{d['id']}/receipts",json={'reviewer':'QA','account_id':a['id'],'physical':physical,'onsite':onsite,'evidence_ids':e,'reason':'가상 확인·정정','previous_id':previous},headers={'Idempotency-Key':key or uuid4().hex});assert r.status_code==code,r.text;return r.json()
def notify_reply(c,d,e,reply=True):
    for p in d['partners']:
        post(c,f"/recalls/{d['id']}/partners/{p['id']}/notification",{'revision_id':d['latest_revision_id'],'notified_on':str(pms.today()),'response_due':str(pms.today()),'owner':'가상 담당','evidence_ids':[e]})
        if reply:post(c,f"/recalls/{d['id']}/partners/{p['id']}/response",{'revision_id':d['latest_revision_id'],'responded_on':str(pms.today()),'content':'가상 확인 회신','owner':'가상 거래처','evidence_ids':[e]})

def test_csv_preview_errors_duplicate_file_and_original_after_correction(client):
    c,_=client;p,lot,e=setup(c);data=csv_bytes(p,lot);preview,r=upload(c,data);assert preview['can_import'] and r.json()['created_count']==2
    preview,r=upload(c,data);assert len(preview['duplicates'])==2 and r.json()['created_count']==0
    row=c.get('/ivd/shipments').json()[0];post(c,f"/shipments/{row['id']}/corrections",{'quantity':75,'expected_version':1,'reason':'출고 수량 정정'})
    assert upload(c,data)[1].json()['created_count']==0
    invalid=data.decode('utf-8-sig').splitlines();invalid[2]=invalid[1];invalid='\n'.join(invalid).encode()
    preview,r=upload(c,invalid);assert not preview['can_import'] and preview['errors'][0]['row']==3 and r.status_code==422
    bad=b'product_id,lot_number,customer,market,shipped_on,quantity,slip_no,line_no\nWRONG,L,C,EU,invalid,-1,S,1\n'
    assert len(upload(c,bad)[0]['errors'][0]['reasons'])>=3

def test_other_product_lot_rejected_and_notice_does_not_notify(client):
    c,_=client;p,lot,e,cp,ca,d,_=prepared(c);other,l2,_=setup(c,'COVID','KR')
    post(c,'/recalls',{'product_id':p['product']['id'],'complaint_id':cp['id'],'lot_ids':[l2['id']],'reason':'잘못된 로트','contact':'가상 연락처','owner':'QA'},422)
    post(c,'/recalls',{'product_id':p['product']['id'],'complaint_id':cp['id'],'lot_ids':[lot['id']],'markets':['KR'],'reason':'잘못된 시장','contact':'가상 연락처','owner':'QA'},422)
    notice=c.get(f"/ivd/recalls/{d['id']}/partners/{d['partners'][0]['id']}/notice")
    assert notice.status_code==200 and '가상 제품 · 검토용 예시' in notice.text and '미기재' in notice.text
    assert c.get('/ivd/recalls/'+d['id']).json()['partners'][0]['notification'] is None

def test_partial_receipts_corrections_and_replay(client):
    c,sessions=client;_,_,e,_,_,d,_=prepared(c);a=d['accounts'][0]
    x=receipt(c,d,a,[e],10,key='same');assert receipt(c,d,a,[e],10,key='same')==x
    receipt(c,d,a,[e],11,key='same',code=409)
    receipt(c,d,a,[e],10,onsite=5)
    receipt(c,d,a,[e],7,previous=x['id'])
    receipt(c,d,a,[e],6,previous=x['id'],code=409)
    now=c.get('/ivd/recalls/'+d['id']).json();got=next(x for x in now['accounts'] if x['id']==a['id']);assert (got['physical'],got['onsite'])==(17,5)
    receipt(c,d,a,[e],a['target'],code=409)
    with sessions() as s:
        with pytest.raises(IntegrityError):s.execute(update(RecallAccount).where(RecallAccount.id==a['id']).values(physical=a['target']+1));s.commit()

def test_target_revision_preserved_after_shipping_change_and_old_notice_stale(client):
    c,_=client;_,_,e,_,_,d,_=prepared(c);notify_reply(c,d,e)
    before=d['revisions'][0];a=d['accounts'][0];receipt(c,d,a,[e],5)
    row=next(x for x in c.get('/ivd/shipments').json() if x['customer']==a['customer']);post(c,f"/shipments/{row['id']}/corrections",{'expected_version':1,'quantity':row['quantity']+20,'reason':'전표 수량 정정'})
    preview=c.get('/ivd/recalls/'+d['id']+'/target-preview').json();assert preview['shipping_changed'] and preview['changes'][0]['delta']==20
    d2=post(c,f"/recalls/{d['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'정정 차이 검토'})
    assert d2['totals']['target']==120 and d2['totals']['physical']==5 and d2['revisions'][0]==before
    assert d2['revision_differences'][0]['changes'][0]['delta']==20
    assert any('미회신' in b['reason'] for b in d2['blockers'])
    assert post(c,f"/recalls/{d['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'재전송'})['latest_version']==2

def test_closure_blockers_exception_and_separate_capa_effectiveness(client):
    c,_=client;_,_,e,_,ca,d,_=prepared(c)
    post(c,f"/recalls/{d['id']}/start-closure-review")
    blocked=post(c,f"/recalls/{d['id']}/close",{'confirmed':True,'reason':'미완료 확인'},409)
    assert any('미회신' in b['reason'] for b in blocked['detail']['blockers'])
    notify_reply(c,d,e)
    for a in d['accounts']:
        receipt(c,d,a,[e],a['target']-5)
        p=next(p for p in d['partners'] if p['customer']==a['customer'])
        post(c,f"/recalls/{d['id']}/partners/{p['id']}/response",{'revision_id':d['latest_revision_id'],'responded_on':str(pms.today()),'content':'가상 사용 완료분 5개','owner':'거래처 QA','evidence_ids':[e],'unresolved':[{'account_id':a['id'],'quantity':5,'reason':'가상 사용 완료','evidence_ids':[e]}]})
        post(c,f"/recalls/{d['id']}/accounts/{a['id']}/exception",{'quantity':5,'reason':'가상 사용 완료분 예외 검토','evidence_ids':[e]})
    post(c,f"/recalls/{d['id']}/start-closure-review")
    closed=post(c,f"/recalls/{d['id']}/close",{'confirmed':True,'reason':'예외 근거 확인 후 내부 종결'})
    assert closed['status']=='closed' and closed['totals']['physical_rate']==0.9 and closed['totals']['unresolved']==10
    assert c.get('/ivd/capas/'+ca['id']).json()['status']=='open'
    x=post(c,f"/recalls/{d['id']}/exports",{},201);report=c.get(x['json_url']).json();assert report['closed_review']==closed['closed_review']
    assert '가상 제품 · 검토용 예시' in c.get(x['markdown_url']).text
    ship=c.get('/ivd/shipments').json()[0]
    post(c,f"/shipments/{ship['id']}/corrections",{'expected_version':1,'quantity':ship['quantity']+1,'reason':'종결 후 발견된 합성 전표 정정'})
    assert c.get(x['json_url']).json()==report
    current=c.get('/ivd/recalls/'+d['id']).json();assert current['status']=='closed' and current['shipping_changed']

def test_missing_processing_evidence_blocks_closure(client):
    c,_=client;_,_,e,_,_,d,_=prepared(c);notify_reply(c,d,e)
    for a in d['accounts']:receipt(c,d,a,[],a['target'])
    checked=post(c,f"/recalls/{d['id']}/start-closure-review")
    assert any('증빙 누락' in b['reason'] for b in checked['blockers'])
    post(c,f"/recalls/{d['id']}/close",{'confirmed':True,'reason':'증빙 없음'},409)

@pytest.mark.parametrize('same_key',[False,True])
def test_real_concurrent_receipts_cannot_exceed_target(monkeypatch,same_key):
    root=Path('reports')/('test-recall-'+uuid4().hex);root.mkdir(parents=True)
    engine=create_engine('sqlite:///'+str(root/'concurrency.db'),connect_args={'check_same_thread':False,'timeout':20});db.Base.metadata.create_all(engine)
    sessions=db.sessionmaker(engine,expire_on_commit=False)
    for module in [ivd,pms,recall]:monkeypatch.setattr(module,'Session',sessions)
    with TestClient(main.app) as c:
        _,_,e,_,_,d,_=prepared(c);a=d['accounts'][0];barrier=Barrier(2)
        def execute(key):
            barrier.wait(timeout=10)
            return c.post(f"/ivd/recalls/{d['id']}/receipts",json={'reviewer':'QA','account_id':a['id'],'physical':a['target'],'onsite':0,'evidence_ids':[e],'reason':'동시 입고'},headers={'Idempotency-Key':key})
        with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(execute,['race-a','race-a' if same_key else 'race-b']))
        assert sorted(r.status_code for r in results)==([201,201] if same_key else [201,409]),[r.text for r in results]
        if same_key:assert results[0].json()['id']==results[1].json()['id']
        assert next(x for x in c.get('/ivd/recalls/'+d['id']).json()['accounts'] if x['id']==a['id'])['physical']==a['target']
    engine.dispose()

def test_stale_preview_and_reduction_below_processed_are_rejected(client):
    c,_=client;_,_,e,_,_,d,_=prepared(c);a=d['accounts'][0];receipt(c,d,a,[e],a['target'])
    preview=c.get('/ivd/recalls/'+d['id']+'/target-preview').json()
    row=next(x for x in c.get('/ivd/shipments').json() if x['customer']==a['customer'])
    post(c,f"/shipments/{row['id']}/corrections",{'expected_version':1,'quantity':1,'reason':'수량 정정'})
    post(c,f"/recalls/{d['id']}/confirm-targets",{'expected_fingerprint':preview['fingerprint'],'reason':'오래된 미리보기'},409)
    fresh=c.get('/ivd/recalls/'+d['id']+'/target-preview').json()
    post(c,f"/recalls/{d['id']}/confirm-targets",{'expected_fingerprint':fresh['fingerprint'],'reason':'처리 수량 미만'},409)
    after=c.get('/ivd/recalls/'+d['id']).json();assert after['latest_version']==1 and after['totals']['target']==100
