"""Offline verification of scoped evidence, frozen decisions and synthetic baseline metrics."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.impact_validation import evaluate
def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else 'reports/impact-reviews');read=lambda n:json.loads((root/n).read_text(encoding='utf-8'));d=read('demo.json');eu=read('eu.json');kr=read('kr.json');snap=read('review-snapshot.json');metrics=json.loads(json.dumps(evaluate(snap,read('id-map.json')),ensure_ascii=False))
    assert eu['change_id']==kr['change_id']==d['change_id'] and eu['market']=='EU' and kr['market']=='KR'
    assert eu['review_id']==d['review_ids']['EU'] and kr['review_id']==d['review_ids']['KR']
    candidate=next(v for v in eu['candidates'] if v['document_revision_id']==d['document_revision_id']);assert candidate['revision']==d['document_revision'] and candidate['rule_ids']==d['rule_ids']
    assert {d['own_plan_id'],d['own_lot_application_id']}<=set(v['id'] for v in candidate['linked_records'])
    assert eu['decisions'][candidate['candidate_id']]['choice']=='revise' and kr['decisions']
    assert metrics==read('evaluation.json') and metrics['metrics']['schema_pass_rate']==7/9
    assert d['current_eu_needs_review'] and d['past_exports_preserved'] and d['duplicate_confirmation_reused'] and d['kr_independent']
    assert all(x['method'] in ['manual','mock'] for x in [a['snapshot'] for a in eu['drafts']])
    result={'watermark':d['watermark'],'scope_and_link_ids_match':True,'frozen_decisions_match':True,'baseline_reproducible':True,'actual_external_ai_calls':0,'metrics':metrics['metrics'],'content_accuracy':'not_measured','passed':True};(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
