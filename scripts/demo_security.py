"""Synthetic, isolated local demo: real ASGI APIs, separate author/QA/auditor."""
import os,sys,json,hashlib,secrets
from pathlib import Path
from uuid import uuid4
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'tests'))
OUT=ROOT/'reports/security'/('demo-'+uuid4().hex[:8]);OUT.mkdir(parents=True)
os.environ.update(DATABASE_URL='sqlite:///'+str(OUT/'source.db'),APP_ENV='test',SECURITY_MODE='legacy')
from alembic.config import Config
from alembic import command
cfg=Config(str(ROOT/'alembic.ini'));command.upgrade(cfg,'head')
from backend.main import app
from backend import security as sec
from backend.db import Session
from fastapi.testclient import TestClient
from test_ivd_impact_reviews import setup
from backend.audit_zip import verify
from verify_security_restore import restore_check

def main():
    tokens={role:secrets.token_urlsafe(32) for role in ['author','qa','auditor','admin']}
    with Session() as s:
        for role,token in tokens.items():s.add(sec.Account(id='synthetic-'+role,token_hash=hashlib.sha256(token.encode()).hexdigest(),roles=[role],grants=[{'product_id':'IVD-HIV-DEMO','market':'EU'}],active=True))
        s.commit()
    with TestClient(app) as c:
        p,d,e,plan,a,oldchange,oldreview=setup(c)
        os.environ.update(APP_ENV='local',SECURITY_MODE='enforce')
        def call(method,path,role='author',body=None,key=None):
            headers={'Authorization':'Bearer '+tokens[role]}
            if key:headers['Idempotency-Key']=key
            x=c.request(method,path,headers=headers,json=body)
            if x.status_code>=400:raise RuntimeError(str(x.status_code)+' '+x.text)
            return x
        doc=call('POST','/ivd/products/IVD-HIV-DEMO/documents',body={'section':'labeling','content':'가상 제품 · 검토용 예시. 보안 데모 승인 문서','citation':'가상://security'}).json()
        ch=call('POST','/ivd/changes',body={'product_id':'IVD-HIV-DEMO','base_revision_id':p['product_revision_id'],'baseline_packages':{'EU':p['id']},'document_replacements':{'EU':{d['id']:doc['id']}},'reason':'가상 설명서 변경','requester':'untrusted-client'}).json()
        r=call('POST','/ivd/changes/'+ch['id']+'/impact-reviews',body={'market':'EU','selected_document_ids':[d['id']],'reviewer':'untrusted-client'}).json()
        draft=call('POST','/ivd/impact-reviews/'+r['id']+'/drafts',body={'provider':'mock','mock_invalid_evidence':True,'reviewer':'untrusted-client'}).json();assert draft['status']=='invalid'
        item=r['snapshot']['candidates'][0]
        call('POST','/ivd/impact-reviews/'+r['id']+'/decisions',body={'expected_token':r['token'],'candidate_id':item['candidate_id'],'choice':'revise','reason':'원문과 배포 기록 대조','evidence_ids':[d['id']],'reviewer':'untrusted-client'})
        final=call('POST','/ivd/impact-reviews/'+r['id']+'/confirm','qa',{'expected_token':r['token'],'reason':'별도 QA 검토 확정','reviewer':'spoof'},'demo-confirm').json();assert final['snapshot']['reviewer']=='synthetic-qa'
        audit=call('POST','/ivd/audit-cases',body={'product_id':'IVD-HIV-DEMO','markets':['EU'],'lot_ids':[a['lot_id']],'owner':'synthetic-author','reviewer':'synthetic-author'}).json()
        package=call('POST','/ivd/audit-cases/'+audit['id']+'/freeze','qa',{'reason':'가상 감사 동결','reviewer':'spoof'},'demo-freeze').json()
        raw=call('GET','/ivd/audit-packages/'+package['id']+'/zip','auditor').content
        (OUT/'audit.zip').write_bytes(raw);checked=verify(raw);assert checked['matches'];
        # Export trusted baseline independently from ZIP itself.
        import io,zipfile
        with zipfile.ZipFile(io.BytesIO(raw)) as z:(OUT/'trusted-manifest.json').write_bytes(z.read('manifest.json'))
        (OUT/'review.json').write_text(json.dumps(final,ensure_ascii=False,indent=2),encoding='utf-8')
        events=call('GET','/security/events','admin').json()
    result={'fictional':'가상 제품 · 검토용 예시','mode':'local ASGI / mock AI / synthetic accounts','external_ai_calls':0,'change_id':ch['id'],'review_id':r['id'],'final_id':final['id'],'qa':final['snapshot']['reviewer'],'invalid_evidence_rejected':draft['invalid_evidence_count'],'audit_package_id':package['id'],'zip_matches':checked['matches'],'security_event_count':len(events)}
    result['restore']=restore_check(OUT/'source.db',OUT/'backup.db',OUT/'restored.db')
    assert result['restore']['matches'] and all(result['restore']['restored_inventory']['document_audit_links'])
    (OUT/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    (ROOT/'reports/security/latest.json').write_text(json.dumps({'directory':str(OUT),'result':result},ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'directory':str(OUT),'result':result},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
