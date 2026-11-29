import copy,json
import pytest
from sqlalchemy import select,func
from test_platform import client
from test_ivd_impact_reviews import setup
from test_security import account,grants,enable
from backend import qa_feedback as qa,security

def seed(c,S,monkeypatch):
    p,d,e,plan,a,ch,r=setup(c)
    # Existing metadata and recorded plan/lot are real DB fixtures; mock AI omits the lot reason.
    draft=c.post('/ivd/impact-reviews/'+r['id']+'/drafts',json={'provider':'mock','mock_omit_lot_reason':True,'reviewer':'fixture'}).json()
    with S() as s:
        author=account(s,'feedback-author',['author'],grants());reviewer=account(s,'feedback-qa',['qa'],grants());other=account(s,'feedback-kr',['qa'],grants(market='KR'))
    enable(monkeypatch)
    return p,d,e,plan,a,ch,r,draft,author,reviewer,other

def post(c,url,body,h,code=201):
    x=c.post('/ivd'+url,json=body,headers=h);assert x.status_code==code,x.text;return x.json()
def feedback(c,draft,d,h,**extra):
    body={'item_index':0,'action':'modify','corrected_text':'배포 계획과 로트 적용 기록의 설명서 개정본을 함께 재검토합니다.','reason':'로트 적용 재검토 이유가 빠져 있어 원문과 적용 기록을 대조함','evidence_ids':[d['id']],'error_types':['missing_impact','explanation_mismatch'],'human_judgement':'does_not_support','reviewer':'spoof',**extra}
    return post(c,'/impact-drafts/'+draft['id']+'/feedback',body,h)
def dataset(c,p,h):return post(c,'/qa-regression-datasets',{'product_id':p['product']['id'],'market':'EU','name':'가상 QA 회귀 세트','reviewer':'spoof'},h)
def case_body(r,d,dataset,plan,a):return {'dataset_id':dataset['id'],'impact_item_ids':sorted([d['id'],plan['id'],a['id']]),'evidence_ids':[d['id']],'reason':'설명서·배포 계획·로트 적용 모두 재검토 대상','reviewer':'spoof'}

def test_feedback_duplicate_scope_and_sql_no_double_count(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch)
    f=feedback(c,draft,d,h);again=feedback(c,draft,d,h);assert f['id']==again['id'] and again['reused']
    assert f['reviewer']=='feedback-qa' and f['snapshot']['original_draft']['reason']=='배포 계획의 문서 버전을 재검토합니다.'
    assert c.get('/ivd/review-feedback/'+f['id'],headers=other).status_code==404
    assert c.get('/ivd/review-feedback/'+f['id']+'/export',headers=other).status_code==404
    assert c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=author,json={'item_index':0}).status_code in (403,422)
    summary=c.get('/ivd/qa-feedback-summary',headers=h).json();assert summary['overall']['reviewed_item_count']==1 and summary['overall']['modified_item_count']==1 and summary['overall']['modification_rate']==1
    assert sum(x['reviewed_item_count'] for x in summary['by_error_type'])==2
    assert 'corrected_text' not in json.dumps(summary) and f['corrected_text'] not in json.dumps(summary,ensure_ascii=False)
    assert c.get('/ivd/qa-feedback-summary',headers=other).json()['overall']['reviewed_item_count']==0
    with S() as s:assert s.scalar(select(func.count()).select_from(qa.Feedback))==1

def test_adopt_freeze_compare_and_preserve_dataset(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch);f=feedback(c,draft,d,h);ds=dataset(c,p,author)
    post(c,'/review-feedback/'+f['id']+'/adopt',{'reviewer':'spoof','reason':'회귀에 채택'},h,200)
    body=case_body(r,d,ds,plan,a);case=post(c,'/review-feedback/'+f['id']+'/regression-case',body,h);again=post(c,'/review-feedback/'+f['id']+'/regression-case',body,h);assert again['case_id']==case['case_id'] and len(again['dataset']['cases'])==1
    frozen=post(c,'/qa-regression-datasets/'+ds['id']+'/freeze',{'reviewer':'spoof','reason':'사례·개정본 확정'},h,200)
    run=post(c,'/qa-regression-datasets/'+ds['id']+'/runs',{'reviewer':'spoof'},h);result=run['snapshot']
    assert result['server_rules']['missing_impact_item_count']==0
    assert result['baseline']['metrics']['structural_pass_cases']==1 and result['candidate']['metrics']['missing_impact_item_count']==1
    assert result['regressed_case_ids']==[case['case_id']]
    assert post(c,'/qa-regression-datasets/'+ds['id']+'/runs',{'reviewer':'spoof'},h)['id']==run['id']
    # Expectation edits create a draft v2 while v1 remains byte-for-byte identical.
    override={case['case_id']:{'impact_item_ids':[d['id']],'evidence_ids':[d['id']],'reason':'새 버전의 기대 범위 변경'}}
    new=post(c,'/qa-regression-datasets/'+ds['id']+'/versions',{'reviewer':'spoof','overrides':override},h);assert new['version']==2 and new['cases'][0]['expected']['impact_item_ids']==[d['id']]
    assert c.get('/ivd/qa-regression-datasets/'+ds['id'],headers=h).json()==frozen
    assert c.get('/ivd/qa-regression-runs/'+run['id'],headers=other).status_code==404

