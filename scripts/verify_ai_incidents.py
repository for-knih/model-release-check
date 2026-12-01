"""Independent checks of persisted synthetic incident artifacts, without rerunning demo."""
import json,sqlite3,hashlib,sys
from pathlib import Path
root=Path(sys.argv[1]);summary=json.loads((root/'summary.json').read_text(encoding='utf-8'));report=json.loads((root/'incident-report.json').read_text(encoding='utf-8'));c=sqlite3.connect(root/'demo.db');c.row_factory=sqlite3.Row
checks={}
checks['head_0023']=c.execute('select version_num from alembic_version').fetchone()[0]=='0023'
checks['distinct_targets']=summary['impact_count']==c.execute('select count(distinct draft_id) from ivd_ai_incident_targets where incident_id=?',(summary['incident_id'],)).fetchone()[0]==2
f=c.execute('select * from ivd_impact_review_finals where id=?',(summary['original_final_id'],)).fetchone();export=c.execute('select snapshot from ivd_change_exports where id=?',(f['export_id'],)).fetchone();original=json.loads((root/'original-export.json').read_text(encoding='utf-8'))
checks['original_export_snapshot_preserved']=json.loads(export[0])==original
checks['original_sha256']=hashlib.sha256((root/'original-export.json').read_bytes()).hexdigest()==summary['original_export_sha256']
checks['corrected_final_is_new_revision']=all(c.execute('select r.version from ivd_impact_review_finals f join ivd_impact_reviews r on r.id=f.review_id where f.id=?',(id,)).fetchone()[0]>json.loads(f['snapshot'])['version'] for id in summary['corrected_final_ids'])
ev=c.execute('select snapshot from ivd_ai_version_evaluations where id=?',(summary['fixed_evaluation_id'],)).fetchone();data=json.loads(ev[0]);checks['fixed_pass_4_of_4']=data['run_snapshot']['candidate']['metrics']['structural_pass_cases']==data['run_snapshot']['candidate']['metrics']['case_count']==4
checks['incident_case_mandatory']=summary['regression_case_id'] in data['policy']['mandatory_case_ids']
checks['all_targets_completed']=all(t['state']=='completed' for t in report['targets'])
checks['new_assignments_baseline']=summary['after_stop_version_id']==summary['baseline_version_id']
checks['old_drafts_retained']=c.execute('select count(*) from ivd_impact_drafts where id in (select draft_id from ivd_ai_incident_targets where incident_id=?)',(summary['incident_id'],)).fetchone()[0]==2
checks['incident_closed']=c.execute('select status from ivd_ai_incidents where id=?',(summary['incident_id'],)).fetchone()[0]=='closed'
result={'checks':checks,'passed':sum(checks.values()),'total':len(checks),'watermark':'합성 데이터 · 모의 평가'};(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False));assert all(checks.values())
