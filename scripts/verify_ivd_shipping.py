"""Read-only HTTP and ZIP evidence checks for the shipping gate demo."""
import io,json,os,subprocess,sys,zipfile
from pathlib import Path
import httpx

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-shipping';demo=json.loads((out/'demo.json').read_text(encoding='utf-8'));checks={}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=30) as c:
        for name in ['hiv-hold','hiv-shipped','covid-kr','covid-eu']:
            raw=(out/(name+'.zip')).read_bytes()
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                manifest=json.loads(z.read('manifest.json'));snapshot=json.loads(z.read('trace.json'))
            r=c.get('/ivd/audit-packages/'+manifest['package_id']+'/zip');r.raise_for_status();assert r.content==raw
            node=next(n for n in snapshot['timeline'] if n['kind']=='shipping_request');request=node['record'];assert request['verifications']
            if name=='hiv-hold':assert request['state']=='hold' and not request['approvals']
            if name=='hiv-shipped':assert request['state']=='shipped' and len(request['approvals'])==len(request['shipment_links'])==1
            cli=subprocess.run([sys.executable,'scripts/verify_audit_zip.py',str(out/(name+'.zip')),'--manifest',str(out/(name+'-manifest.json'))],capture_output=True);assert cli.returncode==0
            checks[name]={'package_id':manifest['package_id'],'matches_stored_zip':True,'cli_exit_code':0,'shipping_state':request['state'],'verification_versions':len(request['verifications']),'approval_count':len(request['approvals'])}
        covid=demo['covid'];kr=c.get('/ivd/shipping-requests/'+covid['KR']['request_id']).json();eu=c.get('/ivd/shipping-requests/'+covid['EU']['request_id']).json()
        initial=lambda r:r['verifications'][0]['snapshot']['documents'][0]['expected_document']['revision']
        assert initial(kr)!=initial(eu) and eu['verifications'][-1]['snapshot']['documents'][0]['status']=='mismatch'
        assert eu['state']=='hold' and eu['approvals'] and not eu['shipment_links']
        ships=c.get('/ivd/shipments').json();link=next(s for s in ships if s['id']==demo['hiv']['shipment_id']);assert link['approval_id']==demo['hiv']['approval_id']
        legacy=[s for s in ships if s['approval_id'] is None];assert len(legacy)==demo['legacy_shipments_without_approval']
        assert all(s['approval_label']=='과거 출고 기록 · 승인 이력 없음' for s in legacy)
        r=c.get('http://127.0.0.1:8080/?shipping=1');assert r.status_code==200 and 'assets/' in r.text
    checks.update(market_versions_independent=True,date_change_invalidates_approval=True,legacy_records_preserved=len(legacy),frontend_http_status=200,browser_interaction_verified=False)
    (out/'artifact-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(checks,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
