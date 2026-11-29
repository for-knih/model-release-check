from datetime import date,datetime,timedelta,timezone
from test_platform import client
from test_ivd_pms import setup,complaint,capa,post
from test_ivd_audit import audit,freeze
from test_ivd_changes import baseline

def definition(p,l,**kw):
    d=next(m['document'] for m in p['mappings'] if m['section']=='labeling')
    return {'product_id':p['product']['id'],'market':p['market'],'document_type':'ifu','document_id':d['id'],'package_id':p['id'],'lot_ids':[l['id']],'departments':['생산','품질'],'effective_from':str(date.today()-timedelta(days=10)),'effective_until':str(date.today()+timedelta(days=20)),'reason':'가상 승인 문서 배포',**kw}
def create(c,p,l,**kw):return post(c,'/distribution-plans',definition(p,l,**kw),201)
def pending(c,p):return post(c,f"/distribution-plans/{p['id']}/state",{'state':'pending','reason':'배포 확인 요청'})
def confirm(c,p,department):return post(c,f"/distribution-plans/{p['id']}/confirmations",{'department':department,'document_id':p['document_id'],'confirmed_at':datetime.now(timezone.utc).isoformat()},201)
def ready(c,p):
    pending(c,p)
    for dep in p['definition']['departments']:confirm(c,p,dep)
    return post(c,f"/distribution-plans/{p['id']}/state",{'state':'ready','reason':'필수 부서 확인·범위 검토'})
def apply(c,p,l,doc,e,previous=None,key='actual',work=None,code=201):
    body={'reviewer':'QA','plan_id':p['id'],'lot_id':l['id'],'document_id':doc,'work_date':work or str(date.today()),'evidence_ids':[e],'previous_id':previous,'reason':'합성 작업 증빙 확인' if not previous else '원본 확인 증빙을 재검토한 정정'}
    r=c.post('/ivd/document-applications',json=body,headers={'Idempotency-Key':key});assert r.status_code==code,r.text;return r.json()

def test_required_departments_and_new_version_confirmations(client):
    c,_=client;p,l,e=setup(c);dp=create(c,p,l);pending(c,dp);confirm(c,dp,'생산')
    res=c.post(f"/ivd/distribution-plans/{dp['id']}/state",json={'reviewer':'QA','state':'ready','reason':'누락 확인'});assert res.status_code==409 and res.json()['detail']['blockers'][0]['id']=='품질'
    confirm(c,dp,'품질');post(c,f"/distribution-plans/{dp['id']}/state",{'state':'ready','reason':'확인 완료'})
    doc=c.post('/ivd/products/'+p['product']['id']+'/documents',json={'section':'labeling','content':'가상 새 설명서 개정본','citation':'가상://IFU/r2'}).json()
    work=post(c,f"/packages/{p['id']}/versions",{'documents':{'labeling':doc['id']}},201)
    m=next(x for x in work['mappings'] if x['section']=='labeling')
    assert c.patch(f"/ivd/packages/{work['id']}/requirements/{m['key']}",json={'document_id':doc['id'],'evidence_ids':[x['id'] for x in m['evidence']],'applicability':'applicable','state':'satisfied','reviewer':'QA','rationale':'새 개정본 내부 검토 완료'}).status_code==200
    approved=post(c,f"/packages/{work['id']}/complete",{})
    new=post(c,f"/distribution-plans/{dp['id']}/versions",definition(approved,l,effective_from=str(date.today()+timedelta(days=21)),effective_until=str(date.today()+timedelta(days=30))),201)
    pending(c,new)
    post(c,f"/distribution-plans/{new['id']}/confirmations",{'department':'생산','document_id':dp['document_id'],'confirmed_at':datetime.now(timezone.utc).isoformat()},422)
    assert new['version']==2 and new['missing_departments']==['생산','품질'] and new['confirmations']==[]

