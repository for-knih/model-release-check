"""Run the QMS synthetic rule-change flow through the real API and calculator."""
import os,sys,json
from pathlib import Path
from uuid import uuid4
sys.path.insert(0,str(Path(__file__).resolve().parents[1]));sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
from sqlalchemy import create_engine
from alembic.config import Config
from alembic import command
from fastapi.testclient import TestClient
from pytest import MonkeyPatch
from backend import db,main,qms_software as qms
from test_qms_software import story

def run():
 root=Path('reports/qms-software')/('demo-'+uuid4().hex[:8]);root.mkdir(parents=True);url='sqlite:///'+(root/'demo.db').as_posix();os.environ['DATABASE_URL']=url;command.upgrade(Config('alembic.ini'),'head');engine=create_engine(url,connect_args={'check_same_thread':False,'timeout':30});S=db.sessionmaker(engine,expire_on_commit=False);mp=MonkeyPatch();mp.setenv('APP_ENV','test');mp.setenv('SECURITY_MODE','legacy')
 for name,module in list(sys.modules.items()):
  if name.startswith('backend.') and hasattr(module,'Session'):mp.setattr(module,'Session',S)
 def save(name,data):(root/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 try:
  with TestClient(main.app) as c:
   result=story(c,S,mp);d=result['data']
   for key in ('failed','missing','passed','decision','application','old_deadline','new_case'):save(key,result[key])
   cid=result['change']['id'];did=result['decision']['id'];export=c.get('/ivd/software-decisions/'+did+'/export',headers=d['qa']);assert export.status_code==200;save('validation-package',export.json());md=c.get('/ivd/software-decisions/'+did+'/export?format=markdown',headers=d['qa']);assert md.status_code==200;(root/'validation-package.md').write_bytes(md.content)
   save('summary',{'watermark':qms.WATERMARK,'change_id':cid,'change_revision':result['change']['revision'],'baseline_rule_id':d['base']['id'],'failed_candidate_rule_id':d['bad']['id'],'approved_candidate_rule_id':d['good']['id'],'failed_run_id':result['failed']['id'],'approved_run_id':result['passed']['id'],'failed_case_ids':[x['case_id'] for x in result['failed']['snapshot']['results'] if not x['passed']],'passed_cases':sum(x['passed'] for x in result['passed']['snapshot']['results']),'total_cases':len(result['passed']['snapshot']['results']),'decision_id':did,'application_id':result['application']['id'],'old_case_id':d['old']['id'],'old_deadline_id':result['old_deadline']['id'],'old_due_at':result['old_deadline']['due_at'],'new_case_id':result['new_case']['id'],'new_due_at':result['new_case']['current_deadlines']['initial']['due_at'],'provenance':result['passed']['snapshot']['provenance'],'actual_external_ai_calls':0,'human_review':'리뷰 미실시 · 합성 QA 계정'})
 finally:mp.undo();engine.dispose()
 print(root.resolve())
if __name__=='__main__':run()
