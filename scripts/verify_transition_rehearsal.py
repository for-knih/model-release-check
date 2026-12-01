"""Independent SQLite/file verification of the actual CLI rehearsal artifacts."""
import json,sqlite3,sys,hashlib
from pathlib import Path
root=Path(sys.argv[1]);summary=json.loads((root/'summary.json').read_text(encoding='utf-8'));checks={}
def load(name):return json.loads((root/name/'rehearsal.json').read_text(encoding='utf-8'))
def step(a,n):return next(s for s in a['steps'] if s['name']==n)
def folder(a):return Path('reports/migration-sandboxes')/a['rehearsal']['sandbox_id']/'rehearsals'/a['rehearsal_id']/a['id']
def schema(p):
 with sqlite3.connect(p) as c:return c.execute('select version_num from alembic_version').fetchone()[0]
def preserved(left,right):
 with sqlite3.connect(left) as c:
  c.execute('ATTACH DATABASE ? AS original',(str(right.resolve()),));result={}
  for table in ('ivd_reporting_cases','ivd_reporting_deadlines','ivd_reporting_decisions','ivd_evidence'):
   cols=[r[1] for r in c.execute('PRAGMA main.table_info('+table+')')];cond=' OR '.join('a."'+col+'" IS NOT b."'+col+'"' for col in cols)
   result[table]=c.execute('SELECT count(*) FROM original.'+table+' b LEFT JOIN main.'+table+' a ON a.id=b.id WHERE a.id IS NULL OR '+cond).fetchone()[0]
  return result
failed=load('failed-v1');retry=load('retry-v1');fixed=load('fixed-v2');outage=load('recovery-api-outage');replay=load('failed-replay')
checks['replay_same_attempt']=failed['id']==replay['id']
checks['retry_preserves_parent']=retry['parent_id']==failed['id'] and retry['version']==2
checks['new_candidate_links_failed_run']=fixed['rehearsal']['parent_id']==failed['rehearsal_id']
checks['failed_transition_not_approved']=failed['transition_status']=='failed' and failed['recovery_status']=='complete' and failed['qa_review']['snapshot']['choice']=='hold'
checks['normal_candidate_approved']=fixed['transition_status']=='passed' and fixed['state']=='approved' and fixed['qa_review']['snapshot']['choice']=='approve'
checks['failed_successors_blocked']=all(step(failed,n)['status']=='blocked' for n in ('candidate_api','qa_review'))
checks['all_started_steps_have_end']=all(s['ended_at'] and s['status'] in ('passed','failed','blocked') for a in (failed,retry,fixed,outage) for s in a['steps'])
f=folder(failed);checks['three_separate_db_files']=all((f/n).exists() for n in ('pre-transition-backup.db','failed-or-candidate.db','restored-baseline.db'))
checks['schema_compatible_restore']=schema(f/'pre-transition-backup.db')=='0025' and schema(f/'failed-or-candidate.db')=='0026' and schema(f/'restored-baseline.db')=='0025'
restore_comparison=preserved(f/'restored-baseline.db',f/'pre-transition-backup.db');checks['restored_original_records_preserved']=all(v==0 for v in restore_comparison.values())
negative=preserved(f/'failed-or-candidate.db',f/'pre-transition-backup.db');checks['failed_candidate_retained']=negative['ivd_reporting_cases']==1 and negative['ivd_reporting_deadlines']==0
sql=step(failed,'sql_reconciliation')['snapshot']['comparison'];checks['sql_detected_evidence_loss']=bool(sql['mismatches'])
checks['recovery_actual_api_all_pass']=step(failed,'baseline_business_api')['snapshot']['business_api']['passed']
checks['recovery_local_elapsed_recorded']=failed['snapshot']['local_recovery_elapsed_seconds']>0
with sqlite3.connect(f/'pre-transition-backup.db') as before,sqlite3.connect(f/'restored-baseline.db') as after:
 checks['recovered_new_case_registered']=after.execute('select count(*) from ivd_reporting_cases').fetchone()[0]==before.execute('select count(*) from ivd_reporting_cases').fetchone()[0]+1
checks['restoration_alone_not_business_recovery']=step(outage,'restore_database')['status']=='passed' and step(outage,'restore_sql')['status']=='passed' and step(outage,'baseline_business_api')['status']=='failed' and outage['recovery_status']=='failed' and outage['snapshot'].get('local_recovery_elapsed_seconds') is None
checks['normal_four_rows_no_mismatches']=len(step(fixed,'sql_reconciliation')['snapshot']['before']['rows'])==4 and not step(fixed,'sql_reconciliation')['snapshot']['comparison']['mismatches']
checks['normal_actual_candidate_api_pass']=step(fixed,'candidate_api')['snapshot']['business_api']['passed']
with sqlite3.connect(summary['control_database']) as c:
 counts={t:c.execute('select count(*) from '+t).fetchone()[0] for t in ('ivd_rehearsals','ivd_rehearsal_attempts','ivd_rehearsal_steps','ivd_rehearsal_reviews')}
 checks['idempotent_row_counts']=list(counts.values())==[3,4,33,4]
 stored=json.loads(c.execute('select snapshot from ivd_rehearsal_reviews where attempt_id=?',(fixed['id'],)).fetchone()[0]);checks['qa_snapshot_matches_export']=stored==fixed['qa_review']['snapshot']
checks['actual_cli_http_transport']='localhost Uvicorn HTTP' in summary['transport']
result={'watermark':'합성 데이터 · 로컬 전환 리허설 측정값','checks':checks,'passed':sum(checks.values()),'total':len(checks),'row_counts':counts,'restored_original_sql':restore_comparison,'failed_candidate_sql':negative,'recovery_elapsed_seconds':failed['snapshot']['local_recovery_elapsed_seconds']};(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False));assert all(checks.values())
