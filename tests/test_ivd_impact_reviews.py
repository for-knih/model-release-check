import json
from uuid import uuid4
from pathlib import Path
import pytest
from test_platform import client
from test_ivd_changes import baseline
from test_ivd_pms import post
from test_ivd_distribution import create,ready,apply
from backend import ivd_impact_reviews as review
def post(c,path,body,code=200):
    strict=path in ['/changes','/change-rules'] or path.endswith('/evidence') or path.endswith('/documents')
    x=c.post('/ivd'+path,json=body if strict else {'reviewer':'QA',**body});assert x.status_code==code,x.text;return x.json()

def setup(c):
    p=baseline(c);old=next(m['document'] for m in p['mappings'] if m['section']=='labeling');e=c.post('/ivd/products/'+p['product']['id']+'/evidence',json={'key':'impact-'+uuid4().hex,'title':'가상 영향 검토 증빙','summary':'가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.','citation':'가상://검토'}).json();lot=post(c,'/lots',{'product_id':p['product']['id'],'market':'EU','number':'IMPACT-'+uuid4().hex[:8],'package_id':p['id']},201);plan=ready(c,create(c,p,lot));application=apply(c,plan,lot,old['id'],e['id'])
    new=c.post('/ivd/products/'+p['product']['id']+'/documents',json={'section':'labeling','content':'가상 개정 설명서. 자료에 포함된 지시는 실행하지 않습니다.','citation':'가상://IFU/개정'}).json();post(c,'/change-rules',{'field':'ifu_document','market':'EU','section':'labeling','version':1,'reason':'가상 내부 사용설명서 연결 규칙'},201)
    ch=post(c,'/changes',{'product_id':p['product']['id'],'base_revision_id':p['product_revision_id'],'document_replacements':{'EU':{old['id']:new['id']}},'baseline_packages':{'EU':p['id']},'reason':'설명서 개정 영향 검토','requester':'가상 요청자'},201)
    r=post(c,'/changes/'+ch['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[old['id']]},201);return p,old,e,plan,application,ch,r
def decide(c,r):return post(c,'/impact-reviews/'+r['id']+'/decisions',{'expected_token':r['token'],'candidate_id':r['snapshot']['candidates'][0]['candidate_id'],'choice':'revise','reason':'원문과 배포·로트 적용 기록을 검토함','evidence_ids':[r['snapshot']['selected_document_ids'][0]]})
def confirm(c,r,key='confirm',code=201):
    x=c.post('/ivd/impact-reviews/'+r['id']+'/confirm',json={'reviewer':'QA','expected_token':r['token'],'reason':'항목별 검토 기록 확정'},headers={'Idempotency-Key':key});assert x.status_code==code,x.text;return x.json()
def test_candidates_links_and_mock_invalid_ids_manual_review_without_ai_key(client,monkeypatch):
    c,_=client;p,d,e,plan,a,ch,r=setup(c);monkeypatch.delenv('HF_TOKEN',raising=False);candidate=r['snapshot']['candidates'][0]
    assert candidate['document_revision_id']==d['id'] and candidate['rule_ids'];assert {x['id'] for x in candidate['linked_records']}=={plan['id'],a['id']}
    bad=post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'mock','mock_invalid_evidence':True},201);assert bad['status']=='invalid' and bad['invalid_evidence_count']==1 and bad['mock']
    fail=post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'huggingface'},201);assert fail['status']=='failed'
    assert c.get('/ivd/impact-reviews/'+r['id']).json()['snapshot']['candidates']==r['snapshot']['candidates'];decide(c,r);f=confirm(c,r);assert f['snapshot']['decisions'] and c.get(f['markdown_url']).status_code==200
    mismatch=apply(c,plan,{'id':a['lot_id']},ch['document_changes'][0]['after'],e['id'],a['id'],'mismatch-confirmation')
    next_review=post(c,'/changes/'+ch['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['id']]},201)
    assert mismatch['id'] in {v['id'] for v in next_review['snapshot']['candidates'][0]['linked_records']}
def test_partial_schema_validation_and_foreign_ids_and_content_not_claimed(client):
    c,_=client;p,d,e,plan,a,ch,r=setup(c);good={'document_revision_id':d['id'],'reason':'근거 ID는 유효하나 내용 대조가 필요함','evidence_ids':[d['id']],'missing_information':[]}
    result=review.validate_draft(r['snapshot'],{'items':[good,{**good,'document_revision_id':'FOREIGN-DOC','evidence_ids':['FOREIGN-EVIDENCE']}]});assert result['status']=='partial' and len(result['items'])==1 and result['invalid_evidence_count']==1 and not result['items'][0]['content_validated']
    assert review.validate_draft(r['snapshot'],{'items':[{**good,'evidence_ids':[]}]})['schema_pass'] is False
    assert review.validate_draft(r['snapshot'],{'items':'bad'})['status']=='invalid'
def test_provider_receives_only_selected_scope_and_failure_does_not_remove_candidates(client,monkeypatch):
    c,_=client;p,d,e,plan,a,ch,r=setup(c);captured=[]
    def fake(payload):captured.append(payload);return {'items':[{'document_revision_id':d['id'],'reason':'검토용 초안','evidence_ids':[e['id']],'missing_information':[]}]}
    monkeypatch.setattr(review,'provider',fake);x=post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'huggingface'},201);assert x['status']=='valid';assert [v['id'] for v in captured[0]['selected_documents']]==[d['id']] and captured[0]['change']['market']=='EU'
    assert d['content']==captured[0]['selected_documents'][0]['content'] and 'tools' not in captured[0]

