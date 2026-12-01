"""Execute negative and clean migration/recovery runs on separate synthetic databases."""
import sys,json
from pathlib import Path
from uuid import uuid4
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from pytest import MonkeyPatch
from backend import main,migration_validation as mv
from scripts.migration_harness import setup_environment,scenario,read

def run():
 root=Path('reports/data-migration')/('demo-'+uuid4().hex[:8]);root.mkdir(parents=True);mp=MonkeyPatch();env=setup_environment(mp)
 def save(name,data):(root/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 try:
  with TestClient(main.app) as c:
   results=scenario(c,env)
   for kind,rows in results.items():
    for label,value in rows.items():save(kind+'-'+label,value)
    aid=env['artifacts'][kind];data=read(c,'/migration-sandboxes/'+aid);save(kind+'-report',data);md=c.get('/ivd/migration-sandboxes/'+aid+'/export?format=markdown',headers={'Authorization':'Bearer synthetic-qms-qa'});assert md.status_code==200;(root/(kind+'-report.md')).write_bytes(md.content)
   approval=results['good']['approval'];frozen=c.get('/ivd/migration-decisions/'+approval['id']+'/export',headers={'Authorization':'Bearer synthetic-qms-qa'});assert frozen.status_code==200;save('approved-transition',frozen.json());md=c.get('/ivd/migration-decisions/'+approval['id']+'/export?format=markdown',headers={'Authorization':'Bearer synthetic-qms-qa'});assert md.status_code==200;(root/'approved-transition.md').write_bytes(md.content)
   summary={'watermark':mv.WATERMARK,'control_database':str(env['control_db'].resolve()),'software_change_id':env['fixture']['change_id'],'sandboxes':env['artifacts'],'source_schema':'0025','target_schema':'0026','source_deadline_count':4,'known_reference_count':3,'historical_review_needed_count':1,'bad_reconciliation_id':results['bad']['reconciliation']['id'],'bad_mismatch_count':results['bad']['reconciliation']['snapshot']['mismatch_count'],'bad_mismatches':results['bad']['reconciliation']['snapshot']['mismatches'],'good_reconciliation_id':results['good']['reconciliation']['id'],'good_mismatch_count':results['good']['reconciliation']['snapshot']['mismatch_count'],'recovery_id':results['good']['recovery']['id'],'actually_restored':results['good']['recovery']['snapshot']['actually_restored'],'recovery_passed':results['good']['recovery']['snapshot']['passed'],'approval_id':approval['id'],'unknown_deadline_id':env['fixture']['deadline_ids']['unknown'],'unknown_due_at':'2026-11-24T10:00:00+09:00','new_case_api':results['good']['reconciliation']['snapshot']['new_case_api'],'validation_code_sha256':mv.code_hash(),'actual_external_calls':0,'human_review':'리뷰 미실시 · 합성 QA 계정'};save('summary',summary)
 finally:env['engine'].dispose();mp.undo()
 print(root.resolve())
if __name__=='__main__':run()
