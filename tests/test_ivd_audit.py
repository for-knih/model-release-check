from datetime import timedelta
import io,json,zipfile
from test_platform import client
from test_ivd_pms import setup,complaint,capa,post
from backend import ivd_pms as pms
from backend.audit_zip import verify

def audit(c,p,cp,markets=None,lots=None):
    return post(c,'/audit-cases',{'product_id':p['product']['id'],'markets':markets or [p['market']],'lot_ids':lots or [],'incident_id':cp['id'],'owner':'감사 담당자'},201)
def freeze(c,a,key='freeze',reason='가상 감사 증빙 동결',code=201):
    r=c.post(f"/ivd/audit-cases/{a['id']}/freeze",json={'reviewer':'QA','reason':reason},headers={'Idempotency-Key':key});assert r.status_code==code,r.text;return r.json()
def question(c,a):return post(c,f"/audit-cases/{a['id']}/questions",{'text':'이 로트의 설명서 개정본은?','owner':'자료 담당자','due_date':str(pms.today()+timedelta(days=3))},201)
def mutate(data,omit=None,change=None):
    out=io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as src,zipfile.ZipFile(out,'w') as dst:
        for name in src.namelist():
            if name!=omit:dst.writestr(name,b'changed' if name==change else src.read(name))
    return out.getvalue()

def test_freeze_preserves_old_snapshot_and_idempotency(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);a=audit(c,p,cp);first=freeze(c,a);before=c.get('/ivd/audit-packages/'+first['id']).json();raw=c.get('/ivd/audit-packages/'+first['id']+'/zip').content
    assert freeze(c,a)=={**first,'reused':True}
    freeze(c,a,reason='다른 요청',code=409)
    q=question(c,a);second=freeze(c,a,'next')
    assert second['version']==2 and c.get('/ivd/audit-packages/'+first['id']).json()==before
    assert c.get('/ivd/audit-packages/'+first['id']+'/zip').content==raw
    diff=c.get(f"/ivd/audit-packages/{first['id']}/compare/{second['id']}").json()
    assert diff['audit_entries_changed'] and any(u['id']==q['id'] for u in diff['unresolved_after'])

def test_zip_missing_changed_and_saved_manifest_validation(client):
    c,_=client;p,l,e=setup(c);a=audit(c,p,complaint(c,p,l['number']));f=freeze(c,a);raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content
    assert verify(raw)['matches']
    missing=verify(mutate(raw,omit='summary.md'));assert not missing['matches'] and {'path':'summary.md','status':'missing'} in missing['files']
    changed=verify(mutate(raw,change='trace.json'));assert not changed['matches'] and {'path':'trace.json','status':'changed'} in changed['files']
    r=c.post('/ivd/audit-packages/'+f['id']+'/check',files={'file':('audit.zip',raw)}).json();assert r['matches'] and r['authenticated_against_saved_package']
    r=c.post('/ivd/audit-packages/'+f['id']+'/check',files={'file':('audit.zip',mutate(raw,change='trace.json'))}).json();assert not r['matches']

def test_out_of_scope_market_product_lot_and_citation_rejected(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);a=audit(c,p,cp);q=question(c,a)
    other,ol,oe=setup(c,'COVID','KR')
    post(c,'/audit-cases',{'product_id':p['product']['id'],'markets':['EU'],'lot_ids':[ol['id']],'owner':'QA'},422)
    post(c,f"/audit-cases/{a['id']}/answers",{'question_id':q['id'],'text':'다른 제품 자료','record_keys':['evidence:'+oe]},422)
    # Same product, other market package must not become an audit supplement source.
    kp=c.post('/ivd/packages',json={'product_id':p['product']['id'],'market':'KR'}).json()
    post(c,f"/audit-cases/{a['id']}/supplements",{'question_id':q['id'],'package_id':kp['id'],'section':'labeling','reason':'시장 불일치','owner':'QA','due_date':str(pms.today())},422)
    ke=c.post('/ivd/products/'+p['product']['id']+'/evidence',json={'key':'kr-only','title':'국내 전용','summary':'합성 자료','citation':'가상://KR'}).json()
    km=kp['mappings'][0]
    assert c.patch(f"/ivd/packages/{kp['id']}/requirements/{km['key']}",json={'reviewer':'QA','rationale':'국내 전용 연결','evidence_ids':[ke['id']]}).status_code==200
    post(c,f"/audit-cases/{a['id']}/answers",{'question_id':q['id'],'text':'다른 시장 자료','record_keys':['evidence:'+ke['id']]},422)
    post(c,f"/audit-cases/{a['id']}/assessments",{'target_key':'gap:recall','state':'not_applicable','reason':' '},422)