def test_invalid_reference_schema_empty_summary_and_mock_errors(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch)
    x=c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=h,json={'item_index':0,'action':'modify','reason':'missing correction','evidence_ids':[d['id']],'reviewer':'spoof'});assert x.status_code==422
    x=c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=h,json={'item_index':0,'action':'adopt','reason':'unknown evidence','evidence_ids':['NOT-IN-SCOPE'],'reviewer':'spoof'});assert x.status_code==422
    empty=c.get('/ivd/qa-feedback-summary?start=2000-01-01&end=2000-01-02',headers=h).json()['overall'];assert empty['modification_rate'] is None and empty['status']=='집계 데이터 없음'
    f=feedback(c,draft,d,h);ds=dataset(c,p,author);post(c,'/review-feedback/'+f['id']+'/adopt',{'reviewer':'spoof','reason':'채택'},h,200);post(c,'/review-feedback/'+f['id']+'/regression-case',case_body(r,d,ds,plan,a),h);post(c,'/qa-regression-datasets/'+ds['id']+'/freeze',{'reviewer':'spoof','reason':'확정'},h,200)
    for variant,metric in [('extra','extra_impact_item_count'),('invalid_evidence','outside_evidence_count'),('malformed','schema_pass_cases')]:
        run=post(c,'/qa-regression-datasets/'+ds['id']+'/runs',{'reviewer':'spoof','candidate':{'variant':variant}},h);m=run['snapshot']['candidate']['metrics'];assert m[metric]==(0 if variant=='malformed' else 1)
    bad=c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=h,json={'item_index':0,'action':'adopt','reason':'different request same item','evidence_ids':[d['id']],'reviewer':'spoof'});assert bad.status_code==409

def test_real_foreign_evidence_and_revoked_grants_are_not_counted(client,monkeypatch):
    from backend.ivd_models import Evidence
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch)
    with S() as s:foreign=s.scalar(select(Evidence.id).where(Evidence.product_id=='IVD-COVID-DEMO'))
    body={'item_index':0,'action':'adopt','reason':'wrong product reference','evidence_ids':[foreign],'reviewer':'spoof'}
    assert c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=h,json=body).status_code==422
    f=feedback(c,draft,d,h)
    with S() as s:acct=s.get(security.Account,'feedback-qa');acct.grants=[];s.commit()
    x=c.get('/ivd/qa-feedback-summary',headers=h);assert x.status_code==200,x.text
    assert x.json()['overall']['reviewed_item_count']==0 and not x.json()['by_error_type']
    assert c.get('/ivd/review-feedback/'+f['id'],headers=h).status_code==404

def test_insufficient_counts_and_qa_permission(client,monkeypatch):
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch)
    body={'item_index':0,'action':'insufficient','reason':'추가 자료가 필요함','evidence_ids':[d['id']],'error_types':['explanation_mismatch'],'human_judgement':'not_assessed','reviewer':'spoof'}
    assert c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=author,json=body).status_code==403
    f=post(c,'/impact-drafts/'+draft['id']+'/feedback',body,h)
    assert c.post('/ivd/review-feedback/'+f['id']+'/adopt',headers=h,json={'reviewer':'spoof','reason':'미보완'}).status_code==409
    summary=c.get('/ivd/qa-feedback-summary?error_type=explanation_mismatch',headers=h).json()['overall']
    assert summary['reviewed_item_count']==summary['insufficient_item_count']==1 and summary['modified_item_count']==0 and summary['modification_rate']==0
    exported=c.get('/ivd/qa-feedback-summary/export?format=markdown',headers=h)
    assert exported.status_code==200 and body['reason'] not in exported.text and 'feedback-qa' not in exported.text

def test_qa_migration_preserves_prior_security_data_and_guards_downgrade():
    from alembic import command
    from alembic.config import Config
    from sqlalchemy import create_engine,text,inspect
    engine=create_engine('sqlite://')
    with engine.connect() as c:
        cfg=Config('alembic.ini');cfg.attributes['connection']=c;command.upgrade(cfg,'0018')
        c.execute(text("INSERT INTO security_events (id,actor,occurred_at,action,target,outcome,trace_id) VALUES ('old','synthetic','2026-11-27','read','doc:1','success','trace')"));c.commit()
        command.upgrade(cfg,'0019');assert c.execute(text('SELECT actor FROM security_events')).scalar()=='synthetic'
        assert 'ivd_qa_feedback' in inspect(c).get_table_names()
        command.downgrade(cfg,'0018');assert c.execute(text('SELECT count(*) FROM security_events')).scalar()==1
        command.upgrade(cfg,'0019')
        c.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('p','가상','{}',1,1)"))
        c.execute(text("INSERT INTO ivd_qa_regression_datasets (id,product_id,market,family_id,version,name,status,created_at) VALUES ('ds','p','EU','ds',1,'가상','draft','2026-11-27')"));c.commit()
        with pytest.raises(RuntimeError):command.downgrade(cfg,'0018')

def test_feedback_commit_rechecks_current_qa_role(client,monkeypatch):
    from sqlalchemy import update
    c,S=client;p,d,e,plan,a,ch,r,draft,author,h,other=seed(c,S,monkeypatch)
    original=qa.impact.guard
    def revoke_in_transaction(s):
        original(s)
        s.execute(update(security.Account).where(security.Account.id=='feedback-qa').values(roles=['author']))
    monkeypatch.setattr(qa.impact,'guard',revoke_in_transaction)
    x=c.post('/ivd/impact-drafts/'+draft['id']+'/feedback',headers=h,json={'item_index':0,'action':'adopt','reason':'QA role removed before write','evidence_ids':[d['id']],'reviewer':'spoof'})
    assert x.status_code==403,x.text
    with S() as s:assert s.scalar(select(func.count()).select_from(qa.Feedback))==0
