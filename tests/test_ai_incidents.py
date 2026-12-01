import copy
from sqlalchemy import select,func
from test_platform import client
from test_ai_versions import seed,genesis,register,evaluate,judge,approve,post
from test_shadow import policy,request,detail
from backend import security,shadow,rollout,ai_incidents as incidents,qa_feedback as qa
from backend.ivd_impact_review_models import ImpactDraft,ImpactReview

def prepared(c,S,monkeypatch):
 d=seed(c,S,monkeypatch);g,_,_,_=genesis(c,d);v=register(c,d,'limited','conditional_omit_lot',g['id']);ev=evaluate(c,d,v);judge(c,d,v,ev);approval=approve(c,d,v,ev)
 pol=policy(c,d,v);req=request(c,d,'shadow-proof');security.run_job(req['job_id']);shadow.run_shadow(req['pair']['id']);r=detail(c,d,req)
 post(c,'/shadow-pairs/'+req['pair']['id']+'/reviews',{'verdict':'equal','reason':'합성 사전 비교 완료','evidence_ids':[d['document']['id']],'expected_token':r['comparison_token']},d['qa'],key='proof-qa')
 report=post(c,'/shadow-policies/'+pol['id']+'/reports',{'reason':'합성 사전 검토 고정'},d['qa'],key='proof-report')
 group=post(c,'/rollout-groups',{'product_id':'IVD-HIV-DEMO','market':'EU','name':'합성 QA'},d['qa']);post(c,'/rollout-groups/'+group['id']+'/members',{'account_id':'release-qa'},d['qa'])
 criteria=post(c,'/rollout-criteria',{'product_id':'IVD-HIV-DEMO','market':'EU','name':'합성 필수 로트 기준'},d['qa'])
 p=post(c,'/rollout-plans',{'product_id':'IVD-HIV-DEMO','market':'EU','baseline_id':g['id'],'candidate_id':v['id'],'approval_id':approval['id'],'shadow_report_id':report['id'],'criteria_id':criteria['id'],'group_ids':[group['id']],'rate_basis_points':10000,'minimum_reviews':3,'reason':'합성 제한 적용'},d['author'])
 post(c,'/rollout-plans/'+p['id']+'/start',{'reason':'별도 QA 시작 승인','expected_token':p['review_token']},d['qa'],key='start')
 # A new saved change request, rather than mutating an existing frozen review.
 source=d['review']['snapshot'];replacement={x['before']:x['after'] for x in source['document_changes']}
 ch=c.post('/ivd/changes',headers=d['author'],json={'product_id':'IVD-HIV-DEMO','base_revision_id':source['base_revision_id'],'baseline_packages':{'EU':source['baseline_package_id']},'document_replacements':{'EU':replacement},'reason':'합성 설명서 변경 [LIMITED-LOT]','requester':'release-author'});assert ch.status_code==201,ch.text
 holdout=post(c,'/changes/'+ch.json()['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['document']['id']]},d['author'])
 d.update(g=g,v=v,plan=p,group=group,holdout=holdout['id'])
 return d

def job(c,d,key,review=None):return post(c,'/impact-reviews/'+(review or d['holdout'])+'/rollout-jobs',{'request_id':key,'group_id':d['group']['id'],'assigned_reviewer_id':'release-qa'},d['author'],code=202)
def incident(c,d,draft,key='incident'):
 return post(c,'/ai-incidents',{'product_id':'IVD-HIV-DEMO','market':'EU','version_id':d['v']['id'],'plan_revision_id':draft['revision_id'],'first_draft_id':draft['draft_id'],'error_type':'missing_impact','owner':'합성 조사 담당','due_date':'2026-12-10','reason':'필수 로트 적용 누락'},d['qa'],key=key)
def read(c,d,path):
 x=c.get('/ivd'+path,headers=d['qa']);assert x.status_code==200,x.text;return x.json()

def test_incident_scope_late_result_idempotency_close_and_permissions(client,monkeypatch):
 c,S=client;d=prepared(c,S,monkeypatch);a=job(c,d,'a');late=job(c,d,'late');security.run_job(a['job_id']);a=read(c,d,'/rollout-assignments/'+a['id']);i=incident(c,d,a)
 scope=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'최초 범위 확정'},d['qa'],key='scope');assert scope['impact_count']==1
 assert post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'최초 범위 확정'},d['qa'],key='scope')['impact_count']==1
 old=copy.deepcopy(scope['scope_revisions']);security.run_job(late['job_id']);new=read(c,d,'/ai-incidents/'+i['id']);assert len(new['new_discoveries'])==1 and new['scope_revisions']==old
 post(c,'/ai-incidents/'+i['id']+'/close',{'reason':'미완료 제한'},d['author'],key='close',code=409)
 assert c.get('/ivd/ai-incidents/'+i['id'],headers=d['other']).status_code==404
 post(c,'/ai-incident-targets/'+scope['targets'][0]['id']+'/reviews',{'state':'no_impact','reason':'다른 시장 자료 거부','evidence_ids':['KR-FOREIGN']},d['qa'],key='foreign',code=422)
 target=scope['targets'][0];body={'state':'no_impact','reason':'합성 QA 수동 대조 완료','evidence_ids':[d['document']['id']]}
 for _ in range(2):post(c,'/ai-incident-targets/'+target['id']+'/reviews',body,d['qa'],key='review')
 assert len(read(c,d,'/ai-incidents/'+i['id'])['targets'][0]['snapshot']['reviews'])==1

