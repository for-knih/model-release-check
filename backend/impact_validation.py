"""Synthetic structured-draft baseline; never measures reason entailment."""
import json
from pathlib import Path
from .ivd_impact_reviews import validate_draft,PROMPT_VERSION
def evaluate(snapshot,id_map):
    root=Path(__file__).resolve().parents[1];dataset=json.loads((root/'data/impact_review_validation.json').read_text(encoding='utf-8'))
    def resolve(v):
        if isinstance(v,str):return id_map.get(v,v)
        if isinstance(v,list):return [resolve(x) for x in v]
        if isinstance(v,dict):return {k:resolve(x) for k,x in v.items()}
        return v
    rows=[]
    for case in dataset['cases']:
        raw=resolve(case['response']);r=validate_draft(snapshot,raw);expected=set(resolve(case['expected_documents']));predicted=set(r['predicted_document_ids'])
        rows.append({'case_id':case['id'],'expected_document_ids':sorted(expected),'expected_evidence_ids':resolve(case['expected_evidence_ids']),'raw':raw,'schema_pass':r['schema_pass'],'missing_documents':sorted(expected-predicted),'extra_documents':sorted(predicted-expected),'invalid_evidence_count':r['invalid_evidence_count'],'context_requires_review':case.get('context_requires_review',False),'validation_status':r['status'],'errors':r['errors'],'content_accuracy':'not_measured'})
    return {'watermark':dataset['watermark'],'dataset_version':dataset['version'],'method':dataset['method'],'prompt_version':PROMPT_VERSION,'baseline':True,'actual_external_model_calls':0,'cases':rows,'metrics':{'schema_pass_rate':sum(x['schema_pass'] for x in rows)/len(rows),'schema_pass_cases':sum(x['schema_pass'] for x in rows),'case_count':len(rows),'missing_document_count':sum(len(x['missing_documents']) for x in rows),'extra_document_count':sum(len(x['extra_documents']) for x in rows),'invalid_evidence_count':sum(x['invalid_evidence_count'] for x in rows),'context_requires_review_count':sum(x['context_requires_review'] for x in rows)},'note':'형식 통과율·문서 집합·ID 유효성만 측정. 사유 문장의 내용 정확도는 측정하지 않음. 근거 개정 사례의 실제 충돌·과거 보존은 API 데모/테스트에서 별도 확인.'}