def test_supplement_history_resolved_in_new_package_only(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);a=audit(c,p,cp);q=question(c,a)
    post(c,f"/audit-cases/{a['id']}/supplements",{'question_id':q['id'],'package_id':p['id'],'section':'labeling','reason':'기존 완료본 변경 금지','owner':'QA','due_date':str(pms.today())},409)
    # Preserve completed baseline and use its descendant for follow-up evidence.
    work=post(c,f"/packages/{p['id']}/versions",{},201)
    req=post(c,f"/audit-cases/{a['id']}/supplements",{'question_id':q['id'],'package_id':work['id'],'section':'labeling','reason':'설명서 증빙 보완','owner':'자료 담당자','due_date':str(pms.today()+timedelta(days=2))},201)
    old=freeze(c,a);old_snapshot=c.get('/ivd/audit-packages/'+old['id']).json()['snapshot'];assert any(u['id']==req['id'] for u in old_snapshot['unresolved'])
    post(c,f"/requests/{req['id']}/answer",{'answer':'등록된 문서 확인','evidence_ids':[]});post(c,f"/requests/{req['id']}/start-review",{});post(c,f"/requests/{req['id']}/close",{'confirmed':True,'reason':'검토 완료'})
    live=c.get('/ivd/audit-cases/'+a['id']).json();key=next(n['key'] for n in live['timeline'] if n['kind']=='document')
    post(c,f"/audit-cases/{a['id']}/answers",{'question_id':q['id'],'text':'문서 개정본 확인','record_keys':[key]},201)
    new=freeze(c,a,'resolved');d=c.get(f"/ivd/audit-packages/{old['id']}/compare/{new['id']}").json()
    assert not any(u['id'] in [q['id'],req['id']] for u in d['unresolved_after'])
    assert c.get('/ivd/audit-packages/'+old['id']).json()['snapshot']==old_snapshot
    assert any(n['kind']=='supplement' and n['record']['status']=='requested' for n in old_snapshot['timeline'])
    current=c.get('/ivd/audit-cases/'+a['id']).json();assert any(n['kind']=='supplement' and n['record']['status']=='closed' for n in current['timeline'])

def test_complaint_capa_and_distinct_timestamp_fields(client):
    c,_=client;p,l,e=setup(c);cp=complaint(c,p,l['number']);ca=capa(c,cp);a=audit(c,p,cp);d=c.get('/ivd/audit-cases/'+a['id']).json()
    assert any(n['id']==ca['id'] for n in d['timeline'])
    node=next(n for n in d['timeline'] if n['kind']=='complaint');assert node['occurred_at']==cp['received_on'] and node['registered_at'] and node['decided_at'] is None
    assert all('revision' in n and 'evidence_ids' in n and 'owner' in n for n in d['timeline'])



def test_zip_rejects_unsafe_and_malformed_manifests():
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z:
        z.writestr('../outside','x');z.writestr('manifest.json','{}')
    assert not verify(out.getvalue())['matches']
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w') as z:z.writestr('manifest.json',json.dumps({'schema_version':1,'files':[None]}))
    assert not verify(out.getvalue())['matches']
