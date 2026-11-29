"""Isolated synthetic ASGI demo with enforced product/market roles and immutable dataset."""
import os,sys,json,secrets,hashlib
from pathlib import Path
from uuid import uuid4
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'tests'))
OUT=ROOT/'reports/qa-feedback'/('demo-'+uuid4().hex[:8]);OUT.mkdir(parents=True)
os.environ.update(DATABASE_URL='sqlite:///'+str(OUT/'demo.db'),APP_ENV='test',SECURITY_MODE='legacy')
from alembic import command
from alembic.config import Config
cfg=Config(str(ROOT/'alembic.ini'));command.upgrade(cfg,'head')
from backend.main import app
from backend import security
from backend.db import Session
from fastapi.testclient import TestClient
from test_ivd_impact_reviews import setup

def main():
    tokens={role:secrets.token_urlsafe(32) for role in ('author','qa','auditor','kr-reader')}
    with Session() as s:
        for role,token in tokens.items():s.add(security.Account(id='synthetic-'+role,token_hash=hashlib.sha256(token.encode()).hexdigest(),roles=['auditor' if role=='kr-reader' else role],grants=[{'product_id':'IVD-HIV-DEMO','market':'KR' if role=='kr-reader' else 'EU'}],active=True))
        s.commit()
    (OUT/'local.tokens.json').write_text(json.dumps(tokens),encoding='utf-8')
    with TestClient(app) as c:
        p,doc,e,plan,application,change,r=setup(c)
        os.environ.update(APP_ENV='local',SECURITY_MODE='enforce')
        def call(method,path,body=None,role='qa',code=None):
            x=c.request(method,'/ivd'+path,json=(body if path.endswith('/evidence') else {'reviewer':'client-spoof',**body}) if body is not None else None,headers={'Authorization':'Bearer '+tokens[role]})
            if code is not None:assert x.status_code==code,x.text
            else:assert x.status_code<400,x.text
            return x
        draft=call('POST','/impact-reviews/'+r['id']+'/drafts',{'provider':'mock','mock_omit_lot_reason':True},'author').json()
        body={'item_index':0,'action':'modify','corrected_text':'설명서 개정 시 연결된 배포 계획과 해당 로트의 실제 적용 기록을 함께 재검토한다.','reason':'원본 초안에 로트 적용 기록의 재검토 이유가 누락됨. 인용과 실제 적용 이력을 대조함.','evidence_ids':[doc['id'],e['id']],'error_types':['missing_impact','explanation_mismatch'],'human_judgement':'does_not_support'}
        f=call('POST','/impact-drafts/'+draft['id']+'/feedback',body).json();replay=call('POST','/impact-drafts/'+draft['id']+'/feedback',body).json();assert replay['id']==f['id']
        call('POST','/review-feedback/'+f['id']+'/adopt',{'reason':'합성 QA 검토 후 회귀 평가 사례로 채택'})
        ds=call('POST','/qa-regression-datasets',{'product_id':'IVD-HIV-DEMO','market':'EU','name':'가상 설명서 변경 QA 회귀 세트'},'author').json()
        # Independent expected set comes from the known records created by the fixture, not the detector output.
        cb={'dataset_id':ds['id'],'impact_item_ids':[doc['id'],plan['id'],application['id']],'evidence_ids':[doc['id'],e['id']],'reason':'설명서·배포 계획·로트 적용을 모두 포함해야 함'}
        case=call('POST','/review-feedback/'+f['id']+'/regression-case',cb).json();again=call('POST','/review-feedback/'+f['id']+'/regression-case',cb).json();assert case['case_id']==again['case_id']
        frozen=call('POST','/qa-regression-datasets/'+ds['id']+'/freeze',{'reason':'입력·기대 결과·참조 개정본 고정'}).json()
        run=call('POST','/qa-regression-datasets/'+ds['id']+'/runs',{'baseline':{'variant':'complete','model_version':'mock-baseline-v1','prompt_version':'mock-prompt-v1'},'candidate':{'variant':'omit_lot','model_version':'mock-candidate-v2','prompt_version':'mock-prompt-v2'}}).json()
        summary=call('GET','/qa-feedback-summary?product_id=IVD-HIV-DEMO&market=EU').json()
        assert summary['overall']['modified_item_count']==summary['overall']['reviewed_item_count']==1
        assert sum(x['reviewed_item_count'] for x in summary['by_error_type'])==2
        call('GET','/review-feedback/'+f['id'],role='kr-reader',code=404)
        call('GET','/qa-regression-runs/'+run['id']+'/export',role='kr-reader',code=404)
        for name,path in [('feedback','/review-feedback/'+f['id']+'/export'),('regression','/qa-regression-runs/'+run['id']+'/export'),('summary','/qa-feedback-summary/export?product_id=IVD-HIV-DEMO&market=EU')]:
            for fmt,ext in [('json','json'),('markdown','md')]:
                sep='&' if '?' in path else '?';response=call('GET',path+sep+'format='+fmt,role='auditor');(OUT/(name+'.'+ext)).write_bytes(response.content)
        # Source evidence revision changes do not rewrite frozen references or expected values.
        call('POST','/products/IVD-HIV-DEMO/evidence',{'key':e['key'],'title':'합성 증빙 Rev.2','summary':'가상 후속 근거 개정','citation':'가상://qa/r2','previous_id':e['id']},'author')
        assert call('GET','/qa-regression-datasets/'+ds['id']).json()==frozen
        result={'watermark':'가상 제품 · 검토용 예시','method':'local ASGI / mock AI / enforced local synthetic accounts','human_review_status':'리뷰 미실시','external_model_calls':0,'change_id':change['id'],'review_id':r['id'],'draft_id':draft['id'],'feedback_id':f['id'],'case_id':case['case_id'],'dataset_id':ds['id'],'dataset_version':frozen['version'],'dataset_digest':frozen['snapshot']['digest'],'run_id':run['id'],'server_rules':run['snapshot']['server_rules'],'baseline_metrics':run['snapshot']['baseline']['metrics'],'candidate_metrics':run['snapshot']['candidate']['metrics'],'regressed_case_ids':run['snapshot']['regressed_case_ids'],'summary':summary,'frozen_dataset_preserved_after_evidence_revision':True,'duplicate_feedback_reused':replay['id']==f['id'],'duplicate_case_reused':again['case_id']==case['case_id'],'cross_market_export_denied':True}
        assert result['baseline_metrics']['structural_pass_cases']==1 and result['candidate_metrics']['missing_impact_item_count']==1
        (OUT/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
        (ROOT/'reports/qa-feedback/latest.json').write_text(json.dumps({'directory':str(OUT),'result':result},ensure_ascii=False,indent=2),encoding='utf-8')
        print(json.dumps({'directory':str(OUT),'baseline':result['baseline_metrics'],'candidate':result['candidate_metrics'],'regressed_case_ids':result['regressed_case_ids'],'modification_rate':summary['overall']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
