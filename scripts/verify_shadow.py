"""Independent artifact/SQL checks; does not run a model or load token files."""
import argparse,json,hashlib,sqlite3
from pathlib import Path

def digest(value):return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--latest',default='reports/shadow/latest.json');a=p.parse_args();latest=json.loads(Path(a.latest).read_text(encoding='utf-8'));root=Path(latest['directory']);demo=latest['result'];report=json.loads((root/'shadow-report.json').read_text(encoding='utf-8'));snap=report['snapshot'];policy_id=report['policy_id']
    with sqlite3.connect(root/'demo.db') as c:
        saved=json.loads(c.execute('SELECT snapshot FROM ivd_shadow_reports WHERE id=?',(report['id'],)).fetchone()[0]);assert saved==snap
        registered,completed,failed,executed,missing=c.execute("""SELECT COUNT(DISTINCT r.id),COUNT(DISTINCT CASE WHEN p.state='succeeded' AND j.status='succeeded' THEN p.id END),COUNT(DISTINCT CASE WHEN p.state='failed' THEN p.id END),COUNT(DISTINCT CASE WHEN p.state IN ('succeeded','failed') THEN p.id END),SUM(CASE WHEN p.state='succeeded' AND j.status='succeeded' THEN p.missing_count ELSE 0 END) FROM ivd_shadow_requests r LEFT JOIN ivd_shadow_pairs p ON p.request_id=r.id JOIN security_ai_jobs j ON j.id=r.job_id WHERE r.policy_id=?""",(policy_id,)).fetchone()
        group=snap['summary']['groups'][0];assert (registered,completed,failed,executed,missing)==(group['registered_requests'],group['comparison_completed_count'],group['candidate_failed_count'],group['candidate_executed_denominator'],group['candidate_missing_item_count'])
        assert len({r['snapshot']['input']['change_id'] for r in snap['comparisons']})==2
        for comparison in snap['comparisons']:
            frozen=comparison['snapshot'];assert digest(frozen['input'])==frozen['input_digest']
            office=comparison['business_job']['result'];candidate=comparison['pair']['result'];assert office['input_snapshot_digest']==candidate['input_snapshot_digest']==frozen['input_digest']
            assert office['used_setting_version_id']==comparison['baseline_version_id'] and candidate['used_setting_version_id']==comparison['pair']['candidate_id']
            expected={d['document_revision_id'] for d in frozen['input']['candidates']}|{r['id'] for d in frozen['input']['candidates'] for r in d['linked_records']};assert sorted(expected-set(candidate['impact_item_ids']))==comparison['comparison']['candidate']['missing_impact_ids']
        assert snap['signals'][0]['snapshot']['action']['decision_id']==demo['hold_decision_id']
        decision=c.execute('SELECT decision,version_id FROM ivd_ai_release_decisions WHERE id=?',(demo['hold_decision_id'],)).fetchone();assert decision==('hold',demo['candidate_a_id'])
        transitions=c.execute('SELECT kind,to_version_id,epoch FROM ivd_ai_version_transitions ORDER BY epoch').fetchall();assert [x[0] for x in transitions]==['activate','activate','rollback'] and [x[1] for x in transitions]==[demo['baseline_id'],demo['candidate_b_id'],demo['baseline_id']]
        assert demo['work_version_ids']==[demo['baseline_id'],demo['candidate_b_id'],demo['baseline_id']]
        assert not c.execute('PRAGMA foreign_key_check').fetchall()
    result={'frozen_report_matches_db':True,'sql_numerators_and_denominators_match':True,'two_versions_used_same_frozen_input':True,'missing_item_sets_match':True,'hold_decision_link_matches':True,'version_transitions_and_work_pins_match':True,'foreign_key_errors':0,'external_model_calls':0,'watermark':'합성 데이터 · 모의 평가'}
    (root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
