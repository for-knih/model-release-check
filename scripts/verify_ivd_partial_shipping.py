"""Read-only evidence checks for partial shipment and recall reconciliation demos."""
import io,json,os,subprocess,sys,zipfile
from pathlib import Path
import httpx

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-partial-shipping';d=json.loads((out/'demo.json').read_text(encoding='utf-8'));checks={}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=45) as c:
        for name in ['hiv-75-target','hiv-corrected-return','covid-remaining-hold','covid-completed']:
            raw=(out/(name+'.zip')).read_bytes()
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                manifest=json.loads(z.read('manifest.json'));snap=json.loads(z.read('trace.json'));node=next(n for n in snap['timeline'] if n['kind']=='shipping_request');r=node['record'];b=r['quantity_balance']
            response=c.get('/ivd/audit-packages/'+manifest['package_id']+'/zip');response.raise_for_status();assert response.content==raw
            cli=subprocess.run([sys.executable,'scripts/verify_audit_zip.py',str(out/(name+'.zip')),'--manifest',str(out/(name+'-manifest.json'))],capture_output=True);assert cli.returncode==0
            assert b['approved_quantity']==b['effective_shipped_quantity']+b['cancelled_quantity']+b['remaining_quantity']
            checks[name]={'matches_stored_zip':True,'cli_exit_code':0,'balance':b,'shipment_count':len(r['shipment_links'])}
        rr=c.get('/ivd/recalls/'+d['hiv']['recall_id']).json();assert sum(t['target'] for t in rr['revisions'][0]['snapshot']['targets'])==75 and rr['totals']['target']==70
        h=c.get('/ivd/shipping-requests/'+d['hiv']['request_id']).json();assert h['quantity_balance']['physical_return_quantity']==5 and h['quantity_balance']['remaining_quantity']==5
        cov=c.get('/ivd/shipping-requests/'+d['covid']['request_id']).json();assert cov['quantity_balance']['effective_shipped_quantity']==100
        first=c.get('/ivd/shipments/'+d['covid']['first_shipment_id']).json();last=c.get('/ivd/shipments/'+d['covid']['second_shipment_id']).json()
        rev=lambda x:x['authorization']['approval_basis']['verification']['documents'][0]['expected_document']['revision']
        assert rev(first)==d['covid']['old_document_revision'] and rev(last)==d['covid']['new_document_revision']
        assert c.get('http://127.0.0.1:8080/?shipping=1').status_code==200
    checks.update(recall_v1_preserved_75=True,recall_v2_effective_70=True,return_does_not_restore_available_quantity=True,first_slip_basis_preserved=True,frontend_http_status=200,browser_qa_included_in_this_script=False)
    (out/'artifact-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(checks,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
