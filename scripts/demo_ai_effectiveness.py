"""Synthetic AI CAPA observation demo. Uses a server-side test clock, never a client as_of."""
import os,sys,json
from pathlib import Path
from datetime import datetime,timezone
from uuid import uuid4
sys.path.insert(0,str(Path(__file__).resolve().parents[1]));sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine
from pytest import MonkeyPatch
from fastapi.testclient import TestClient
from backend import db,main,ai_effectiveness as eff
from test_ai_effectiveness import story

def run():
 root=Path('reports/ai-effectiveness')/('demo-'+uuid4().hex[:8]);root.mkdir(parents=True);url='sqlite:///'+(root/'demo.db').as_posix();os.environ['DATABASE_URL']=url;command.upgrade(Config('alembic.ini'),'head')
 engine=create_engine(url,connect_args={'check_same_thread':False,'timeout':30});S=db.sessionmaker(engine,expire_on_commit=False);mp=MonkeyPatch();mp.setenv('APP_ENV','test');mp.setenv('SECURITY_MODE','legacy')
 for name,module in list(sys.modules.items()):
  if name.startswith('backend.') and hasattr(module,'Session'):mp.setattr(module,'Session',S)
 def save(name,data):(root/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 try:
  with TestClient(main.app) as c:
   result=story(c,S,mp,anchor=datetime(2026,11,23,tzinfo=timezone.utc));d=result['data'];cid=d['capa']['id'];headers=d['qa']
   for name in ('zero','pending','failed','corrected','passed','closed'):save(name,result[name])
   export=c.get('/ivd/capas/'+cid+'/ai-effectiveness/export',headers=headers);assert export.status_code==200;save('effectiveness-report',export.json())
   md=c.get('/ivd/capas/'+cid+'/ai-effectiveness/export?format=markdown',headers=headers);assert md.status_code==200;(root/'effectiveness-report.md').write_bytes(md.content)
   report=export.json();summary={'watermark':eff.WATERMARK,'incident_id':d['incident']['id'],'capa_id':cid,'fixed_version_id':d['fixed']['id'],'regression_evaluation_id':d['evaluation']['id'],'plans':[{'id':p['id'],'revision':p['revision']} for p in result['plans']],'stages':[{k:row['snapshot']['metrics'][k] for k in ('status','target_request_count','qa_completed_count','unreviewed_count','recurrence_count','recurrence_denominator','recurrence_rate')}|{'result_id':row['id']} for row in (result['pending'],result['failed'],result['passed'])],'closure_id':result['closed']['id'],'closure_result_id':result['closed']['result_id'],'capa_status':report['status'],'recurrence_review_count':len(report['plans'][-1]['recurrences']),'actual_external_ai_calls':0,'clock':'server-side synthetic clock; no client as_of parameter','human_review':'리뷰 미실시 · 합성 QA 계정'};save('summary',summary)
 finally:mp.undo();engine.dispose()
 print(root.resolve())
if __name__=='__main__':run()
