import sys,json,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from backend.baseline_reporting_v0025 import app,APP_VERSION

def run():
 spec=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'));headers={'Authorization':'Bearer synthetic-qms-author'};checks={};details={}
 with TestClient(app) as c:
  h=c.get('/health');checks['schema_compatible']=h.status_code==200 and h.json()['schema_version']=='0025' and h.json()['app_version']==APP_VERSION;details['health']=h.json()
  old=c.get('/ivd/reporting-cases/'+spec['case_id'],headers=headers);checks['existing_case_read']=old.status_code==200
  if old.status_code==200:
   deadline=next(d for d in old.json()['deadlines'] if d['id']==spec['deadline_id']);checks['confirmed_deadline_preserved']=deadline['snapshot']==spec['deadline_snapshot'];checks['evidence_link_preserved']=spec['evidence_id'] in old.json()['evidence_ids'];details['existing_deadline']=deadline
  e=c.get('/ivd/evidence/'+spec['evidence_id']+'?market='+spec['market'],headers=headers);checks['evidence_revision_read']=e.status_code==200 and e.json()['revision']==spec['evidence_revision'];details['evidence_status']=e.status_code
  cp=c.post('/ivd/complaints',headers=headers,json={'product_id':spec['product_id'],'market':spec['market'],'description':'가상 제품 · 업무 복구 신규 접수'});checks['new_source_registered']=cp.status_code==201
  if cp.status_code==201:
   new=c.post('/ivd/reporting-cases',headers=headers,json={'product_id':spec['product_id'],'market':spec['market'],'source_id':cp.json()['id']});checks['new_case_registered']=new.status_code==201 and new.json()['status']=='confirmed' and new.json()['due_at']=='2026-11-26T10:00:00+09:00';details['new_case']=new.json()
 result={'passed':all(checks.values()),'checks':checks,'details':details,'app_version':APP_VERSION,'method':'actual ASGI TestClient in separate baseline-app process','synthetic_evidence_api_outage':os.getenv('REHEARSAL_BASELINE_FAIL_EVIDENCE')=='1'};print(json.dumps(result,ensure_ascii=False));return 0 if result['passed'] else 1
if __name__=='__main__':
 try:sys.exit(run())
 except Exception as exc:print(json.dumps({'passed':False,'error_type':type(exc).__name__}));sys.exit(2)
