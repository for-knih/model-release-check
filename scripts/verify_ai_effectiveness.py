"""Independently validate the saved demo's QA units and frozen CAPA decisions."""
import json,sqlite3,sys
from pathlib import Path
from datetime import datetime
root=Path(sys.argv[1]);summary=json.loads((root/'summary.json').read_text(encoding='utf-8'));c=sqlite3.connect(root/'demo.db');c.row_factory=sqlite3.Row;checks={}
checks['migration_head_0024']=c.execute('select version_num from alembic_version').fetchone()[0]=='0024'
for name,numerator,denominator,status in [('pending',0,3,'pending'),('failed',1,5,'failed'),('passed',0,5,'passed')]:
 saved=json.loads((root/(name+'.json')).read_text(encoding='utf-8'));row=c.execute('select snapshot,status from ivd_ai_effectiveness_results where id=?',(saved['id'],)).fetchone();snap=json.loads(row['snapshot']);m=snap['metrics'];checks[name+'_persisted']=snap==saved['snapshot'];checks[name+'_counts']=m['recurrence_count']==numerator and m['recurrence_denominator']==denominator and row['status']==status
 checks[name+'_unique_units']=len({u['unit_id'] for u in m['units']})==m['target_request_count']
 for u in m['units']:
  q=u['representative_qa']
  if q:
   actual=c.execute('select version,assignment_id from ivd_rollout_reviews where id=?',(q['id'],)).fetchone();assert actual['version']==q['revision'] and actual['assignment_id']==q['assignment_id']
zero=json.loads((root/'zero.json').read_text(encoding='utf-8'))['snapshot']['metrics'];checks['zero_denominator_not_zero_percent']=zero['recurrence_denominator']==0 and zero['recurrence_rate'] is None and zero['rate_label']=='산출 불가'
checks['one_recurrence_review']=c.execute('select count(*) from ivd_ai_effectiveness_recurrences').fetchone()[0]==1
checks['one_closure_after_retry']=c.execute('select count(*) from ivd_ai_effectiveness_closures where capa_id=?',(summary['capa_id'],)).fetchone()[0]==1
close=c.execute('select result_id,snapshot from ivd_ai_effectiveness_closures where id=?',(summary['closure_id'],)).fetchone();checks['closure_uses_current_pass']=close['result_id']==summary['closure_result_id'];checks['capa_closed']=c.execute('select status from ivd_capas where id=?',(summary['capa_id'],)).fetchone()[0]=='closed'
plans=list(c.execute('select id,definition,confirmation,parent_id from ivd_ai_effectiveness_plans order by revision'));checks['new_plan_links_previous']=plans[1]['parent_id']==plans[0]['id'];checks['confirmed_before_start']=all(datetime.fromisoformat(json.loads(p['confirmation'])['decided_at'])<datetime.fromisoformat(json.loads(p['definition'])['observation_start']) for p in plans)
checks['execution_evidence_separate']=all(json.loads(a[0])['evidence_ids'] for a in c.execute('select execution from ivd_capa_actions where capa_id=?',(summary['capa_id'],)))
failed=json.loads((root/'failed.json').read_text(encoding='utf-8'))['snapshot']['metrics'];checks['retry_not_extra_request']=sum(len(u['assignment_ids']) for u in failed['units'])==6 and failed['target_request_count']==5
corrected=json.loads((root/'corrected.json').read_text(encoding='utf-8'))['snapshot']['metrics'];checks['qa_correction_new_result']=corrected['recurrence_count']==0 and failed['recurrence_count']==1 and [u['representative_qa']['id'] for u in failed['units']]!=[u['representative_qa']['id'] for u in corrected['units']]
result={'checks':checks,'passed':sum(bool(v) for v in checks.values()),'total':len(checks),'watermark':'합성 데이터 · 내부 검토 기준 예시'};(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False));assert all(checks.values())
