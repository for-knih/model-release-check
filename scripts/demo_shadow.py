"""Real local ASGI + isolated predictor demo, with version hold/activation/rollback evidence."""
import os,sys,json,secrets,hashlib,copy
from pathlib import Path
from uuid import uuid4
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'tests'))
OUT=ROOT/'reports/shadow'/('demo-'+uuid4().hex[:8]);OUT.mkdir(parents=True)
os.environ.update(DATABASE_URL='sqlite:///'+str(OUT/'demo.db'),APP_ENV='test',SECURITY_MODE='legacy')
from alembic import command
from alembic.config import Config
command.upgrade(Config(str(ROOT/'alembic.ini')),'head')
from backend.main import app
from backend.db import Session
from backend import security,shadow
from fastapi.testclient import TestClient
from test_ai_versions import seed_dataset,config,post,evaluate,judge,approve,activate,detail

def main():
    tokens={x:secrets.token_urlsafe(32) for x in ['author','qa','auditor','other-market']}
    with Session() as s:
        for role,token in tokens.items():s.add(security.Account(id='synthetic-'+role,token_hash=hashlib.sha256(token.encode()).hexdigest(),roles=['auditor' if role=='other-market' else role],grants=[{'product_id':'IVD-HIV-DEMO','market':'KR' if role=='other-market' else 'EU'}],active=True))
        s.commit()
    (OUT/'local.tokens.json').write_text(json.dumps(tokens),encoding='utf-8')
    with TestClient(app) as c:
        d=seed_dataset(c);d.update({x:{'Authorization':'Bearer '+tokens[x]} for x in ['author','qa']});os.environ.update(APP_ENV='local',SECURITY_MODE='enforce')
        d['policy']=post(c,'/ai-release-policies',{'dataset_id':d['dataset']['id'],'mandatory_case_ids':[d['critical_case']],'judgement_case_ids':[d['critical_case']],'min_pass_cases':1,'reason':'합성 내부 기준 · 비필수 개요서 사례는 알려진 초기 기준 미충족'},d['qa'])
        def register(name,variant,base=None,parent=None,delay=5):
            cfg=config(variant,name);cfg['inference']['mock_delay_ms']=delay
            return post(c,'/ai-versions',{'product_id':'IVD-HIV-DEMO','market':'EU','name':name,'baseline_id':base,'parent_id':parent,'config':cfg},d['author'])
        g=register('G','only_lot',delay=80);ge=evaluate(c,d,g);judge(c,d,g,ge);gd=approve(c,d,g,ge);gt=activate(c,d,g,gd)
        a=register('A','omit_lot',g['id']);ae=evaluate(c,d,a)
        p=post(c,'/shadow-policies',{'product_id':'IVD-HIV-DEMO','market':'EU','candidate_id':a['id'],'sample_basis_points':10000,'minimum_samples':2,'timeout_ms':30000,'concurrency_limit':1,'maximum_failure_rate':.2,'reason':'합성 섀도 내부 기준'},d['qa'])
        def request(key,review_id=None):return post(c,'/impact-reviews/'+(review_id or d['review']['id'])+'/shadow-jobs',{'request_id':key},d['author'],code=202)
        def get(r):
            x=c.get('/ivd/shadow-requests/'+r['id'],headers=d['qa']);assert x.status_code==200,x.text;return x.json()
        r=request('shadow-demo-1');assert request('shadow-demo-1')['id']==r['id'];security.run_job(r['job_id']);office=copy.deepcopy(get(r)['business_job']['result']);shadow.run_shadow(r['pair']['id']);one=get(r)
        assert one['pair']['state']=='succeeded',one['pair'];assert one['business_job']['result']==office
        assert len(one['comparison']['candidate']['mandatory_missing_ids'])==1
        assert one['comparison']['candidate']['processing_ms']<one['comparison']['baseline']['processing_ms']
        post(c,'/shadow-pairs/'+r['pair']['id']+'/reviews',{'verdict':'baseline_preferred','reason':'인용 원문과 필수 로트 적용 기록을 대조해 후보 누락 확인','evidence_ids':[d['document']['id']],'expected_token':one['comparison_token']},d['qa'],key='shadow-qa')
        insufficient=c.get('/ivd/shadow-policies/'+p['id']+'/summary',headers=d['qa']).json();assert insufficient['groups'][0]['quality_status']=='판정 보류'
        original_change=d['review']['snapshot']['document_changes'][0]
        separate=c.post('/ivd/changes',headers=d['author'],json={'product_id':'IVD-HIV-DEMO','base_revision_id':d['package']['product_revision_id'],'baseline_packages':{'EU':d['package']['id']},'document_replacements':{'EU':{original_change['before']:original_change['after']}},'reason':'별도 합성 사용설명서 변경 요청 · 두 번째 관찰','requester':'server-account'});assert separate.status_code==201,separate.text
        separate_review=post(c,'/changes/'+separate.json()['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['document']['id']]},d['author'])
        r2=request('shadow-demo-2',separate_review['id']);security.run_job(r2['job_id']);shadow.run_shadow(r2['pair']['id']);complete=get(r2)
        signal=post(c,'/shadow-policies/'+p['id']+'/analyze',{'reason':'필수 로트 누락 2건에 대한 검토 의뢰'},d['qa'])['signal'];assert signal
        gated=detail(c,d,a,ae)['gate'];post(c,'/ai-version-evaluations/'+ae['id']+'/judgements',{'case_id':d['critical_case'],'verdict':'insufficient','evidence_ids':[d['document']['id']],'reason':'로트 적용 재검토 설명·포함 목록이 부족함','expected_token':gated['review_token']},d['qa'])
        held=approve(c,d,a,ae,'hold');post(c,'/shadow-signals/'+signal['id']+'/link',{'decision_id':held['id'],'reason':'비교 근거 확인 후 후보 적용 보류'},d['qa'],code=200)
        report=post(c,'/shadow-policies/'+p['id']+'/reports',{'reason':'버전 전환 전 비교 결과 확정'},d['qa'],key='shadow-report')
        reporturl='/ivd/shadow-reports/'+report['id']+'/export';before=c.get(reporturl,headers=d['qa']).content
        for fmt,ext in [('json','json'),('markdown','md')]:
            response=c.get(reporturl+'?format='+fmt,headers={'Authorization':'Bearer '+tokens['auditor']});assert response.status_code==200;(OUT/('shadow-report.'+ext)).write_bytes(response.content)
        timeout_policy=post(c,'/shadow-policies',{'product_id':'IVD-HIV-DEMO','market':'EU','candidate_id':a['id'],'sample_basis_points':10000,'minimum_samples':1,'timeout_ms':1,'concurrency_limit':1,'reason':'합성 시간 초과 격리 확인'},d['qa']);timed=request('shadow-timeout');security.run_job(timed['job_id']);normal=copy.deepcopy(get(timed)['business_job']['result']);shadow.run_shadow(timed['pair']['id']);failed=get(timed);assert failed['pair']['failure_reason']=='timeout' and failed['business_job']['result']==normal
        b=register('B','complete',g['id'],a['id']);be=evaluate(c,d,b);judge(c,d,b,be);bd=approve(c,d,b,be);bt=activate(c,d,b,bd)
        def direct_work():
            x=post(c,'/impact-reviews/'+d['review']['id']+'/drafts',{'provider':'mock'},d['author']);assert x['shadow_request_id'];detail_result=c.get('/ivd/shadow-requests/'+x['shadow_request_id'],headers=d['qa']).json();shadow.run_shadow(detail_result['pair']['id']);return x
        after=direct_work();scope=detail(c,d,b)['scope'];issue=post(c,'/ai-active-settings/'+scope['id']+'/issues',{'case_ids':[d['critical_case']],'reason':'합성 운영 이슈'},d['author']);rollback=post(c,'/ai-active-settings/'+scope['id']+'/rollback',{'target_version_id':g['id'],'issue_id':issue['id'],'expected_active_version_id':b['id'],'expected_epoch':scope['epoch'],'reason':'이전 승인 버전으로 모의 복귀'},d['qa'],key='shadow-rollback');restored=direct_work()
        assert [office['used_setting_version_id'],after['used_setting_version_id'],restored['used_setting_version_id']]==[g['id'],b['id'],g['id']]
        assert c.get(reporturl,headers=d['qa']).content==before
        assert c.get(reporturl,headers={'Authorization':'Bearer '+tokens['other-market']}).status_code==404
        summary=c.get('/ivd/shadow-policies/'+p['id']+'/summary',headers=d['qa']).json();timeouts=c.get('/ivd/shadow-policies/'+timeout_policy['id']+'/summary',headers=d['qa']).json();history=c.get('/ivd/ai-active-settings/'+scope['id'],headers=d['qa']).json()
        data={'watermark':'합성 데이터 · 모의 평가','method':'real local ASGI + isolated subprocess / mock adapter','human_review_status':'리뷰 미실시','external_model_calls':0,'review_id':d['review']['id'],'baseline_id':g['id'],'candidate_a_id':a['id'],'candidate_b_id':b['id'],'regression_baseline_pass':ae['snapshot']['run_snapshot']['baseline']['metrics']['structural_pass_cases'],'regression_candidate_a_pass':ae['snapshot']['run_snapshot']['candidate']['metrics']['structural_pass_cases'],'mandatory_case_id':d['critical_case'],'request_ids':[r['id'],r2['id']],'first_comparison':one['comparison'],'minimum_sample_status':insufficient['groups'][0]['quality_status'],'normal_summary':summary,'timeout_summary':timeouts,'timeout_business_preserved':True,'hold_decision_id':held['id'],'signal_id':signal['id'],'report_id':report['id'],'frozen_report_preserved_after_activation_and_rollback':True,'work_version_ids':[office['used_setting_version_id'],after['used_setting_version_id'],restored['used_setting_version_id']],'transitions':history['transitions'],'cross_market_export_denied':True,'sampling_replay_reused':True}
        (OUT/'demo.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');(OUT/'version-history.json').write_text(json.dumps(history,ensure_ascii=False,indent=2),encoding='utf-8');(OUT/'version-history.md').write_bytes(c.get('/ivd/ai-active-settings/'+scope['id']+'/export?format=markdown',headers=d['qa']).content)
        (ROOT/'reports/shadow/latest.json').write_text(json.dumps({'directory':str(OUT),'result':data},ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({'directory':str(OUT),'normal_groups':summary['groups'],'timeout_groups':timeouts['groups'],'model_processing_ms':{'baseline':one['comparison']['baseline']['processing_ms'],'candidate':one['comparison']['candidate']['processing_ms'],'candidate_wall_ms':one['comparison']['candidate']['wall_ms']},'work_versions':data['work_version_ids']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
