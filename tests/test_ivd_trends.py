from datetime import timedelta
from sqlalchemy import update
from backend import ivd_pms as pms
from backend.ivd_pms_models import Complaint
from test_platform import client
from test_ivd_pms import setup,complaint,capa
from test_ivd_recall import upload,csv_bytes,post

def query(p,lot,**kw):
    t=pms.today()
    return {'product_id':p['product']['id'],'market':p['market'],'lot_ids':[lot['id']],'problem_type':'outdated_ifu','complaint_start':str(t-timedelta(days=5)),'complaint_end':str(t),'shipment_start':str(t-timedelta(days=5)),'shipment_end':str(t),'min_shipments':1,'min_incidents':1,**kw}
def agg(c,q):return c.post('/ivd/trends/aggregate',json=q)
def rules(c,prefix='TEST'):
    return [c.post('/ivd/trend-rules',json={'code':prefix+'-'+kind.upper().replace('_','-'),'version':1,'title':'가상 내부 규칙','kind':kind,'threshold':1 if kind=='rate' else 2,'min_shipments':1,'min_incidents':1,'effective_from':'2000-01-01','effective_until':'2100-12-31'}).json()['id'] for kind in ['rate','multi_lot']]
def detection(c,q,ids):return c.post('/ivd/trends/detect',json={'query':q,'rule_ids':ids})

def test_only_reviewed_duplicates_excluded_and_unknown_lot_separate(client):
    c,sessions=client;p,lot,e=setup(c);a=complaint(c,p,lot['number']);b=complaint(c,p,lot['number']);unknown=complaint(c,p)
    upload(c,csv_bytes(p,lot,(1000,)))
    # A database flag without reviewer history is not an approved same-event decision.
    with sessions() as s:s.execute(update(Complaint).where(Complaint.id==b['id']).values(duplicate_of=a['id']));s.commit()
    q=query(p,lot);assert agg(c,q).json()['incident_count']==2
    post(c,f"/complaints/{b['id']}/duplicate",{'representative_id':a['id'],'reason':'동일 사건 확인'})
    d=agg(c,q).json();assert (d['raw_receipts'],d['incident_count'],d['all_incident_count'],d['unconfirmed_lot_receipts'])==(3,1,2,1)
    assert d['rate_per_1000']==1 and len(d['exclusions'])==2
    assert unknown['id'] not in d['incident_ids']

def test_denominator_missing_zero_and_minimum_sample_hold(client):
    c,_=client;p,lot,e=setup(c);complaint(c,p,lot['number']);q=query(p,lot)
    d=agg(c,q).json();assert d['shipment_quantity'] is None and d['rate_per_1000'] is None and d['judgment']=='판정 보류'
    _,r=upload(c,csv_bytes(p,lot,(10,)));ship=r.json()['shipment_ids'][0]
    d=agg(c,{**q,'min_shipments':100,'min_incidents':2}).json();assert len(d['hold_reasons'])==2 and d['rate_per_1000']==100
    post(c,f'/shipments/{ship}/corrections',{'expected_version':1,'quantity':0,'reason':'가상 수량 미확정 정정'})
    assert agg(c,q).json()['rate_per_1000'] is None

def test_product_market_lot_scope_and_comparison_restriction(client):
    c,_=client;p,l,e=setup(c);other,l2,_=setup(c,'COVID','KR');complaint(c,p,l['number']);complaint(c,other,l2['number'])
    upload(c,csv_bytes(p,l,(1000,)));q=query(p,l)
    assert agg(c,q).json()['raw_receipts']==1
    assert agg(c,{**q,'lot_ids':[l2['id']]}).status_code==422
    compare=c.post('/ivd/trends/compare',json={'first':q,'second':query(other,l2)}).json();assert not compare['direct_comparison_allowed'] and compare['rate_delta'] is None