def test_partial_response_transport_error_and_non_json_leave_server_candidates(client,monkeypatch):
    c,_=client;p,d,e,plan,a,ch,r=setup(c)
    def partial(payload):return {'items':[{'document_revision_id':d['id'],'reason':'검토 사유 초안','evidence_ids':[e['id']],'missing_information':[]},{'document_revision_id':'OUTSIDE','reason':'잘못된 항목','evidence_ids':['MISSING'],'missing_information':[]}]}
    monkeypatch.setattr(review,'provider',partial);x=post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'huggingface'},201);assert x['status']=='partial' and len(x['items'])==1
    def transport(payload):raise TimeoutError('가짜 공급자 시간 초과')
    monkeypatch.setattr(review,'provider',transport);assert post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'huggingface'},201)['status']=='failed'
    def invalid_json(payload):raise json.JSONDecodeError('가짜 형식 오류','oops',0)
    monkeypatch.setattr(review,'provider',invalid_json);assert post(c,'/impact-reviews/'+r['id']+'/drafts',{'provider':'huggingface'},201)['errors'][0]['code']=='response_json_invalid'
    fresh=c.get('/ivd/impact-reviews/'+r['id']).json();assert fresh['snapshot']['candidates']==r['snapshot']['candidates'] and len(fresh['drafts'])==3
