from fastapi.testclient import TestClient
from backend import main,migration_validation as mv
from scripts.migration_harness import setup_environment,scenario,post,read

def test_migration_preflight_row_mismatch_unknown_rule_restore_and_retry(monkeypatch):
 env=setup_environment(monkeypatch)
 try:
  with TestClient(main.app) as c:scenario(c,env)
 finally:env['engine'].dispose()

def test_broken_approval_reference_and_record_loss_block_transition(monkeypatch):
 import sqlite3
 env=setup_environment(monkeypatch);aid=env['artifacts']['good']
 try:
  with TestClient(main.app) as c:
   pre=post(c,'/migration-sandboxes/'+aid+'/preflight',actor='qms-author');post(c,'/migration-sandboxes/'+aid+'/migrate',code=200,actor='qms-author');path=mv.files(type('A',(),{'id':aid})())/'target.db';fixture=env['fixture']
   with sqlite3.connect(path) as con:
    con.execute('delete from ivd_reporting_decisions where id=?',(fixture['decision_ids']['known'],));con.execute('delete from ivd_reporting_deadlines where id=?',(fixture['deadline_ids']['unconfirmed'],));con.commit()
   rec=post(c,'/migration-sandboxes/'+aid+'/reconcile');assert any(r['field']=='calculation_decision_id' for r in rec['snapshot']['mismatches']) and any(r['field']=='record' for r in rec['snapshot']['mismatches']);assert not read(c,'/migration-sandboxes/'+aid)['gate']['can_approve']
 finally:env['engine'].dispose()
