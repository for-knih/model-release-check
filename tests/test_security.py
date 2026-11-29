from pathlib import Path
import hashlib,json
import pytest
from sqlalchemy import select
from test_platform import client
from test_ivd_impact_reviews import setup,decide
from backend import security as sec

def account(s,id,roles,grants):
    token='synthetic-'+id
    s.add(sec.Account(id=id,token_hash=hashlib.sha256(token.encode()).hexdigest(),roles=roles,grants=grants,active=True));s.commit()
    return {'Authorization':'Bearer '+token}
def enable(monkeypatch):monkeypatch.setenv('SECURITY_MODE','enforce')
def grants(pid='IVD-HIV-DEMO',market='EU'):return [{'product_id':pid,'market':market}]
def test_default_auth_and_product_market_lists(client,monkeypatch):
    c,S=client;c.post('/ivd/sample');enable(monkeypatch)
    assert c.get('/ivd/products').status_code==401
    with S() as s:h=account(s,'reader',['auditor'],grants())
    assert [p['id'] for p in c.get('/ivd/products',headers=h).json()]==['IVD-HIV-DEMO']
    assert c.get('/ivd/products/IVD-COVID-DEMO/materials',headers=h).status_code==404
    assert c.post('/ivd/products/IVD-HIV-DEMO/documents',headers=h,json={}).status_code==403