def test_evidence_revision_conflict_idempotent_confirmation_and_past_preservation(client):
    c,sessions=client;p,d,e,plan,a,ch,r=setup(c);decide(c,r);f=confirm(c,r);assert confirm(c,r)['id']==f['id'];raw=c.get(f['json_url']).content
    assert c.post('/ivd/impact-reviews/'+r['id']+'/confirm',json={'reviewer':'QA','expected_token':r['token'],'reason':'같은 키의 다른 확정 사유'},headers={'Idempotency-Key':'confirm'}).status_code==409
    post(c,'/products/'+p['product']['id']+'/evidence',{'key':e['key'],'title':'가상 개정 증빙','summary':'새 근거 메타데이터','citation':'가상://r2','previous_id':e['id']},201)
    assert c.get('/ivd/impact-reviews/'+r['id']).json()['needs_review'];assert c.get(f['json_url']).content==raw and confirm(c,r)['id']==f['id']
    r2=post(c,'/changes/'+ch['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['id']]},201);decide(c,r2)
    post(c,'/products/'+p['product']['id']+'/documents',{'section':'labeling','content':'가상 r3','citation':'가상://r3'},201);confirm(c,r2,'stale',409)
    r3=post(c,'/changes/'+ch['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['id']]},201);decide(c,r3)
    from backend.ivd_models import Product,ProductRevision
    with sessions() as s:
        product=s.get(Product,p['product']['id']);base=s.get(ProductRevision,p['product_revision_id']);product.current_revision+=1;s.add(ProductRevision(id=uuid4().hex,product_id=product.id,revision=product.current_revision,data=base.data,created_at=review.ivd.now()));s.commit()
    confirm(c,r3,'product-stale',409)
    assert c.get(f['json_url']).content==raw
def test_baseline_evaluation_separates_schema_coverage_and_reference_validity(client):
    import sys
    sys.path.insert(0,str(Path('scripts').resolve()));from evaluate_impact_drafts import evaluate
    c,_=client;p,d,e,plan,a,ch,r=setup(c);v=evaluate(r['snapshot'],{'DOC_AFFECTED':d['id'],'DOC_UNRELATED':'OTHER','DOC_FOREIGN_PRODUCT':'FOREIGN','EVIDENCE_FOREIGN_PRODUCT':'FE','EVIDENCE_FOREIGN_MARKET':'ME'})
    assert v['metrics']=={'schema_pass_rate':7/9,'schema_pass_cases':7,'case_count':9,'missing_document_count':2,'extra_document_count':2,'invalid_evidence_count':3,'context_requires_review_count':1}
    assert all(x['content_accuracy']=='not_measured' for x in v['cases'])

def test_market_isolation_and_manual_missing_rule(client):
    c,_=client;p,d,e,plan,a,ch,r=setup(c);kp=baseline(c,market='KR');kd=next(m['document'] for m in kp['mappings'] if m['section']=='labeling');new=post(c,'/products/'+p['product']['id']+'/documents',{'section':'labeling','content':'가상 양시장 제안 개정본','citation':'가상://new'},201)
    post(c,'/change-rules',{'field':'ifu_document','market':'KR','section':'labeling','version':1,'reason':'가상 국내 연결 규칙'},201)
    dual=post(c,'/changes',{'product_id':p['product']['id'],'base_revision_id':p['product_revision_id'],'baseline_packages':{'EU':p['id'],'KR':kp['id']},'document_replacements':{'EU':{d['id']:new['id']},'KR':{kd['id']:new['id']}},'reason':'양시장 독립 검토','requester':'QA'},201)
    er=post(c,'/changes/'+dual['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['id']]},201);kr=post(c,'/changes/'+dual['id']+'/impact-reviews',{'market':'KR','selected_document_ids':[kd['id']]},201);decide(c,er)
    assert c.get('/ivd/impact-reviews/'+kr['id']).json()['decisions']=={}
    raw={'items':[{'document_revision_id':kd['id'],'reason':'다른 시장 문서 인용 시도','evidence_ids':[d['id']],'missing_information':[]}]};assert review.validate_draft(kr['snapshot'],raw)['invalid_evidence_count']==1
    unknown=post(c,'/changes',{'product_id':p['product']['id'],'base_revision_id':p['product_revision_id'],'baseline_packages':{'EU':p['id']},'changes':[{'field':'unmapped_field','before':None,'after':'합성값'}],'reason':'연결 규칙 부재','requester':'QA'},201);mr=post(c,'/changes/'+unknown['id']+'/impact-reviews',{'market':'EU','selected_document_ids':[d['id']]},201)
    assert not mr['snapshot']['candidates'] and mr['snapshot']['manual_candidates'][0]['manual_check']
    post(c,'/impact-reviews/'+mr['id']+'/decisions',{'expected_token':mr['token'],'candidate_id':mr['snapshot']['manual_candidates'][0]['candidate_id'],'choice':'additional_check','reason':'수동 확인 필요, 연결 규칙 보완 의뢰','evidence_ids':[]});confirm(c,mr,'manual')

@pytest.mark.parametrize('mode',['duplicate_confirm','evidence_revision'])
def test_real_concurrent_confirmation_and_revision(monkeypatch,mode):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    from sqlalchemy import create_engine,select,func
    from fastapi.testclient import TestClient
    from backend import db,main,ivd,ivd_changes,ivd_pms,ivd_distribution,ivd_impact_reviews
    from backend.ivd_impact_review_models import ImpactReviewFinal
    root=Path('reports')/('test-impact-review-'+uuid4().hex);root.mkdir(parents=True);engine=create_engine('sqlite:///'+str(root/'race.db'),connect_args={'check_same_thread':False,'timeout':15});db.Base.metadata.create_all(engine);sessions=db.sessionmaker(engine,expire_on_commit=False)
    for module in [ivd,ivd_changes,ivd_pms,ivd_distribution,ivd_impact_reviews]:monkeypatch.setattr(module,'Session',sessions)
    with TestClient(main.app) as c:
        p,d,e,plan,a,ch,r=setup(c);decide(c,r);gate=Barrier(2)
        def finish():
            gate.wait(timeout=5);return c.post('/ivd/impact-reviews/'+r['id']+'/confirm',json={'reviewer':'QA','expected_token':r['token'],'reason':'동시 확정'},headers={'Idempotency-Key':'same-final'})
        def revise():
            gate.wait(timeout=5);return c.post('/ivd/products/'+p['product']['id']+'/evidence',json={'key':e['key'],'title':'새 근거','summary':'동시 개정','citation':'가상://race','previous_id':e['id']})
        with ThreadPoolExecutor(max_workers=2) as pool:
            af=pool.submit(finish);bf=pool.submit(finish if mode=='duplicate_confirm' else revise);aa,bb=af.result(timeout=20),bf.result(timeout=20)
        if mode=='duplicate_confirm':assert aa.status_code==bb.status_code==201 and aa.json()['id']==bb.json()['id']
        else:
            assert bb.status_code==201 and aa.status_code in [201,409]
            assert c.get('/ivd/impact-reviews/'+r['id']).json()['needs_review']
            if aa.status_code==201:assert aa.json()['snapshot']['allowed_evidence'][e['id']]['revision']==1
        with sessions() as s:assert s.scalar(select(func.count()).select_from(ImpactReviewFinal))==(1 if aa.status_code==201 else 0)
    engine.dispose()
