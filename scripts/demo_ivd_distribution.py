"""HTTP demo: old IFU mismatch, CAPA review, correction and frozen audit ZIPs."""
import io,json,os,zipfile
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
from uuid import uuid4
import httpx

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-distribution';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date();source=root/'ivd-pms/demo.json'
    if not source.exists():
        import demo_ivd_pms;demo_ivd_pms.main()
    src=json.loads(source.read_text(encoding='utf-8'));report={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0,'shipping_mutations':0,'automatic_recalls':0}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=60) as c:
        def get(p):
            r=c.get('/ivd'+p);r.raise_for_status();return r.json()
        def post(p,v=None,key=None,actor=True):
            r=c.post('/ivd'+p,json=({'reviewer':'가상 배포 검토자',**(v or {})} if actor else v or {}),headers={'Idempotency-Key':key} if key else None);r.raise_for_status();return r.json()
        def ready(p):
            if p['state']=='planned':p=post('/distribution-plans/'+p['id']+'/state',{'state':'pending','reason':'필수 부서에 정확한 문서 개정본 배포'})
            if p['state']=='pending':
                for dep in p['missing_departments']:post('/distribution-plans/'+p['id']+'/confirmations',{'department':dep,'document_id':p['document_id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat()})
                p=post('/distribution-plans/'+p['id']+'/state',{'state':'ready','reason':'필수 부서 확인과 로트·기간 충돌 없음 확인'})
            return p
        def plan(pkg,lot,kind,start,doc=None,change=None):
            document=doc or next(m['document'] for m in pkg['mappings'] if m['section']=='labeling')
            existing=get('/distribution-plans?product_id='+pkg['product']['id']+'&market='+pkg['market'])
            found=next((x for x in existing if x['document_id']==document['id'] and lot['id'] in x['definition']['lot_ids'] and x['document_type']==kind and x['state']!='ended'),None)
            if found:return ready(found)
            return ready(post('/distribution-plans',{'product_id':pkg['product']['id'],'market':pkg['market'],'document_type':kind,'document_id':document['id'],'package_id':pkg['id'],'change_id':change,'effective_from':start,'effective_until':str(today+timedelta(days=90)),'lot_ids':[lot['id']],'departments':['생산','품질'],'reason':'가상 제품 · 검토용 예시 승인 개정본 배포'}))
        def application(p,lot,doc,proof,previous,key,reason):return post('/document-applications',{'plan_id':p['id'],'lot_id':lot['id'],'document_id':doc,'work_date':str(today),'evidence_ids':[proof],'previous_id':previous,'reason':reason},key)
        def freeze(a,name):
            f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'배포·부서 확인·실제 적용·불일치 검토 기록 동결'},name+'-'+tag);r=c.get('/ivd/audit-packages/'+f['id']+'/zip');r.raise_for_status();raw=r.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                (out/(name+'.json')).write_bytes(z.read('trace.json'));(out/(name+'.md')).write_bytes(z.read('summary.md'));(out/(name+'-manifest.json')).write_bytes(z.read('manifest.json'))
                snap=json.loads(z.read('trace.json'))
            check=c.post('/ivd/audit-packages/'+f['id']+'/check',files={'file':('audit.zip',raw)}).json();assert check['matches'];return f,snap,raw
        cp=get('/complaints/'+src['hiv']['complaint_id']);change=get('/changes/'+src['hiv']['change_id']);final_id=next(m['final_package_id'] for m in change['markets'] if m['market']=='EU');pkg=get('/packages/'+final_id);lot=cp['lot'];expected=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling');old=next(m['document'] for m in lot['snapshot']['mappings'] if m['section']=='labeling');assert expected['id']!=old['id']
        p=plan(pkg,lot,'ifu',str(today-timedelta(days=1)),change=change['id'])
        before_lot=get('/lots/'+lot['id']+'/document-applications');prior=next(x for x in before_lot['items'] if x['plan']['id']==p['id'])['actual'];previous=prior['id'] if prior else None
        proof=post('/products/'+cp['product_id']+'/evidence',{'key':'distribution-'+tag,'title':'가상 포장 작업·설명서 확인 증빙','summary':'가상 제품 · 검토용 예시. 실제 적용 개정본을 담당자가 합성 작업 자료로 대조','citation':'가상://배포/'+tag},actor=False)
        wrong=application(p,lot,old['id'],proof['id'],previous,'wrong-'+tag,'합성 작업 자료에서 구개정 설명서 동봉 확인')
        post('/document-applications/'+wrong['id']+'/reviews',{'capa_id':src['hiv']['capa_id'],'change_id':change['id'],'reason':'기존 CAPA 및 승인 변경 요청과 대조해 버전 불일치 검토'})
        audit=post('/audit-cases',{'product_id':cp['product_id'],'markets':['EU'],'lot_ids':[lot['id']],'incident_id':cp['id'],'owner':'가상 감사 담당자'})
        f1,s1,raw1=freeze(audit,'hiv-mismatch');assert any(n['kind']=='document_application' and n['record']['snapshot']['status']=='mismatch' for n in s1['timeline'])
        correction=application(p,lot,expected['id'],proof['id'],wrong['id'],'correct-'+tag,'확인 증빙 재검토: 초기 전사 오류를 정정하고 이전 값 보존. 출고·로트 원장 수정 없음')
        f2,s2,raw2=freeze(audit,'hiv-corrected');assert c.get('/ivd/audit-packages/'+f1['id']+'/zip').content==raw1
        assert correction['snapshot']['status']=='matched';diff=get('/audit-packages/'+f1['id']+'/compare/'+f2['id']);(out/'hiv-diff.json').write_text(json.dumps(diff,ensure_ascii=False,indent=2),encoding='utf-8')
        report['hiv']={'plan_id':p['id'],'plan_version':p['version'],'lot_id':lot['id'],'expected_revision':expected['revision'],'actual_old_revision':old['revision'],'mismatch_application_id':wrong['id'],'corrected_application_id':correction['id'],'corrected_version':correction['version'],'capa_id':src['hiv']['capa_id'],'change_id':change['id'],'audit_id':audit['id'],'before_package_id':f1['id'],'after_package_id':f2['id'],'old_zip_preserved':True,'distribution_nodes_before':sum(n['kind'].startswith('distribution') or n['kind']=='document_application' for n in s1['timeline'])}
        import demo_ivd_pms
        number='DIST-COVID-'+tag;market_results={};cases=[]
        for market,offset in [('KR',-2),('EU',2)]:
            base=demo_ivd_pms.baseline(c,'COVID',market)
            newdoc=post('/products/IVD-COVID-DEMO/documents',{'section':'labeling','content':'가상 제품 · 검토용 예시 / '+market+' 표시사항 개정 '+tag,'citation':'가상://표시/'+market+'/'+tag},actor=False)
            work=post('/packages/'+base['id']+'/versions',{'documents':{'labeling':newdoc['id']}})
            for m in work['mappings']:
                rr=c.patch('/ivd/packages/'+work['id']+'/requirements/'+m['key'],json={'document_id':m['document']['id'],'evidence_ids':[e['id'] for e in m['evidence']],'applicability':'applicable','state':'satisfied','reviewer':'가상 문서 검토자','rationale':'합성 문서 등록 내용과 시장별 기준 연결 확인'});rr.raise_for_status()
            approved=post('/packages/'+work['id']+'/complete')
            lot2=post('/lots',{'product_id':'IVD-COVID-DEMO','market':market,'number':number,'package_id':approved['id']})
            dp=plan(approved,lot2,'labeling',str(today+timedelta(days=offset)),doc=newdoc)
            info=get('/lots/'+lot2['id']+'/document-applications');now_status=next(x for x in info['items'] if x['plan']['id']==dp['id'])['status'];at_start=get('/lots/'+lot2['id']+'/document-applications?as_of='+dp['definition']['effective_from'])
            assert now_status==('unconfirmed' if market=='KR' else 'not_effective');assert at_start['items'][0]['status']=='unconfirmed'
            cp2=post('/complaints',{'received_on':str(today),'product_id':'IVD-COVID-DEMO','market':market,'lot_number':number,'problem_type':'missing_lot_label','description':'가상 제품 · 검토용 예시 / 시장별 표시사항 발효일 확인','observed_facts':'동일 로트 번호의 시장별 배포 기준을 합성 자료로 확인','owner':'가상 포장 담당자','due_date':str(today+timedelta(days=7)),'synthetic':True})
            a=post('/audit-cases',{'product_id':'IVD-COVID-DEMO','markets':[market],'lot_ids':[lot2['id']],'incident_id':cp2['id'],'owner':'가상 감사 담당자'});f,_,_=freeze(a,'covid-'+market.lower())
            market_results[market]={'plan_id':dp['id'],'lot_id':lot2['id'],'lot_number':number,'document_revision':newdoc['revision'],'effective_from':dp['definition']['effective_from'],'current_status':now_status,'status_on_effective_date':'unconfirmed','audit_package_id':f['id']}
        assert market_results['KR']['lot_number']==market_results['EU']['lot_number'] and market_results['KR']['lot_id']!=market_results['EU']['lot_id'];report['covid']=market_results
    (out/'demo.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
