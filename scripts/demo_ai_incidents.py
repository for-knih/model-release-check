"""Local synthetic incident demonstration through the actual FastAPI application."""
import os,sys,json,copy,hashlib
from pathlib import Path
from uuid import uuid4
sys.path.insert(0,str(Path(__file__).resolve().parents[1]));sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
from pytest import MonkeyPatch
from sqlalchemy import create_engine
from alembic.config import Config
from alembic import command
from fastapi.testclient import TestClient
from backend import db,main,security,qa_feedback as qa
from test_ai_incidents import prepared,job,incident,read
from test_ai_versions import post,register,evaluate,judge,approve

def run():
 root=Path('reports/incidents')/('demo-'+uuid4().hex[:8]);root.mkdir(parents=True);url='sqlite:///'+(root/'demo.db').as_posix();os.environ['DATABASE_URL']=url
 cfg=Config('alembic.ini');command.upgrade(cfg,'head');engine=create_engine(url,connect_args={'check_same_thread':False,'timeout':30});S=db.sessionmaker(engine,expire_on_commit=False);mp=MonkeyPatch();mp.setenv('APP_ENV','test');mp.setenv('SECURITY_MODE','legacy');mp.setenv('PRIVATE_STORAGE',str(root/'private'))
 for name,module in list(sys.modules.items()):
  if name.startswith('backend.') and hasattr(module,'Session'):mp.setattr(module,'Session',S)
 def save(name,data):
  (root/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
 with TestClient(main.app) as c:
  d=prepared(c,S,mp);a=job(c,d,'unconfirmed');b=job(c,d,'exported');security.run_job(a['job_id']);security.run_job(b['job_id']);a=read(c,d,'/rollout-assignments/'+a['id']);b=read(c,d,'/rollout-assignments/'+b['id'])
  def finalize(rid,key):
   r=read(c,d,'/impact-reviews/'+rid)
   for x in r['snapshot']['candidates']+r['snapshot']['manual_candidates']:post(c,'/impact-reviews/'+rid+'/decisions',{'expected_token':r['token'],'candidate_id':x['candidate_id'],'choice':'revise','reason':'합성 QA 인용 원문 대조','evidence_ids':[d['document']['id']]},d['qa'],code=200)
   return post(c,'/impact-reviews/'+rid+'/confirm',{'expected_token':r['token'],'reason':'합성 QA 별도 승인'},d['qa'],key=key)
  original=finalize(b['review_id'],'original');original_bytes=c.get(original['json_url'],headers=d['qa']).content;(root/'original-export.json').write_bytes(original_bytes)
  i=incident(c,d,a);scope=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id'],b['draft_id']],'reason':'미확정·확정 결과 영향 범위 확정'},d['qa'],key='scope');save('scope-before',scope)
  lot=next(x['id'] for doc in a['snapshot']['input']['candidates'] for x in doc['linked_records'] if x['kind']=='lot_application')
  post(c,'/rollout-assignments/'+a['id']+'/reviews',{'outcome':'error','mandatory_missing_ids':[lot],'evidence_ids':[d['document']['id']],'reason':'QA 필수 로트 적용 누락 확인'},d['qa'],key='stop-missing')
  next_job=job(c,d,'after-stop');assert next_job['version_id']==d['g']['id'];security.run_job(next_job['job_id'])
  corrected=[]
  for n,source in enumerate((a,b)):
   regen=post(c,'/rollout-assignments/'+source['id']+'/regenerate',{'request_id':'regen-'+str(n)},d['author'],code=202);security.run_job(regen['job_id']);r=read(c,d,'/rollout-assignments/'+regen['id']);t=next(t for t in scope['targets'] if t['draft_id']==source['draft_id']);body={'state':'completed','reason':'기준 버전 재생성과 원문 대조','evidence_ids':[d['document']['id']],'regenerated_draft_id':r['draft_id']}
   if n==1:
    f=finalize(r['review_id'],'correction');body['correction_final_id']=f['id'];corrected.append(f);save('corrected-final',f)
   post(c,'/ai-incident-targets/'+t['id']+'/reviews',body,d['qa'],key='review-fixed-'+str(n))
  assert c.get(original['json_url'],headers=d['qa']).content==original_bytes
  f=post(c,'/impact-drafts/'+a['draft_id']+'/feedback',{'item_index':0,'action':'modify','corrected_text':'배포와 필수 로트 적용 기록을 함께 재검토','reason':'QA 누락 확인','evidence_ids':[d['document']['id']],'error_types':['missing_impact'],'human_judgement':'does_not_support'},d['qa']);post(c,'/review-feedback/'+f['id']+'/adopt',{'reason':'사고 실패 사례 채택'},d['qa'],code=200)
  t=next(t for t in scope['targets'] if t['draft_id']==a['draft_id']);link=post(c,'/ai-incident-targets/'+t['id']+'/regression',{'feedback_id':f['id'],'parent_dataset_id':d['dataset']['id'],'impact_item_ids':sorted(qa.universe(a['snapshot']['input'])),'evidence_ids':[d['document']['id']],'reason':'사고 필수 회귀 등록'},d['qa'])
  d['policy']=post(c,'/ai-release-policies',{'dataset_id':link['dataset_id'],'mandatory_case_ids':[link['case_id']],'judgement_case_ids':[link['case_id']],'min_pass_cases':1,'reason':'사고 필수 정책'},d['qa']);d['critical_case']=link['case_id']
  bad=register(c,d,'failed-fix','omit_lot',d['g']['id']);bad_eval=evaluate(c,d,bad);bad_gate=read(c,d,'/ai-versions/'+bad['id']+'?evaluation_id='+bad_eval['id'])['gate'];assert not bad_gate['can_apply']
  fixed=register(c,d,'fixed','complete',d['g']['id']);ev=evaluate(c,d,fixed);judge(c,d,fixed,ev);decision=approve(c,d,fixed,ev);save('corrective-evaluation',ev)
  closed=post(c,'/ai-incidents/'+i['id']+'/close',{'reason':'합성 대상 정정과 필수 회귀 평가 완료'},d['author'],key='close');save('incident-report',closed)
  md=c.get('/ivd/ai-incidents/'+i['id']+'/export?format=markdown',headers=d['qa']);assert md.status_code==200;(root/'incident-report.md').write_bytes(md.content)
  save('summary',{'watermark':'합성 데이터 · 모의 평가','incident_id':i['id'],'impact_count':closed['impact_count'],'original_final_id':original['id'],'original_export_sha256':hashlib.sha256(original_bytes).hexdigest(),'original_preserved':True,'corrected_final_ids':[f['id'] for f in corrected],'regression_case_id':link['case_id'],'dataset_id':link['dataset_id'],'bad_evaluation_id':bad_eval['id'],'bad_blockers':bad_gate['blockers'],'fixed_evaluation_id':ev['id'],'fixed_metrics':ev['snapshot']['run_snapshot']['candidate']['metrics'],'approval_id':decision['id'],'after_stop_version_id':next_job['version_id'],'baseline_version_id':d['g']['id'],'plan_id':d['plan']['id'],'candidate_version_id':d['v']['id'],'scope_revision_count':len(closed['scope_revisions']),'status':closed['status'],'live_external_calls':0,'human_review':'리뷰 미실시 · 합성 QA 계정 시연'})
 mp.undo();engine.dispose();print(root.resolve())
if __name__=='__main__':run()
