"""Independent local artifact checks: frozen revision IDs, SQL counts and regression arithmetic."""
import argparse,json,hashlib,sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--latest',default='reports/qa-feedback/latest.json');a=p.parse_args();latest=json.loads(Path(a.latest).read_text(encoding='utf-8'));root=Path(latest['directory']);demo=latest['result'];run=json.loads((root/'regression.json').read_text(encoding='utf-8'));r=run['snapshot'];conditions=r['conditions']
    assert run['id']==demo['run_id'] and conditions['dataset_id']==demo['dataset_id'] and conditions['dataset_digest']==demo['dataset_digest']
    expected_hash=hashlib.sha256((ROOT/'backend/qa_feedback.py').read_bytes()+(ROOT/'backend/ivd_impact_reviews.py').read_bytes()).hexdigest();assert expected_hash==conditions['evaluation_code_sha256']
    assert r['baseline']['metrics']['missing_impact_item_count']==sum(len(x['missing_impact_item_ids']) for x in r['baseline']['cases'])
    assert r['candidate']['metrics']['missing_impact_item_count']==sum(len(x['missing_impact_item_ids']) for x in r['candidate']['cases'])
    baseline={x['case_id']:x for x in r['baseline']['cases']};assert r['regressed_case_ids']==[x['case_id'] for x in r['candidate']['cases'] if baseline[x['case_id']]['structural_pass'] and not x['structural_pass']]
    with sqlite3.connect(root/'demo.db') as c:
        dataset=json.loads(c.execute('SELECT snapshot FROM ivd_qa_regression_datasets WHERE id=?',(demo['dataset_id'],)).fetchone()[0]);assert dataset['digest']==conditions['dataset_digest']
        for refs in conditions['reference_revisions'].values():
            for ref in refs:
                table='ivd_documents' if ref['kind']=='document' else 'ivd_evidence'
                assert c.execute('SELECT revision FROM '+table+' WHERE id=?',(ref['id'],)).fetchone()[0]==ref['revision']
        reviewed,modified=c.execute("SELECT COUNT(DISTINCT id), COUNT(DISTINCT CASE WHEN action='modify' THEN id END) FROM ivd_qa_feedback").fetchone()
        grouped=c.execute('SELECT error_type, COUNT(DISTINCT feedback_id) FROM ivd_qa_feedback_errors GROUP BY error_type').fetchall()
        assert reviewed==demo['summary']['overall']['reviewed_item_count'] and modified==demo['summary']['overall']['modified_item_count']
        assert sum(n for _,n in grouped)==2 and reviewed==1
    summary=(root/'summary.json').read_text(encoding='utf-8');assert 'corrected_text' not in summary and 'original_draft' not in summary and 'synthetic-qa' not in summary
    (root/'frozen-dataset.json').write_text(json.dumps(dataset,ensure_ascii=False,indent=2),encoding='utf-8')
    result={'execution_id_and_dataset_match':True,'current_evaluator_hash_matches':True,'reference_revisions_match_saved_rows':True,'regression_case_arithmetic_matches':True,'sql_distinct_counts_match':True,'summary_contains_no_raw_draft_or_reviewer':True,'human_review_status':'리뷰 미실시','external_model_calls':0}
    (root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
