"""Offline check of synthetic partial release quantities and trusted ZIP manifests."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from backend.audit_zip import verify
def main():
    root=Path(sys.argv[1] if len(sys.argv)>1 else 'reports/ivd-partial-releases');d=json.loads((root/'demo.json').read_text(encoding='utf-8'));h=d['hiv'];c=d['covid']
    assert h['initial_after_destroy']==h['approved_release']+h['quarantined']==15
    assert h['approved_release']==h['shipped']+h['available']==12 and h['book']==h['available']+h['quarantined']==7
    assert h['destroyed_history']==10 and h['old_shipped_history']==h['recall_target']==75 and h['old_slip_basis_preserved'] and h['old_zip_preserved']
    assert c['kr_state']=='needs_review' and c['kr_available']==0 and c['kr_requarantined_release']==12 and c['eu_available']==4 and c['eu_basis_preserved'] and c['old_zip_preserved']
    checks=[]
    for name in ['hiv-before-release','hiv-released12-shipped8','covid-before-boundary','covid-kr-review-eu-preserved']:
        m=json.loads((root/(name+'-manifest.json')).read_text(encoding='utf-8'));v=verify((root/(name+'.zip')).read_bytes(),m);assert v['matches'],v;checks.append({'zip':name+'.zip','matches':True})
    trace=json.loads((root/'hiv-released12-shipped8.json').read_text(encoding='utf-8'));r=next(n['record'] for n in trace['timeline'] if n['kind']=='partial_release' and n['id']==h['release_id']);assert r['quantity']==12 and r['effective_shipped_quantity']==8 and r['available_quantity']==4
    assert r['shipments'][0]['id']==h['shipment_id'] and r['shipments'][0]['snapshot']['execution_id']==h['execution_id']
    result={'watermark':d['watermark'],'hiv':{'destroyed_history':10,'old_shipped_history':75,'approved_release':12,'shipped':8,'available':4,'quarantined':3,'book':7},'covid_kr_state':c['kr_state'],'covid_eu_available':4,'zip_checks':checks,'passed':True};(root/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
