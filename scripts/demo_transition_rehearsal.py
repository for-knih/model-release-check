"""Actual CLI/socket-API demonstration on isolated synthetic DBs; no deployment."""
import os,sys,json,socket,time,subprocess,urllib.request
from pathlib import Path
from uuid import uuid4
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pytest import MonkeyPatch
from scripts.migration_harness import setup_environment

def run():
 root=Path('reports/rehearsals')/('demo-'+uuid4().hex[:8]);root.mkdir(parents=True);mp=MonkeyPatch();data=setup_environment(mp);mp.undo();data['engine'].dispose();env=os.environ.copy();env.update(DATABASE_URL='sqlite:///'+data['control_db'].resolve().as_posix(),APP_ENV='test',SECURITY_MODE='enforce',PYTHONIOENCODING='utf-8',REHEARSAL_AUTHOR_TOKEN='synthetic-qms-author',REHEARSAL_QA_TOKEN='synthetic-qms-qa');sock=socket.socket();sock.bind(('127.0.0.1',0));port=sock.getsockname()[1];sock.close();log=(root/'local-api.log').open('w',encoding='utf-8');server=subprocess.Popen([sys.executable,'-m','uvicorn','backend.main:app','--host','127.0.0.1','--port',str(port)],stdout=log,stderr=log,env=env,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0));api='http://127.0.0.1:'+str(port)+'/ivd'
 try:
  for _ in range(60):
   try:
    with urllib.request.urlopen(api.rsplit('/ivd',1)[0]+'/openapi.json',timeout=2):break
   except Exception:time.sleep(.2)
  else:raise RuntimeError('로컬 리허설 API 시작 실패')
  def cli(name,args,expected):
   result=subprocess.run([sys.executable,'scripts/run_transition_rehearsal.py','--api-url',api,'--output-dir',str(root/name),*args],capture_output=True,text=True,encoding='utf-8',env=env,timeout=300);(root/(name+'-cli.txt')).write_text(result.stdout+'\n'+result.stderr,encoding='utf-8');assert result.returncode==expected,result.stdout+result.stderr;return json.loads(result.stdout.strip().splitlines()[-1])
  common=['--sandbox-id',data['artifacts']['good']]
  failed=cli('failed-v1',common+['--candidate-version','candidate-0026-v1-fault-profile','--run-key','demo-failed-run','--attempt-key','demo-first','--fault','missing_evidence','--qa-choice','hold'],1)
  replay=cli('failed-replay',common+['--candidate-version','candidate-0026-v1-fault-profile','--run-key','demo-failed-run','--attempt-key','demo-first','--fault','missing_evidence','--qa-choice','hold'],1);assert failed['attempt_id']==replay['attempt_id']
  retry=cli('retry-v1',['--run-id',failed['run_id'],'--attempt-key','demo-retry','--qa-choice','hold'],1)
  fixed=cli('fixed-v2',common+['--candidate-version','candidate-0026-v2-clean-profile','--parent-run-id',failed['run_id'],'--run-key','demo-fixed-run','--attempt-key','demo-fixed','--qa-choice','approve','--acknowledge-historical-unknowns'],0)
  outage=cli('recovery-api-outage',common+['--candidate-version','candidate-0026-outage-profile','--run-key','demo-outage','--attempt-key','demo-outage-attempt','--fault','restored_evidence_api_outage','--qa-choice','hold'],1)
  summary={'watermark':'합성 데이터 · 로컬 전환 리허설 측정값','control_database':str(data['control_db'].resolve()),'software_change_id':data['fixture']['change_id'],'sandbox_id':data['artifacts']['good'],'failed':failed,'replay':replay,'retry':retry,'fixed':fixed,'recovery_api_outage':outage,'baseline_app':'reporting-baseline-0025.1 (reporting/evidence compatibility build)','previous_schema':'0025','candidate_schema':'0026','migration_revision':'0026','transport':'actual CLI → localhost Uvicorn HTTP → isolated business API processes','human_review':'리뷰 미실시 · 합성 QA 계정'};(root/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
 finally:server.terminate();server.wait(timeout=10);log.close()
 print(root.resolve())
if __name__=='__main__':run()
