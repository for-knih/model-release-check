"""Child-process API probe; only runs against a registered copied synthetic database."""
import sys,json,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from backend.main import app

def run():
 path=Path(sys.argv[1]);pid=sys.argv[2];market=sys.argv[3];c=sqlite3.connect(path);head=c.execute('select version_num from alembic_version').fetchone()[0]
 if head!='0026':raise RuntimeError('probe schema mismatch')
 headers={'Authorization':'Bearer synthetic-qms-author'}
 with TestClient(app) as client:
  x=client.post('/ivd/complaints',headers=headers,json={'reviewer':'synthetic-author','product_id':pid,'market':market,'lot_number':None,'received_on':'2026-11-24','problem_type':'outdated_ifu','description':'가상 제품 · 데이터 전환 API 검증','observed_facts':'합성 자료','owner':'가상 담당','due_date':'2026-12-30','synthetic':True});assert x.status_code==201,x.text
  x=client.post('/ivd/reporting-cases',headers=headers,json={'reviewer':'synthetic-author','source_kind':'complaint','source_id':x.json()['id'],'market':market,'owner':'가상 QA','received_on':'2026-11-24','awareness_at':'2026-11-24T10:00:00+09:00'});assert x.status_code==201,x.text
  data=x.json();due=data['current_deadlines']['initial'];actual={'status':due['status'],'due_at':due['due_at'],'rule_id':due['rule']['id']}
  expected_rule=c.execute("select candidate_id from ivd_sw_changes where id=(select active_change_id from ivd_sw_settings where product_id=? and market=?)",(pid,market)).fetchone()[0];expected={'status':'confirmed','due_at':'2026-11-26T10:00:00+09:00','rule_id':expected_rule}
  print(json.dumps({'passed':actual==expected,'actual':actual,'expected':expected,'case_id':data['id'],'deadline_id':due['id'],'request_path':'POST /ivd/reporting-cases','method':'actual FastAPI TestClient in isolated process','watermark':'가상 제품 · 데이터 전환 검증 예시'},ensure_ascii=False))
  assert actual==expected
if __name__=='__main__':
 try:run()
 except Exception as exc:print(json.dumps({'passed':False,'error_type':type(exc).__name__}));sys.exit(1)
