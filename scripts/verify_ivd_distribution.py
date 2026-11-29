"""Read-only verification of distribution snapshots and exported audit ZIPs."""
import io,json,os,subprocess,sys,zipfile
from pathlib import Path
import httpx

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-distribution';demo=json.loads((out/'demo.json').read_text(encoding='utf-8'));checks={}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=30) as c:
        for name in ['hiv-mismatch','hiv-corrected','covid-kr','covid-eu']:
            path=out/(name+'.zip');raw=path.read_bytes()
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                snap=json.loads(z.read('trace.json'));manifest=json.loads(z.read('manifest.json'))
            r=c.get('/ivd/audit-packages/'+manifest['package_id']+'/zip');r.raise_for_status();assert raw==r.content
            result=subprocess.run([sys.executable,'scripts/verify_audit_zip.py',str(path),'--manifest',str(out/(name+'-manifest.json'))],capture_output=True);assert result.returncode==0
            nodes=[n for n in snap['timeline'] if n['kind'] in ['distribution_plan','distribution_confirmation','document_application','distribution_review']];assert nodes
            if name.startswith('covid-'):assert all(n['market']==name.split('-')[-1].upper() for n in nodes)
            checks[name]={'matches_stored_zip':True,'cli_exit_code':0,'distribution_records':len(nodes),'unresolved':len(snap['unresolved'])}
        wrong=c.get('/ivd/document-applications/'+demo['hiv']['mismatch_application_id']).json();corrected=c.get('/ivd/document-applications/'+demo['hiv']['corrected_application_id']).json()
        assert wrong['snapshot']['status']=='mismatch' and corrected['snapshot']['status']=='matched' and corrected['previous_id']==wrong['id']
        assert any(r['capa_id']==demo['hiv']['capa_id'] for r in wrong['reviews'])
        assert wrong['snapshot']['expected_document']['revision']==demo['hiv']['expected_revision'] and wrong['snapshot']['actual_document']['revision']==demo['hiv']['actual_old_revision']
        r=c.get('http://127.0.0.1:8080/?distribution=1');assert r.status_code==200 and 'assets/' in r.text
    checks['linear_correction_and_capa_link']=True;checks['frontend_http_status']=200;checks['browser_interaction_verified']=False
    (out/'artifact-checks.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(checks,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