def test_stop_reassign_regenerate_and_regression_gate(client,monkeypatch):
 c,S=client;d=prepared(c,S,monkeypatch);a=job(c,d,'candidate');security.run_job(a['job_id']);a=read(c,d,'/rollout-assignments/'+a['id']);i=incident(c,d,a)
 scope=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'사고 범위 고정'},d['qa'],key='scope');target=scope['targets'][0]
 lot=next(x['id'] for doc in a['snapshot']['input']['candidates'] for x in doc['linked_records'] if x['kind']=='lot_application')
 pending=job(c,d,'pending')
 post(c,'/rollout-assignments/'+a['id']+'/reviews',{'outcome':'error','mandatory_missing_ids':[lot],'evidence_ids':[d['document']['id']],'reason':'QA 필수 로트 누락 확인'},d['qa'],key='missing')
 assert read(c,d,'/rollout-plans/'+d['plan']['id'])['state']=='stopped'
 r=read(c,d,'/impact-reviews/'+a['review_id'])
 for x in r['snapshot']['candidates']:
  post(c,'/impact-reviews/'+r['id']+'/decisions',{'expected_token':r['token'],'candidate_id':x['candidate_id'],'choice':'revise','reason':'오래된 초안 확인 거부 검증','evidence_ids':[d['document']['id']]},d['qa'],code=200)
 post(c,'/impact-reviews/'+r['id']+'/confirm',{'expected_token':r['token'],'reason':'중단된 초안 확정 거부'},d['qa'],key='stopped-confirm',code=409)
 assert job(c,d,'candidate')['version_id']==d['v']['id']
 with S() as s:assert s.get(security.AIJob,pending['job_id']).status=='cancelled'
 new=job(c,d,'after-stop');assert new['version_id']==d['g']['id']
 regen=post(c,'/rollout-assignments/'+a['id']+'/regenerate',{'request_id':'regen'},d['author'],code=202);security.run_job(regen['job_id']);result=read(c,d,'/rollout-assignments/'+regen['id']);assert result['version_id']==d['g']['id']
 post(c,'/ai-incident-targets/'+target['id']+'/reviews',{'state':'completed','reason':'기준 버전 재생성 대조','regenerated_draft_id':result['draft_id'],'evidence_ids':[d['document']['id']]},d['qa'],key='fixed')
 f=post(c,'/impact-drafts/'+a['draft_id']+'/feedback',{'item_index':0,'action':'modify','corrected_text':'로트 적용 기록을 반드시 재검토','reason':'필수 누락 QA 확인','evidence_ids':[d['document']['id']],'error_types':['missing_impact'],'human_judgement':'does_not_support'},d['qa'])
 post(c,'/review-feedback/'+f['id']+'/adopt',{'reason':'사고 재발 방지 채택'},d['qa'],code=200)
 expected=sorted(qa.universe(a['snapshot']['input']));spec={'feedback_id':f['id'],'parent_dataset_id':d['dataset']['id'],'impact_item_ids':expected,'evidence_ids':[d['document']['id']],'reason':'사고 필수 회귀'}
 link=post(c,'/ai-incident-targets/'+target['id']+'/regression',spec,d['qa']);assert post(c,'/ai-incident-targets/'+target['id']+'/regression',spec,d['qa'])['id']==link['id']
 pol=post(c,'/ai-release-policies',{'dataset_id':link['dataset_id'],'mandatory_case_ids':[link['case_id']],'judgement_case_ids':[link['case_id']],'min_pass_cases':1,'reason':'사고 필수 기준'},d['qa']);d['policy']=pol
 bad=register(c,d,'bad-fix','omit_lot',d['g']['id']);bad_eval=evaluate(c,d,bad)
 gates=read(c,d,'/ai-versions/'+bad['id']+'?evaluation_id='+bad_eval['id'])['gate'];assert any(b['code']=='incident_mandatory_failed' for b in gates['blockers'])
 good=register(c,d,'fixed','complete',d['g']['id']);ev=evaluate(c,d,good);assert all(x['structural_pass'] for x in ev['snapshot']['run_snapshot']['candidate']['cases'])
 assert read(c,d,'/qa-regression-datasets/'+d['dataset']['id'])['snapshot']==d['dataset']['snapshot']
