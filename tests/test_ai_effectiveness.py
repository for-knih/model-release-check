import copy,json
from datetime import datetime,timedelta,timezone
from sqlalchemy import select,func
from test_platform import client
from test_ai_versions import seed,genesis,register,evaluate,judge,approve,activate,post
from test_ai_incidents import read
from backend import security,rollout,ai_incidents as incidents,qa_feedback as qa,ai_effectiveness as eff,ivd

class Clock:
 def __init__(self,mp):
  self.value=datetime(2030,1,1,tzinfo=timezone.utc);mp.setattr(eff,'now',lambda:self.value);mp.setattr(ivd,'now',lambda:self.value.isoformat())
 def at(self,value):self.value=value;security._buckets.clear()

def prepare(c,S,mp):
 security._buckets.clear();d=seed(c,S,mp);g,_,_,_=genesis(c,d);problem=register(c,d,'problem','conditional_omit_lot',g['id']);ev=evaluate(c,d,problem);judge(c,d,problem,ev);dec=approve(c,d,problem,ev);activate(c,d,problem,dec)
 d['source']=d['review']['snapshot'];r=new_review(c,d,'first [LIMITED-LOT]');a=make_job(c,d,r,'first');security.run_job(a['job_id']);a=read(c,d,'/rollout-assignments/'+a['id'])
 i=post(c,'/ai-incidents',{'product_id':'IVD-HIV-DEMO','market':'EU','version_id':problem['id'],'first_draft_id':a['draft_id'],'error_type':'missing_impact','owner':'합성 QA','due_date':'2030-01-10','reason':'필수 로트 적용 검토 누락'},d['qa'],key='incident')
 scope=post(c,'/ai-incidents/'+i['id']+'/scope',{'draft_ids':[a['draft_id']],'reason':'최초 실패 확인'},d['qa'],key='scope');target=scope['targets'][0]
 f=post(c,'/impact-drafts/'+a['draft_id']+'/feedback',{'item_index':0,'action':'modify','corrected_text':'필수 로트 적용 항목 재검토','reason':'합성 QA 확인','evidence_ids':[d['document']['id']],'error_types':['missing_impact'],'human_judgement':'does_not_support'},d['qa']);post(c,'/review-feedback/'+f['id']+'/adopt',{'reason':'필수 회귀 채택'},d['qa'],code=200)
 link=post(c,'/ai-incident-targets/'+target['id']+'/regression',{'feedback_id':f['id'],'parent_dataset_id':d['dataset']['id'],'impact_item_ids':sorted(qa.universe(a['snapshot']['input'])),'evidence_ids':[d['document']['id']],'reason':'사고 필수 사례'},d['qa'])
 d['policy']=post(c,'/ai-release-policies',{'dataset_id':link['dataset_id'],'mandatory_case_ids':[link['case_id']],'judgement_case_ids':[link['case_id']],'min_pass_cases':1,'reason':'필수 회귀'},d['qa']);d['critical_case']=link['case_id'];fixed=register(c,d,'fixed','complete',problem['id']);e=evaluate(c,d,fixed);judge(c,d,fixed,e);dec=approve(c,d,fixed,e);activate(c,d,fixed,dec)
 cpa=post(c,'/ai-incidents/'+i['id']+'/capas',{'title':'AI 필수 로트 검토 누락 개선','owner':'합성 조치 담당','due_date':'2030-01-10'},d['author']);d.update(incident=i,capa=cpa,fixed=fixed,evaluation=e,original_assignment=a)
 d['evidence']=next(eid for eid,ref in a['snapshot']['input']['allowed_evidence'].items() if ref['kind']=='evidence')
 return d