def test_signal_dedup_rules_immutable_and_reviewer_decision_independent(client):
    c,_=client;p,lot,e=setup(c);a=complaint(c,p,lot['number']);ca=capa(c,a);upload(c,csv_bytes(p,lot,(1000,)));q=query(p,lot);ids=rules(c)
    first=detection(c,q,ids);assert first.status_code==200,first.text
    d=first.json();assert len(d['signals'])==1 and d['signals'][0]['status']=='pending'
    id=d['signals'][0]['id'];assert detection(c,q,ids).json()['signals'][0]['id']==id
    post(c,f'/quality-signals/{id}/reviews',{'status':'action_linked','reason':'순서 위반','capa_id':ca['id']},409)
    post(c,f'/quality-signals/{id}/reviews',{'status':'investigating','reason':'근거 접수 조사 시작'})
    post(c,f'/quality-signals/{id}/reviews',{'status':'action_linked','reason':'기존 CAPA의 원인 조사에 연결','capa_id':ca['id']})
    assert detection(c,q,ids).json()['signals'][0]['id']==id
    assert c.get('/ivd/capas/'+ca['id']).json()['status']=='open'
    rule=c.get('/ivd/trend-rules').json()[0];rule.pop('id');rule['threshold']=9
    assert c.post('/ivd/trend-rules',json=rule).status_code==409

def test_multi_lot_repeat_signal_and_wrong_market_action_rejected(client):
    c,_=client;p,l,e=setup(c);l2=post(c,'/lots',{'product_id':p['product']['id'],'market':'EU','number':'LOT-2','package_id':p['id']},201)
    a=complaint(c,p,l['number']);complaint(c,p,l2['number']);upload(c,csv_bytes(p,l,(500,)))
    data=csv_bytes(p,l2,(500,)).replace(b'SLIP-TEST',b'SLIP-OTHER');upload(c,data)
    q=query(p,l,lot_ids=[l['id'],l2['id']]);ids=rules(c);result=detection(c,q,ids).json()
    multi=next(x for x in result['signals'] if x['snapshot']['automatic_detection']['rule']['kind']=='multi_lot');assert multi['snapshot']['automatic_detection']['observed']==2
    other,ol,_=setup(c,'COVID','KR');wrong=capa(c,complaint(c,other,ol['number']))
    post(c,f"/quality-signals/{multi['id']}/reviews",{'status':'investigating','reason':'로트 반복 확인'})
    post(c,f"/quality-signals/{multi['id']}/reviews",{'status':'action_linked','reason':'오연결','capa_id':wrong['id']},422)

def test_confirmed_report_replays_after_shipping_and_duplicate_changes(client):
    c,_=client;p,l,e=setup(c);a=complaint(c,p,l['number']);b=complaint(c,p,l['number']);_,r=upload(c,csv_bytes(p,l,(1000,)));q=query(p,l);ids=rules(c)
    post(c,f"/complaints/{b['id']}/duplicate",{'representative_id':a['id'],'reason':'동일 사건 확인'})
    export=c.post('/ivd/trend-reports',json={'query':q,'rule_ids':ids,'reviewer':'QA','reason':'기간 보고 확정'});assert export.status_code==201,export.text
    x=export.json();old=c.get(x['json_url']).json();assert old['aggregation']['incident_count']==1
    assert c.get('/ivd/trend-reports',params={'product_id':p['product']['id'],'market':p['market']}).json()[0]['id']==x['id']
    post(c,f"/complaints/{b['id']}/duplicate-reset",{'reason':'추가 조사에서 별도 사건으로 재분류'})
    ship=r.json()['shipment_ids'][0];post(c,f'/shipments/{ship}/corrections',{'expected_version':1,'quantity':500,'reason':'수량 정정'})
    now=agg(c,q).json();assert now['incident_count']==2 and now['rate_per_1000']==4
    assert c.get(x['json_url']).json()==old and old['aggregation']['rate_per_1000']==1
    assert old['aggregation']['shipments'][0]['version']==1 and now['shipments'][0]['version']==2
    assert '가상 제품 · 검토용 예시' in c.get(x['markdown_url']).text