def test_exported_result_correction_preserves_original_and_late_links(client,monkeypatch):
 c,S=client;d=prepared(c,S,monkeypatch);a=job(c,d,'exported');security.run_job(a['job_id']);a=read(c,d,'/rollout-assignments/'+a['id']);i=incident(c,d,a)
 initial=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'확정 전 최초 범위'},d['qa'],key='scope-before')
 def finalize(review_id,key):
  r=read(c,d,'/impact-reviews/'+review_id)
  for x in r['snapshot']['candidates']+r['snapshot']['manual_candidates']:
   post(c,'/impact-reviews/'+r['id']+'/decisions',{'expected_token':r['token'],'candidate_id':x['candidate_id'],'choice':'revise','reason':'원문과 변경 영향 확인','evidence_ids':[d['document']['id']]},d['qa'],code=200)
  return post(c,'/impact-reviews/'+r['id']+'/confirm',{'expected_token':r['token'],'reason':'별도 QA 승인'},d['qa'],key=key)
 f=finalize(a['review_id'],'original-final');url=f['json_url'];raw=c.get(url,headers=d['qa']).content
 newly=read(c,d,'/ai-incidents/'+i['id']);assert newly['impact_count']==1 and len(newly['new_discoveries'])==1
 confirmed=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'확정 보고서 연결 추가 발견'},d['qa'],key='scope-after');assert confirmed['impact_count']==1 and len(confirmed['scope_revisions'])==2 and not confirmed['new_discoveries']
 target=confirmed['targets'][0]
 post(c,'/rollout-plans/'+d['plan']['id']+'/stop',{'reason':'내보낸 결과 사고 검토'},d['qa'],key='stop')
 regen=post(c,'/rollout-assignments/'+a['id']+'/regenerate',{'request_id':'correction'},d['author'],code=202);assert regen['review_id']!=a['review_id'];security.run_job(regen['job_id']);corrected=finalize(regen['review_id'],'correction-final')
 post(c,'/ai-incident-targets/'+target['id']+'/reviews',{'state':'completed','reason':'새 개정본 QA 승인 완료','evidence_ids':[d['document']['id']],'correction_final_id':corrected['id']},d['qa'],key='corrected')
 assert c.get(url,headers=d['qa']).content==raw
 assert read(c,d,'/ai-incidents/'+i['id'])['targets'][0]['snapshot']['original']==initial['targets'][0]['snapshot']['original']
 post(c,'/ai-incidents/'+i['id']+'/close',{'reason':'정정 완료 근거 대조'},d['author'],key='close-complete')

 # Reopening is explicit and idempotent; old frozen scope remains available.
 before=read(c,d,'/ai-incidents/'+i['id'])['scope_revisions']
 for _ in range(2):
  reopened=post(c,'/ai-incidents/'+i['id']+'/reopen',{'reason':'추가 연결 조사 재개'},d['qa'],key='reopen')
  assert reopened['status']=='investigating' and reopened['scope_revisions']==before
 post(c,'/ai-incidents/'+i['id']+'/close',{'reason':'추가 조사 완료'},d['author'],key='reclosed')
