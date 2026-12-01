from fastapi.testclient import TestClient
from sqlalchemy import select,func
from backend import main,rehearsals as rh
from scripts.migration_harness import setup_environment,post,read

def register(c,env,fault,key,parent=None):
 return post(c,'/rehearsals',{'sandbox_id':env['artifacts']['good'],'candidate_app_version':'candidate-0026-'+key,'fault':fault,'parent_id':parent},actor='qms-author',key=key)
def attempt(c,run,key):return post(c,'/rehearsals/'+run['id']+'/attempts',actor='qms-author',key=key)
def execute(c,a):return post(c,'/rehearsal-attempts/'+a['id']+'/execute',actor='qms-author',code=200)
def review(c,a,choice,key,code=201):
 sql=next(s['snapshot'] for s in a['steps'] if s['name']=='sql_reconciliation');acks=[x['target_id'] for x in sql.get('comparison',{}).get('classifications',[]) if x['category']=='확인 필요'] if choice=='approve' else []
 return post(c,'/rehearsal-attempts/'+a['id']+'/decisions',{'choice':choice,'acknowledged_ids':acks},actor='qms-qa',key=key,code=code)
def story(c,env):
 failed=register(c,env,'missing_evidence','failed-v1');a=attempt(c,failed,'first-attempt');result=execute(c,a);assert result['transition_status']=='failed' and result['recovery_status']=='complete' and result['display_status']=='전환 실패 · 복구 완료'
 states={s['name']:s for s in result['steps']};assert states['candidate_api']['status']=='blocked' and states['restore_database']['snapshot']['actually_restored'] and states['restore_sql']['status']=='passed' and states['baseline_business_api']['snapshot']['business_api']['passed'];assert result['snapshot']['local_recovery_elapsed_seconds']>0
 path=rh.root_for(type('R',(),{'id':failed['id'],'sandbox_id':failed['sandbox_id']})(),type('A',(),{'id':a['id']})())/'failed-or-candidate.db';assert path.exists();hash_before=rh.mv.digest_file(path)
 assert len(execute(c,a)['steps'])==len(result['steps']);review(c,result,'approve','cannot-approve-recovery',409);held=review(c,result,'hold','qa-hold')
 retried=attempt(c,failed,'retry-attempt');retry_result=execute(c,retried);assert retry_result['version']==2 and retry_result['parent_id']==a['id'] and retry_result['snapshot']['retry_from']=='sql_reconciliation' and retry_result['recovery_status']=='complete';assert rh.mv.digest_file(path)==hash_before
 fixed=register(c,env,'none','fixed-v2',failed['id']);second=attempt(c,fixed,'fixed-attempt');passed=execute(c,second);assert passed['transition_status']=='passed' and passed['recovery_status']=='not_needed';approved=review(c,passed,'approve','qa-approved');assert review(c,passed,'approve','qa-approved')['id']==approved['id']
 read(c,'/rehearsal-attempts/'+passed['id'],actor='qms-eu',code=404)
 with env['Session']() as s:
  assert s.scalar(select(func.count()).select_from(rh.Attempt))==3
  assert s.scalar(select(func.count()).select_from(rh.Review))==2
  assert s.get(rh.Attempt,a['id']).transition_status=='failed'
 return {'failed_run':failed,'failed_attempt':result,'held_review':held,'retry_attempt':retry_result,'fixed_run':fixed,'passed_attempt':read(c,'/rehearsal-attempts/'+passed['id']),'approved_review':approved}

def test_failed_transition_recovery_retry_history_and_new_candidate_approval(monkeypatch):
 env=setup_environment(monkeypatch)
 try:
  with TestClient(main.app) as c:story(c,env)
 finally:env['engine'].dispose()

def test_restore_pass_but_evidence_api_failure_is_business_recovery_failure(monkeypatch):
 env=setup_environment(monkeypatch)
 try:
  with TestClient(main.app) as c:
   run=register(c,env,'restored_evidence_api_outage','outage');a=attempt(c,run,'outage-attempt');result=execute(c,a);steps={s['name']:s for s in result['steps']};assert steps['restore_database']['status']=='passed' and steps['restore_sql']['status']=='passed' and steps['baseline_business_api']['status']=='failed';assert steps['baseline_business_api']['snapshot']['business_api']['details']['evidence_status']==503;assert result['recovery_status']=='failed' and result['snapshot']['local_recovery_elapsed_seconds'] is None and result['display_status']=='전환 실패 · 업무 복구 실패';review(c,result,'approve','outage-approve',409)
 finally:env['engine'].dispose()
