"""Read-only audit package checks plus tampered local ZIP fixtures."""
import io,json,os,subprocess,sys,zipfile
from pathlib import Path
import httpx


def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-audit';checks={};summary={}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=30) as c:
        for name in ['hiv-eu-audit','covid-before','covid-after','covid-kr','covid-eu']:
            path=root/(name+'.zip');raw=path.read_bytes()
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                manifest=json.loads(z.read('manifest.json'));snap=json.loads(z.read('trace.json'));count=len(z.namelist())
            r=c.get('/ivd/audit-packages/'+manifest['package_id']+'/zip');r.raise_for_status();assert raw==r.content
            code=subprocess.run([sys.executable,'scripts/verify_audit_zip.py',str(path),'--manifest',str(root/(name+'-manifest.json'))],capture_output=True).returncode;assert code==0
            if name in ['covid-kr','covid-eu']:
                market=name.split('-')[-1].upper();assert all(n['market']==market for n in snap['timeline'] if n['kind'] in ['market_reporting','internal_report'])
            summary[name]={'package_id':manifest['package_id'],'version':manifest['version'],'zip_files':count,'timeline_records':len(snap['timeline']),'unresolved':len(snap['unresolved']),'cli_exit_code':code,'matches_stored_zip':True}
        raw=(root/'covid-after.zip').read_bytes()
        for action,target in [('missing','summary.md'),('changed','trace.json')]:
            stream=io.BytesIO()
            with zipfile.ZipFile(io.BytesIO(raw)) as src,zipfile.ZipFile(stream,'w',zipfile.ZIP_DEFLATED) as dst:
                for path in src.namelist():
                    if action=='missing' and path==target:continue
                    dst.writestr(path,b'changed content' if action=='changed' and path==target else src.read(path))
            path=root/('tampered-'+action+'.zip');path.write_bytes(stream.getvalue())
            result=subprocess.run([sys.executable,'scripts/verify_audit_zip.py',str(path),'--manifest',str(root/'covid-after-manifest.json'),'--json-output',str(root/('tampered-'+action+'-check.json'))],capture_output=True)
            assert result.returncode==1;checks[action]={'path':target,'cli_exit_code':result.returncode}
        r=c.get('http://127.0.0.1:8080/?audit=1');assert r.status_code==200 and 'assets/' in r.text
    data={'watermark':'가상 제품 · 검토용 예시','packages':summary,'tamper_detection':checks,'frontend_http_status':200,'browser_interaction_verified':False}
    (root/'artifact-checks.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(data,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
