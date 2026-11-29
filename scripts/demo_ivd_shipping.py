"""Real local HTTP shipping gate demo with synthetic records only."""
import io,json,os,zipfile
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
from uuid import uuid4
import httpx

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-shipping';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date();source=root/'ivd-pms/demo.json'
    if not source.exists():
        import demo_ivd_pms;demo_ivd_pms.main()
    src=json.loads(source.read_text(encoding='utf-8'));result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=60) as c:
        def get(p):
            r=c.get('/ivd'+p);r.raise_for_status();return r.json()
        def post(p,v=None,key=None,actor=True,code=None):
            r=c.post('/ivd'+p,json={'reviewer':'가상 출고 검토자',**(v or {})} if actor else v or {},headers={'Idempotency-Key':key} if key else None)
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json().get('detail',r.json())
        def policy(pid,market):
            rows=get('/shipping-policies?product_id='+pid+'&market='+market);v=max((r['version'] for r in rows),default=0)+1
            return post('/shipping-policies',{'product_id':pid,'market':market,'version':v,'required_types':['ifu' if 'HIV' in pid else 'labeling'],'reason':'가상 내부 출고 필수 문서 기준'})
        def ready(p):
            if p['state']=='planned':p=post('/distribution-plans/'+p['id']+'/state',{'state':'pending','reason':'가상 배포 부서 확인 요청'})
            if p['state']=='pending':
                for dep in p['missing_departments']:post('/distribution-plans/'+p['id']+'/confirmations',{'department':dep,'document_id':p['document_id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat()})
                p=post('/distribution-plans/'+p['id']+'/state',{'state':'ready','reason':'정확한 개정본의 필수 부서 확인 완료'})
            return p
        def plan(pkg,lot,doc,start,end,kind):
            found=next((x for x in get('/distribution-plans?product_id='+pkg['product']['id']+'&market='+pkg['market']) if x['document_id']==doc['id'] and lot['id'] in x['definition']['lot_ids'] and x['document_type']==kind and x['state']!='ended'),None)
            return ready(found or post('/distribution-plans',{'product_id':pkg['product']['id'],'market':pkg['market'],'document_type':kind,'document_id':doc['id'],'package_id':pkg['id'],'lot_ids':[lot['id']],'departments':['생산','품질'],'effective_from':str(start),'effective_until':str(end),'reason':'가상 승인 문서 배포 기준'}))
        def actual(p,lot,doc,proof,key):
            matrix=get('/lots/'+lot['id']+'/document-applications');allrecords=[h for x in matrix['items'] for h in x['history'] if h['document_type']==p['document_type']];last=max(allrecords,key=lambda h:h['version']) if allrecords else None
            return post('/document-applications',{'plan_id':p['id'],'lot_id':lot['id'],'document_id':doc['id'],'work_date':str(today),'evidence_ids':[proof['id']],'previous_id':last['id'] if last else None,'reason':'가상 확인 증빙의 실제 문서 개정본 대조·이전 값 보존'},key)
        def request(pid,lot,market,key):return post('/shipping-requests',{'product_id':pid,'lot_id':lot['id'],'market':market,'scheduled_on':str(today),'quantity':17,'requester':'가상 출고 요청자'},key)
        def approve(r,key):return post('/shipping-requests/'+r['id']+'/approve',{'verification_id':r['verifications'][-1]['id'],'reason':'문서별 예정·실제·증빙·부서 확인 근거를 명시 검토'},key)
        def freeze(r,name):
            a=post('/audit-cases',{'product_id':r['product_id'],'markets':[r['market']],'lot_ids':[r['lot_id']],'owner':'가상 출고 감사 담당자'});f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'출고 요청과 당시 문서·증빙·판정·승인 결정 동결'},name+'-'+tag);raw=c.get('/ivd/audit-packages/'+f['id']+'/zip').content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for internal,suffix in [('trace.json','.json'),('summary.md','.md'),('manifest.json','-manifest.json')]:(out/(name+suffix)).write_bytes(z.read(internal))
            return {'audit_id':a['id'],'package_id':f['id']},raw
        def approved_doc(base,title):
            doc=post('/products/'+base['product']['id']+'/documents',{'section':'labeling','content':'가상 제품 · 검토용 예시 / '+title+' '+tag,'citation':'가상://출고문서/'+title+'/'+tag},actor=False);work=post('/packages/'+base['id']+'/versions',{'documents':{'labeling':doc['id']}})
            for m in work['mappings']:
                rr=c.patch('/ivd/packages/'+work['id']+'/requirements/'+m['key'],json={'reviewer':'가상 문서 검토자','rationale':'합성 자료 범위의 문서 개정본 확인','document_id':m['document']['id'],'evidence_ids':[e['id'] for e in m['evidence']],'applicability':'applicable','state':'satisfied'});rr.raise_for_status()
            return post('/packages/'+work['id']+'/complete'),doc
        cp=get('/complaints/'+src['hiv']['complaint_id']);ch=get('/changes/'+src['hiv']['change_id']);pkg=get('/packages/'+next(m['final_package_id'] for m in ch['markets'] if m['market']=='EU'));doc=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling');lot=cp['lot'];old=next(m['document'] for m in lot['snapshot']['mappings'] if m['section']=='labeling')
        # Existing fixture uses Rev.03/Rev.02. On a clean setup advance the approved synthetic IFU once.
        if doc['revision']==2 and old['revision']==1:
            old=doc;pkg,doc=approved_doc(pkg,'HIV Rev.03')
        assert doc['revision']==3 and old['revision']==2,(doc,old)
        p=plan(pkg,lot,doc,today-timedelta(days=1),today+timedelta(days=90),'ifu');policy(cp['product_id'],'EU')
        proof=post('/products/'+cp['product_id']+'/evidence',{'key':'shipping-'+tag,'title':'가상 실제 설명서 적용 증빙','summary':'가상 제품 · 검토용 예시. 합성 포장 확인 자료','citation':'가상://출고확인/'+tag},actor=False)
        wrong=actual(p,lot,old,proof,'wrong-'+tag);r=request(cp['product_id'],lot,'EU','hiv-request-'+tag);assert r['state']=='hold';assert request(cp['product_id'],lot,'EU','hiv-request-'+tag)['id']==r['id']
        post('/shipping-requests/'+r['id']+'/capa-links',{'capa_id':src['hiv']['capa_id'],'reason':'구개정 설명서 적용 불일치를 기존 CAPA와 연결'})
        before,raw=freeze(r,'hiv-hold');post('/shipping-requests/'+r['id']+'/record',{'customer':'가상 거래처','slip_no':'REJECT-'+tag,'line_no':'1','shipped_on':str(today),'reason':'승인 전 거부 확인'},'reject-'+tag,code=409)
        proof2=post('/products/'+cp['product_id']+'/evidence',{'key':proof['key'],'title':'가상 보완·재확인 증빙','summary':'가상 제품 · 검토용 예시. CAPA 관련 추가 확인 자료로 개정 설명서 적용을 담당자가 재확인','citation':'가상://출고재확인/'+tag,'previous_id':proof['id']},actor=False)
        corrected=actual(p,lot,doc,proof2,'correct-'+tag);r=post('/shipping-requests/'+r['id']+'/verify',{'reason':'실제 적용 기록·최신 보완 증빙 재확인'});assert r['state']=='awaiting_approval'
        a=approve(r,'approve-'+tag);assert approve(r,'approve-'+tag)['approval_id']==a['approval_id']
        body={'customer':'가상 승인 거래처','slip_no':'APPROVED-'+tag,'line_no':'1','shipped_on':str(today),'reason':'명시 승인된 기준일·수량과 실제 출고 기록 대조'};ship=post('/shipping-requests/'+r['id']+'/record',body,'ship-'+tag);assert post('/shipping-requests/'+r['id']+'/record',body,'ship-'+tag)['shipment_id']==ship['shipment_id']
        r=get('/shipping-requests/'+r['id']);after,_=freeze(r,'hiv-shipped');assert c.get('/ivd/audit-packages/'+before['package_id']+'/zip').content==raw
        result['hiv']={'request_id':r['id'],'expected_revision':doc['revision'],'initial_actual_revision':old['revision'],'states':['hold','awaiting_approval','approved',r['state']],'wrong_application_id':wrong['id'],'corrected_application_id':corrected['id'],'approval_id':a['approval_id'],'shipment_id':ship['shipment_id'],'hold_package':before,'shipped_package':after,'old_zip_preserved':True,'retries_reused_ids':True}
        import demo_ivd_pms
        number='SHIP-COVID-'+tag;market_results={}
        for market in ['KR','EU']:
            base=demo_ivd_pms.baseline(c,'COVID',market);first,firstdoc=approved_doc(base,'COVID '+market+' 현재 표시사항')
            lot2=post('/lots',{'product_id':'IVD-COVID-DEMO','market':market,'number':number,'package_id':first['id']});policy('IVD-COVID-DEMO',market)
            p1=plan(first,lot2,firstdoc,today-timedelta(days=2),today+timedelta(days=1) if market=='EU' else today+timedelta(days=90),'labeling')
            if market=='EU':
                future,futuredoc=approved_doc(first,'COVID EU 발효 예정 표시사항');p2=plan(future,lot2,futuredoc,today+timedelta(days=2),today+timedelta(days=90),'labeling')
            pr=post('/products/IVD-COVID-DEMO/evidence',{'key':'ship-'+market+'-'+tag,'title':'가상 '+market+' 포장 확인','summary':'가상 제품 · 검토용 예시','citation':'가상://'+market+'/'+tag},actor=False);actual(p1,lot2,firstdoc,pr,'actual-'+market+'-'+tag)
            sr=request('IVD-COVID-DEMO',lot2,market,'request-'+market+'-'+tag);assert sr['state']=='awaiting_approval';before_revision=sr['verifications'][-1]['snapshot']['documents'][0]['expected_document']['revision'];approval=None
            if market=='EU':
                approval=approve(sr,'eu-approve-'+tag);sr=post('/shipping-requests/'+sr['id']+'/revise',{'scheduled_on':str(today+timedelta(days=2)),'quantity':17,'reason':'발효일을 넘긴 출고 예정일 변경: 재검토'});assert sr['state']=='hold'
                assert sr['verifications'][-1]['snapshot']['documents'][0]['expected_document']['id']==futuredoc['id']
            frozen,_=freeze(sr,'covid-'+market.lower());market_results[market]={'request_id':sr['id'],'lot_id':lot2['id'],'lot_number':number,'same_initial_scheduled_on':str(today),'initial_expected_revision':before_revision,'final_scheduled_on':sr['spec']['scheduled_on'],'final_expected_revision':sr['verifications'][-1]['snapshot']['documents'][0]['expected_document']['revision'],'final_state':sr['state'],'prior_approval_id':approval['approval_id'] if approval else None,'audit_package':frozen}
        assert market_results['KR']['initial_expected_revision']!=market_results['EU']['initial_expected_revision'];result['covid']=market_results
        legacy=[x for x in get('/shipments') if x['approval_id'] is None];assert legacy and all(x['approval_label']=='과거 출고 기록 · 승인 이력 없음' for x in legacy);result['legacy_shipments_without_approval']=len(legacy)
    (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
