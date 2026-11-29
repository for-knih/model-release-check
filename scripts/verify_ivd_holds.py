"""Verify local hold demo artifacts and trusted ZIP manifests, without API/AI."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.audit_zip import verify

def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else 'reports/ivd-holds');d=json.loads((root/'demo.json').read_text(encoding='utf-8'))
    h=d['hiv'];c=d['covid'];assert h['receipt']==h['shipped_total']+h['book_quantity']==100
    assert h['book_quantity']==h['quarantine_quantity']==25 and h['recall_target']==75
    assert sorted(x['quantity'] for x in h['shipped_by_customer'])==[35,40] and h['blocked_hold_ids']==[h['hold_id']]
    assert c['shared_quarantine_quantity']==20 and len(c['remaining_hold_blocked'])==1
    assert c['kr_final_inventory']['market']=='KR' and c['eu_final_inventory']['market']=='EU'
    for inv in [c['kr_final_inventory'],c['eu_final_inventory']]:assert inv['book_total']==15 and not inv['active_hold_ids']
    assert c['kr_final_inventory']['quarantine_total']==0 and c['post_release_document_reverification']
    assert h['previous_zip_preserved'] and c['old_zip_preserved']
    checks=[]
    for name in ['hiv-isolated25-shipped75','covid-one-hold-remains','covid-released-reapproved']:
        manifest=json.loads((root/(name+'-manifest.json')).read_text(encoding='utf-8'));v=verify((root/(name+'.zip')).read_bytes(),manifest);assert v['matches'],v
        trace=(root/(name+'.json')).read_text(encoding='utf-8');assert 'quality_hold' in trace and 'stock_position' in trace
        checks.append({'zip':name+'.zip','matches':True})
    result={'watermark':d['watermark'],'hiv_shipped':75,'hiv_quarantine':25,'covid_shared_quarantine':20,'kr_stock':15,'eu_stock':15,'zip_checks':checks,'passed':True}
    (root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
