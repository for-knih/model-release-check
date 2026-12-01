"""File-backed synthetic migration harness shared by tests and the local demo."""
import sys,sqlite3,json,copy
from pathlib import Path
from uuid import uuid4
from sqlalchemy import create_engine,select
from fastapi.testclient import TestClient
from backend import db,main,security,qms_software as qms,migration_validation as mv
from scripts.migration_fixture import legacy_database,initialize

def setup_environment(mp):
    root=mv.ROOT/('environment-'+uuid4().hex);root.mkdir(parents=True);template=root/'legacy-0025.db';fixture=legacy_database(template);control=root/'control.db'
    with sqlite3.connect(template) as src,sqlite3.connect(control) as dst:src.backup(dst)
    initialize(control,'head');engine=create_engine('sqlite:///'+control.resolve().as_posix(),connect_args={'check_same_thread':False,'timeout':30});S=db.sessionmaker(engine,expire_on_commit=False)
    for name,module in list(sys.modules.items()):
        if name.startswith('backend.') and hasattr(module,'Session'):mp.setattr(module,'Session',S)
    mp.setenv('APP_ENV','test');mp.setenv('SECURITY_MODE','enforce');security._buckets.clear();artifacts={}
    with S() as s:
        for kind in ('bad','good'):
            aid=str(uuid4());folder=mv.ROOT/aid;folder.mkdir(parents=True)
            with sqlite3.connect(template) as src,sqlite3.connect(folder/'source.db') as dst:src.backup(dst)
            a=mv.Sandbox(id=aid,change_id=fixture['change_id'],product_id=fixture['product_id'],market=fixture['market'],creator='qms-author',snapshot={'watermark':mv.WATERMARK,'scenario':kind,'legacy_schema':'0025','fixture_record_ids':fixture,'scope':'separate synthetic SQLite database only'});s.add(a);s.add(security.Ownership(target=aid,actor='qms-author'));artifacts[kind]=aid
        s.commit()
    return {'engine':engine,'Session':S,'fixture':fixture,'artifacts':artifacts,'root':root,'control_db':control}
def post(c,path,body=None,code=201,actor='qms-qa',key=None):
    headers={'Authorization':'Bearer synthetic-'+actor}
    if key:headers['Idempotency-Key']=key
    response=c.post('/ivd'+path,json={'reviewer':'server-account','reason':'합성 데이터 전환 검증',**(body or {})},headers=headers);assert response.status_code==code,response.text;return response.json()
def read(c,path,actor='qms-qa',code=200):
    response=c.get('/ivd'+path,headers={'Authorization':'Bearer synthetic-'+actor});assert response.status_code==code,response.text;return response.json()
def scenario(c,env):
    results={};fixture=env['fixture']
    for kind,aid in env['artifacts'].items():
        pre=post(c,'/migration-sandboxes/'+aid+'/preflight',actor='qms-author');assert pre['snapshot']['source_unchanged'] and pre['snapshot']['manifest']['deadline_count']==4 and len(pre['snapshot']['review_needed_ids'])==1
        again=post(c,'/migration-sandboxes/'+aid+'/preflight',actor='qms-author');assert again['id']==pre['id']
        post(c,'/migration-sandboxes/'+aid+'/migrate',code=200,actor='qms-author');post(c,'/migration-sandboxes/'+aid+'/migrate',code=200,actor='qms-author')
        target=mv.files(type('A',(),{'id':aid})())/'target.db'
        with sqlite3.connect(target) as conn:assert conn.execute('select count(*) from ivd_deadline_provenance').fetchone()[0]==4
        if kind=='bad':
            with sqlite3.connect(target) as conn:
                raw=conn.execute('select snapshot from ivd_reporting_deadlines where id=?',(fixture['deadline_ids']['known'],)).fetchone()[0];snap=json.loads(raw);snap['due_at']='2099-01-01T10:00:00+09:00';conn.execute('update ivd_reporting_deadlines set snapshot=? where id=?',(json.dumps(snap,ensure_ascii=False),fixture['deadline_ids']['known']));conn.execute('update ivd_reporting_cases set evidence_ids=? where id=?',(json.dumps(['BROKEN-EVIDENCE']),fixture['case_ids']['unconfirmed']));conn.commit()
        rec=post(c,'/migration-sandboxes/'+aid+'/reconcile');assert post(c,'/migration-sandboxes/'+aid+'/reconcile')['id']==rec['id']
        assert rec['snapshot']['new_case_api']['passed'],rec['snapshot']['new_case_api']
        if kind=='bad':
            assert rec['snapshot']['mismatch_count']>=3 and any('due_at' in r['field'] for r in rec['snapshot']['mismatches']) and any(r.get('actual')=='BROKEN-EVIDENCE' for r in rec['snapshot']['mismatches'])
            post(c,'/migration-sandboxes/'+aid+'/approve',{'reconciliation_id':rec['id'],'recovery_id':'not-restored','acknowledged_ids':pre['snapshot']['review_needed_ids']},code=409,key='bad-approve');results[kind]={'preflight':pre,'reconciliation':rec};continue
        assert rec['snapshot']['mismatch_count']==0 and rec['snapshot']['counts']['확인 필요']==1
        unknown=next(r for r in rec['snapshot']['after']['rows'] if r['deadline_id']==fixture['deadline_ids']['unknown']);assert unknown['deadline']['snapshot']['due_at']=='2026-11-24T10:00:00+09:00' and unknown['provenance']['rule_revision_id'] is None and unknown['provenance']['review_status']=='review_needed'
        restored=post(c,'/migration-sandboxes/'+aid+'/recover');assert restored['snapshot']['actually_restored'] and restored['snapshot']['passed'];assert post(c,'/migration-sandboxes/'+aid+'/recover')['id']==restored['id']
        body={'reconciliation_id':rec['id'],'recovery_id':restored['id'],'acknowledged_ids':pre['snapshot']['review_needed_ids']}
        post(c,'/migration-sandboxes/'+aid+'/approve',body,actor='qms-author',code=403,key='self-approve')
        approved=post(c,'/migration-sandboxes/'+aid+'/approve',body,key='normal-approve');assert post(c,'/migration-sandboxes/'+aid+'/approve',body,key='normal-approve')['id']==approved['id']
        read(c,'/migration-sandboxes/'+aid,actor='qms-eu',code=404);results[kind]={'preflight':pre,'reconciliation':rec,'recovery':restored,'approval':approved}
    return results