def test_manual_qa_separation_admin_not_approver_and_frozen_export(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r=setup(c);decide(c,r)
    with S() as s:
        author=account(s,'writer',['author','qa'],grants());qa=account(s,'independent',['qa'],grants());admin=account(s,'admin',['admin'],grants())
        s.add(sec.Ownership(target=ch['id'],actor='writer'));s.add(sec.Ownership(target=r['id'],actor='writer'));s.commit()
    enable(monkeypatch)
    body={'reviewer':'spoofed','expected_token':r['token'],'reason':'Independent evidence review'}
    url='/ivd/impact-reviews/'+r['id']+'/confirm'
    assert c.post(url,json=body,headers={**author,'Idempotency-Key':'self'}).status_code==403
    assert c.post(url,json=body,headers={**admin,'Idempotency-Key':'admin'}).status_code==403
    x=c.post(url,json=body,headers={**qa,'Idempotency-Key':'qa'});assert x.status_code==201,x.text
    assert x.json()['snapshot']['reviewer']=='independent'
    assert c.post(url,json=body,headers={**qa,'Idempotency-Key':'qa'}).json()['id']==x.json()['id']
    assert c.get(x.json()['markdown_url'],headers=qa).status_code==200
    with S() as s:
        wrong=account(s,'other',['auditor'],grants(market='KR'))
        assert s.scalar(select(sec.SecurityEvent).where(sec.SecurityEvent.action=='business_write'))
    assert c.get(x.json()['markdown_url'],headers=wrong).status_code==404

def test_pending_attachment_revoked_job_and_scope(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r=setup(c)
    with S() as s:h=account(s,'worker',['author'],grants())
    from uuid import uuid4
    tmp_path=Path('reports/security/private-'+uuid4().hex);tmp_path.mkdir(parents=True)
    monkeypatch.setenv('PRIVATE_STORAGE',str(tmp_path));enable(monkeypatch)
    x=c.post('/security/attachments?product_id=IVD-HIV-DEMO&market=EU',headers=h,files={'file':('fake.txt',b'synthetic evidence','text/plain')});assert x.status_code==201,x.text
    assert c.get('/security/attachments/'+x.json()['id'],headers=h).status_code==409
    j=c.post('/security/impact-jobs',headers=h,json={'review_id':r['id']});assert j.status_code==202,j.text
    with S() as s:u=s.get(sec.Account,'worker');u.active=False;s.commit()
    sec.run_job(j.json()['id'])
    with S() as s:assert s.get(sec.AIJob,j.json()['id']).status=='cancelled'
    assert c.get('/security/impact-jobs/'+j.json()['id'],headers=h).status_code==401

def test_audit_append_only(client):
    c,S=client
    with S() as s:
        h=account(s,'auditor',['admin'],grants());p=s.get(sec.Account,'auditor');t=sec.principal.set(p)
        try:
            sec.audit(s,'synthetic','document:rev1');s.commit();e=s.scalar(select(sec.SecurityEvent));e.outcome='changed'
            with pytest.raises(Exception):s.commit()
            s.rollback()
        finally:sec.principal.reset(t)

def test_scope_pair_and_foreign_reference_blocked(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r=setup(c)
    with S() as s:
        h=account(s,'scoped',['author'],grants());other=account(s,'market-reader',['auditor'],grants(market='KR'))
    enable(monkeypatch)
    assert c.get('/ivd/impact-reviews/'+r['id'],headers=other).status_code==404
    bad=c.post('/ivd/changes/'+ch['id']+'/impact-reviews',headers=h,json={'reviewer':'spoof','market':'KR','selected_document_ids':[d['id']]})
    assert bad.status_code==404
    materials=c.get('/ivd/products/IVD-HIV-DEMO/materials',headers=h)
    assert materials.status_code==200 and all(x['product_id']=='IVD-HIV-DEMO' for x in materials.json()['documents'])

def test_revoked_during_ai_call_saves_no_result(client,monkeypatch):
    from backend import ivd_impact_reviews as reviews
    from backend.ivd_impact_review_models import ImpactDraft
    c,S=client;p,d,e,plan,a,ch,r=setup(c)
    with S() as s:h=account(s,'revoked-mid-call',['author'],grants())
    def fake(payload):
        with S() as s:u=s.get(sec.Account,'revoked-mid-call');u.grants=[];s.commit()
        return {'items':[{'document_revision_id':d['id'],'reason':'fake provider','evidence_ids':[d['id']],'missing_information':[]}]}
    monkeypatch.setattr(reviews,'provider',fake);enable(monkeypatch)
    x=c.post('/ivd/impact-reviews/'+r['id']+'/drafts',headers=h,json={'reviewer':'attacker','provider':'huggingface'})
    assert x.status_code in (403,404),x.text
    with S() as s:assert not s.scalar(select(ImpactDraft).where(ImpactDraft.review_id==r['id']))

def test_zip_download_scope_and_integrity(client,monkeypatch):
    from test_ivd_pms import setup as pms_setup,complaint
    from test_ivd_audit import audit,freeze
    from backend.audit_zip import verify
    c,S=client;p,l,e=pms_setup(c);a=audit(c,p,complaint(c,p,l['number']));f=freeze(c,a)
    with S() as s:
        h=account(s,'zip-auditor',['auditor'],grants());wrong=account(s,'zip-other',['auditor'],grants(market='KR'))
    enable(monkeypatch);url='/ivd/audit-packages/'+f['id']+'/zip'
    assert c.get(url).status_code==401
    assert c.get(url,headers=wrong).status_code==404
    raw=c.get(url,headers=h);assert raw.status_code==200,raw.text
    assert verify(raw.content)['matches']

def test_admin_permissions_change_audited_and_no_body_actor_trust(client,monkeypatch):
    c,S=client;c.post('/ivd/sample')
    with S() as s:
        admin=account(s,'management',['admin'],grants());writer=account(s,'original',['author'],grants())
    enable(monkeypatch)
    x=c.put('/security/accounts/original',headers=admin,json={'active':False});assert x.status_code==200
    assert c.get('/ivd/products',headers=writer).status_code==401
    with S() as s:assert s.scalar(select(sec.SecurityEvent).where(sec.SecurityEvent.action=='permissions_changed')).actor=='management'

def test_backup_restore_preserves_document_revision_and_audit(client):
    import sqlite3
    from uuid import uuid4
    from sqlalchemy import create_engine
    from backend import db
    from backend.ivd_models import Product,Document
    from scripts.verify_security_restore import restore_check
    root=Path('reports/security')/('restore-test-'+uuid4().hex);root.mkdir(parents=True)
    engine=create_engine('sqlite:///'+str(root/'source.db'));db.Base.metadata.create_all(engine);S=db.sessionmaker(engine,expire_on_commit=False)
    with S() as s:
        account(s,'restore-author',['author'],grants());p=s.get(sec.Account,'restore-author');s.add(Product(id='IVD-HIV-DEMO',name='가상 제품',metadata_json={},fictional=True));s.commit();pt=sec.principal.set(p)
        try:s.add(Document(id='doc-restore',product_id='IVD-HIV-DEMO',section='labeling',revision=3,content='가상 제품 · 검토용 예시',citation='synthetic'));s.commit()
        finally:sec.principal.reset(pt)
    engine.dispose();r=restore_check(root/'source.db',root/'backup.db',root/'restored.db')
    assert r['matches'] and r['restored_inventory']['integrity']=='ok' and not r['restored_inventory']['foreign_key_errors']
    assert r['restored_inventory']['document_audit_links']==[True]

def test_enforced_concurrent_confirm_and_revision(monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    from uuid import uuid4
    import sys
    from fastapi.testclient import TestClient
    from sqlalchemy import create_engine,func
    from backend import db,main
    from backend.ivd_impact_review_models import ImpactReviewFinal
    root=Path('reports/security')/('race-'+uuid4().hex);root.mkdir(parents=True)
    engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':20});db.Base.metadata.create_all(engine);S=db.sessionmaker(engine,expire_on_commit=False)
    for name,module in list(sys.modules.items()):
        if name.startswith('backend.') and hasattr(module,'Session'):monkeypatch.setattr(module,'Session',S)
    with TestClient(main.app) as c:
        p,d,e,plan,a,ch,r=setup(c);decide(c,r)
        with S() as s:
            author=account(s,'race-author',['author'],grants());qa=account(s,'race-qa',['qa'],grants());s.add(sec.Ownership(target=ch['id'],actor='race-author'));s.add(sec.Ownership(target=r['id'],actor='race-author'));s.commit()
        enable(monkeypatch);barrier=Barrier(2)
        def finish():
            barrier.wait(timeout=10)
            return c.post('/ivd/impact-reviews/'+r['id']+'/confirm',headers={**qa,'Idempotency-Key':'race-confirm'},json={'reviewer':'spoof','expected_token':r['token'],'reason':'동시 QA 확정'})
        with ThreadPoolExecutor(max_workers=2) as pool:
            fs=[pool.submit(finish) for _ in range(2)];results=[f.result(timeout=40) for f in fs]
        assert all(x.status_code==201 for x in results),[(x.status_code,x.text) for x in results]
        assert results[0].json()['id']==results[1].json()['id']
        x=c.post('/ivd/products/IVD-HIV-DEMO/evidence',headers=author,json={'key':e['key'],'title':'가상 개정','summary':'new reference','citation':'synthetic','previous_id':e['id']});assert x.status_code==201,x.text
        assert c.get('/ivd/impact-reviews/'+r['id'],headers=qa).json()['needs_review']
        # New confirmation key cannot create a second final or rewrite its frozen basis.
        x=c.post('/ivd/impact-reviews/'+r['id']+'/confirm',headers={**qa,'Idempotency-Key':'race-new'},json={'reviewer':'spoof','expected_token':r['token'],'reason':'stale approval'});assert x.status_code==409
        with S() as s:assert s.scalar(select(func.count()).select_from(ImpactReviewFinal))==1
    engine.dispose()

def test_security_migration_guards_audit_rows_and_preserves_data():
    from alembic import command
    from alembic.config import Config
    from sqlalchemy import create_engine,text
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection;command.upgrade(cfg,'head')
        connection.execute(text("INSERT INTO security_events (id,actor,occurred_at,action,target,outcome,trace_id) VALUES ('e','synthetic','2026-11-27','read','doc:1','success','trace')"));connection.commit()
        for sql in ("UPDATE security_events SET outcome='changed'","DELETE FROM security_events"):
            with pytest.raises(Exception):connection.execute(text(sql))
            connection.rollback()
        with pytest.raises(RuntimeError):command.downgrade(cfg,'0017')
        assert connection.execute(text('SELECT outcome FROM security_events')).scalar()=='success'

def test_production_fails_closed_without_identity_provider(client,monkeypatch):
    c,S=client
    with S() as s:h=account(s,'prod-test',['admin'],grants())
    enable(monkeypatch);monkeypatch.setenv('APP_ENV','production')
    assert c.get('/ivd/products',headers=h).status_code==503
