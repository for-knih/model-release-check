"""Offline quantity and trusted manifest verification for synthetic dispositions."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.audit_zip import verify
def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else 'reports/ivd-dispositions');d=json.loads((root/'demo.json').read_text(encoding='utf-8'));h=d['hiv'];c=d['covid']
    assert h['initial_quarantine']==25 and h['destroyed']==10 and h['final_quarantine']==15
    assert h['initial_quarantine']-h['destroyed']==h['final_quarantine'] and h['recall_target']==75
    assert h['release_pending_shipping_blocked']==[h['hold_id']] and h['old_zip_preserved']
    assert c['concurrent_status_codes']==[200,409] and c['reserved']==10 and c['available_before_cancel']==5 and c['available_after_cancel']==15
    results=[]
    for name in ['hiv-before25','hiv-destroy10-rework15','covid-concurrent-reservation-cancelled']:
        m=json.loads((root/(name+'-manifest.json')).read_text(encoding='utf-8'));r=verify((root/(name+'.zip')).read_bytes(),m);assert r['matches'],r
        results.append({'zip':name+'.zip','matches':True})
    trace=json.loads((root/'hiv-destroy10-rework15.json').read_text(encoding='utf-8'))
    nodes=trace['timeline'];dispositions=[n['record'] for n in nodes if n['kind']=='disposition'];assert len(dispositions)==2
    assert sum(x['executed_quantity'] for x in dispositions if x['kind']=='destroy')==10
    assert all(x['balance']['book_quantity']==15 for x in dispositions)
    assert any(x['kind']=='document_rework' and x['executions'][0]['snapshot']['document_rework']['application']['id']==h['application_id'] for x in dispositions)
    result={'watermark':d['watermark'],'hiv_initial':25,'destroyed':10,'remaining_quarantine':15,'recall_target_separate':75,'concurrent_approval_statuses':c['concurrent_status_codes'],'cancel_restored_available':15,'zip_checks':results,'passed':True}
    (root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