def new_review(c,d,name):
 src=d['source'];replacement={x['before']:x['after'] for x in src['document_changes']}
 x=c.post('/ivd/changes',headers=d['author'],json={'product_id':'IVD-HIV-DEMO','base_revision_id':src['base_revision_id'],'baseline_packages':{'EU':src['baseline_package_id']},'document_replacements':{'EU':replacement},'reason':'합성 관찰 '+name,'requester':'release-author'});assert x.status_code==201,x.text
 return post(c,'/changes/'+x.json()['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['document']['id']]},d['author'])
def make_job(c,d,r,key):return post(c,'/impact-reviews/'+r['id']+'/rollout-jobs',{'request_id':key},d['author'],code=202)
def qa_review(c,d,a,key,error=False):
 snap=read(c,d,'/rollout-assignments/'+a['id'])['snapshot']['input'];lot=next(x['id'] for doc in snap['candidates'] for x in doc['linked_records'] if x['kind']=='lot_application')
 return post(c,'/rollout-assignments/'+a['id']+'/reviews',{'outcome':'error' if error else 'pass','mandatory_missing_ids':[lot] if error else [],'error_types':['missing_impact'] if error else [],'evidence_ids':[d['document']['id']],'reason':'합성 QA 원문·필수 항목 대조'},d['qa'],key=key)
def action(c,d,name):
 x=post(c,'/capas/'+d['capa']['id']+'/actions',{'kind':'rework' if name=='rework' else 'corrective','description':name,'owner':'합성 담당','due_date':'2030-01-10'},d['author']);return next(a for a in x['actions'] if a['id']==x['created_action_id'])
def plan(c,d,start,end,parent=None):
 return post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-plans',{'incident_id':d['incident']['id'],'version_id':d['fixed']['id'],'evaluation_id':d['evaluation']['id'],'parent_id':parent,'observation_start':start.isoformat(),'observation_end':end.isoformat(),'minimum_reviews':5,'maximum_recurrence_rate':0,'owner':'합성 QA 담당','reason':'내부 검토 기준 예시: 5건 이상·동일 오류 0건'},d['author'])
def confirm(c,d,p,key):return post(c,'/ai-effectiveness-plans/'+p['id']+'/confirm',{'reason':'관찰 시작 전 기준 확정'},d['qa'],key=key)
def execute(c,d,a):return post(c,'/capas/'+d['capa']['id']+'/actions/'+a['id']+'/complete',{'evidence_ids':[d['evidence']],'note':'조치 실행 합성 증빙'},d['qa'],code=200)
def evaluate_plan(c,d,p):return post(c,'/ai-effectiveness-plans/'+p['id']+'/evaluate',{'reason':'합성 QA 효과성 결과 확정'},d['qa'])
def observe(c,d,name,error=False):
 r=new_review(c,d,name);a=make_job(c,d,r,name);security.run_job(a['job_id']);qa_review(c,d,a,'qa-'+name,error);return r,a

def story(c,S,mp,anchor=None):
 clock=Clock(mp)
 if anchor:clock.at(anchor)
 d=prepare(c,S,mp);t=clock.value;start=t+timedelta(hours=1);end=t+timedelta(hours=2);a1=action(c,d,'corrective');p1=plan(c,d,start,end)
 # The plan is not editable and cannot be confirmed at/after its start.
 confirm(c,d,p1,'confirm-1');execute(c,d,a1);clock.at(start)
 zero=evaluate_plan(c,d,p1);assert zero['snapshot']['metrics']['recurrence_rate'] is None and zero['status']=='pending'
 observed=[]
 for n in range(3):
  clock.at(start+timedelta(minutes=n+1));observed.append(observe(c,d,'first-'+str(n)))
 pending=evaluate_plan(c,d,p1);assert pending['snapshot']['metrics']['qa_completed_count']==3 and pending['status']=='pending'
 post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-close',{'result_id':pending['id'],'reason':'대기 결과 종결 제한'},d['qa'],key='pending-close',code=409)
 # Same request, new job + new QA revision still counts once.
 clock.at(start+timedelta(minutes=5));r,a=observed[0];retry=make_job(c,d,r,'retry');security.run_job(retry['job_id']);qa_review(c,d,retry,'qa-retry')
 for n in range(3,5):
  clock.at(start+timedelta(minutes=10+n));observed.append(observe(c,d,'first-'+str(n),error=n==4))
 with S() as s:assert s.scalar(select(func.count()).select_from(eff.Recurrence))==1
 clock.at(end-timedelta(microseconds=1));assert evaluate_plan(c,d,p1)['status']=='pending'
 clock.at(end);failed=evaluate_plan(c,d,p1);assert failed['status']=='failed' and failed['snapshot']['metrics']['recurrence_count']==1 and failed['snapshot']['metrics']['recurrence_denominator']==5
 assert evaluate_plan(c,d,p1)['id']==failed['id']
 with S() as s:assert s.scalar(select(func.count()).select_from(eff.Recurrence))==1
 post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-close',{'result_id':failed['id'],'reason':'미달 결과 종결 제한'},d['qa'],key='failed-close',code=409)
 # Correction updates the next evaluation, never the frozen failed result.
 frozen=copy.deepcopy(failed);clock.at(end+timedelta(minutes=1));qa_review(c,d,observed[-1][1],'qa-corrected');corrected=evaluate_plan(c,d,p1);assert corrected['status']=='passed' and failed==frozen
 preserved=read(c,d,'/ai-effectiveness-plans/'+p1['id']);assert next(r for r in preserved['results'] if r['id']==failed['id'])['snapshot']==frozen['snapshot']
 clock.at(end+timedelta(minutes=2));a2=action(c,d,'rework');start2=end+timedelta(hours=1);end2=end+timedelta(hours=2);p2=plan(c,d,start2,end2,p1['id']);confirm(c,d,p2,'confirm-2');execute(c,d,a2)
 second=[]
 for n in range(5):
  clock.at(start2+timedelta(minutes=n+1));second.append(observe(c,d,'second-'+str(n)))
 clock.at(end2);passed=evaluate_plan(c,d,p2);assert passed['status']=='passed' and passed['snapshot']['metrics']['qa_completed_count']==5 and passed['snapshot']['metrics']['recurrence_count']==0
 initial_pass=copy.deepcopy(passed);clock.at(end2+timedelta(seconds=1));qa_review(c,d,second[-1][1],'qa-second-correction')
 updated=evaluate_plan(c,d,p2)
 post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-close',{'result_id':initial_pass['id'],'reason':'정정 이전 근거 종결 거부'},d['qa'],key='stale-result',code=409)
 passed=updated
 body={'result_id':passed['id'],'reason':'필수 조치·회귀·관찰 결과 검토 완료'}
 closed=post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-close',body,d['qa'],key='closed')
 assert post(c,'/capas/'+d['capa']['id']+'/ai-effectiveness-close',body,d['qa'],key='closed')['id']==closed['id']
 with S() as s:assert s.scalar(select(func.count()).select_from(eff.Closure))==1
 assert c.get('/ivd/capas/'+d['capa']['id']+'/ai-effectiveness/export',headers=d['other']).status_code==404
 return {'data':d,'clock':clock,'zero':zero,'pending':pending,'failed':failed,'corrected':corrected,'passed':passed,'closed':closed,'plans':[p1,p2],'observed':observed}

def test_effectiveness_wait_failure_rework_pass_frozen_qa_and_close_retry(client,monkeypatch):
 c,S=client;story(c,S,monkeypatch)

def test_plan_boundaries_scope_and_missing_values(client,monkeypatch):
 c,S=client;d=prepare(c,S,monkeypatch);clock=Clock(monkeypatch);t=clock.value;a=action(c,d,'corrective');p=plan(c,d,t+timedelta(hours=1),t+timedelta(hours=2))
 clock.at(t+timedelta(hours=1));post(c,'/ai-effectiveness-plans/'+p['id']+'/confirm',{'reason':'시작 경계에서 사후 확정 거부'},d['qa'],key='late',code=409)
 clock.at(t);confirm(c,d,p,'on-time');execute(c,d,a);clock.at(t+timedelta(hours=1));r,job=observe(c,d,'boundary')
 # Valid product/market/version source records must all match before aggregation.
 with S() as s:
  row=s.get(rollout.Assignment,job['id']);original=(row.product_id,row.market,row.version_id);monitor=s.get(eff.AIPlan,p['id']);assert eff.aggregate(s,monitor)['qa_completed_count']==1
  for field,value in [('product_id','IVD-COVID-DEMO'),('market','KR'),('version_id',d['original_assignment']['version_id'])]:
   old=getattr(row,field);setattr(row,field,value);s.flush();assert eff.aggregate(s,monitor)['target_request_count']==0;setattr(row,field,old);s.flush()
  row.created_at=(t+timedelta(hours=2)).isoformat();s.flush();assert eff.aggregate(s,monitor)['target_request_count']==0;s.rollback()
 assert c.get('/ivd/ai-effectiveness-plans/'+p['id'],headers=d['other']).status_code==404

 post(c,'/rollout-assignments/'+job['id']+'/reviews',{'outcome':'error','evidence_ids':[d['document']['id']],'reason':'오류 유형 미확정'},d['qa'],key='unclassified',code=422)
 post(c,'/rollout-assignments/'+job['id']+'/reviews',{'outcome':'hold','evidence_ids':[d['document']['id']],'reason':'근거 추가 확인 중'},d['qa'],key='qa-hold')
 with S() as s:
  stats=eff.aggregate(s,s.get(eff.AIPlan,p['id']));assert stats['qa_completed_count']==0 and stats['unreviewed_count']==1 and stats['recurrence_rate'] is None