def test_effective_boundaries_overlap_and_not_confirmed_distinct(client):
    c,_=client;p,l,e=setup(c);dp=ready(c,create(c,p,l));items=lambda day:c.get(f"/ivd/lots/{l['id']}/document-applications?as_of={day}").json()['items']
    assert items(dp['definition']['effective_from'])[0]['status']=='unconfirmed'
    assert items(dp['definition']['effective_until'])[0]['status']=='unconfirmed'
    assert items(str(date.fromisoformat(dp['definition']['effective_from'])-timedelta(days=1)))[0]['status']=='not_effective'
    clash=create(c,p,l);pending(c,clash)
    for dep in clash['definition']['departments']:confirm(c,clash,dep)
    r=c.post(f"/ivd/distribution-plans/{clash['id']}/state",json={'reviewer':'QA','state':'ready','reason':'중복 기준'});assert r.status_code==409 and dp['id'] in r.json()['detail']['conflicting_plan_ids']
    apply(c,dp,l,dp['document_id'],e,work=str(date.fromisoformat(dp['definition']['effective_from'])-timedelta(days=1)),code=422)
    apply(c,dp,l,dp['document_id'],e)
    assert items(str(date.fromisoformat(dp['definition']['effective_until'])+timedelta(days=1)))[0]['status']=='not_effective'

def test_other_product_and_unapproved_document_rejected(client):
    c,_=client;p,l,e=setup(c);other,ol,oe=setup(c,'COVID','KR');doc=next(m['document']['id'] for m in other['mappings'] if m['section']=='labeling')
    post(c,'/distribution-plans',definition(p,l,document_id=doc),422)
    unapproved=c.post('/ivd/products/'+p['product']['id']+'/documents',json={'section':'labeling','content':'가상 미승인 개정본','citation':'가상://IFU'}).json()
    post(c,'/distribution-plans',definition(p,l,document_id=unapproved['id']),409)
    dp=ready(c,create(c,p,l));apply(c,dp,l,doc,e,code=422);apply(c,dp,l,dp['document_id'],oe,code=422)

def test_mismatch_capa_correction_and_frozen_audit_preservation(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);ca=capa(c,cp);dp=ready(c,create(c,p,l))
    wrong=c.post('/ivd/products/'+p['product']['id']+'/documents',json={'section':'labeling','content':'가상 이전 설명서 확인 기록','citation':'가상://작업현장'}).json()
    ships=c.get('/ivd/shipments').json();recalls=c.get('/ivd/recalls').json()
    actual=apply(c,dp,l,wrong['id'],e);assert actual['snapshot']['status']=='mismatch'
    apply(c,dp,l,wrong['id'],e,code=201)
    post(c,f"/document-applications/{actual['id']}/reviews",{'capa_id':ca['id'],'reason':'기존 CAPA에서 불일치 조사'},201)
    a=audit(c,p,cp);f=freeze(c,a);before=c.get('/ivd/audit-packages/'+f['id']).json();raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    assert any(n['kind']=='document_application' for n in before['snapshot']['timeline'])
    corrected=apply(c,dp,l,dp['document_id'],e,previous=actual['id'],key='correction');assert corrected['version']==2 and corrected['snapshot']['status']=='matched'
    apply(c,dp,l,dp['document_id'],e,previous=actual['id'],key='stale',code=409)
    assert c.get('/ivd/audit-packages/'+f['id']).json()==before and c.get('/ivd/audit-packages/'+f['id']+'/zip').content==raw
    current=c.get(f"/ivd/lots/{l['id']}/document-applications").json()['items'][0];assert current['status']=='matched' and len(current['history'])==2
    assert c.get('/ivd/shipments').json()==ships and c.get('/ivd/recalls').json()==recalls

def test_same_lot_number_market_independent(client):
    c,_=client;kr,kl,ke=setup(c,'COVID','KR');eu=baseline(c,'COVID','EU');el=post(c,'/lots',{'product_id':eu['product']['id'],'market':'EU','number':'LOT-1','package_id':eu['id']},201);ee=ke;kp=ready(c,create(c,kr,kl,document_type='labeling'));ep=ready(c,create(c,eu,el,document_type='labeling',effective_from=str(date.today()+timedelta(days=1))))
    apply(c,kp,kl,kp['document_id'],ke)
    kd=c.get(f"/ivd/lots/{kl['id']}/document-applications").json();ed=c.get(f"/ivd/lots/{el['id']}/document-applications").json()
    assert kd['lot_number']==ed['lot_number']=='LOT-1' and kd['market']!=ed['market']
    assert kd['items'][0]['status']=='matched' and ed['items'][0]['status']=='not_effective' and not ed['items'][0]['history']
