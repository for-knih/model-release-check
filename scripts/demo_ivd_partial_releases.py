"""Synthetic local partial release demo. No external AI or shipment transmission."""
import io,json,os,zipfile
from pathlib import Path
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from uuid import uuid4
import httpx
import demo_ivd_dispositions
import demo_ivd_pms as pms

def main():
    token=os.getenv('IVD_QA_DEMO_TOKEN')
    if not token:raise SystemExit('서버 등록 QA 토큰을 IVD_QA_DEMO_TOKEN에 설정하세요')
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-partial-releases';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date()
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=120) as c:
        def get(path):
            r=c.get('/ivd'+path);r.raise_for_status();return r.json()
        def post(path,body=None,auth=False,key=None,code=None):
            r=c.post('/ivd'+path,json={'reviewer':'가상 재출고 확인자',**(body or {})},headers={**({'Authorization':'Bearer '+token} if auth else {}),**({'Idempotency-Key':key} if key else {})})
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json().get('detail',r.json())
        def freeze(a,name):
            f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'보관 단위·부분 해제·출고 전 검증과 당시 근거 동결'},key='freeze-'+tag+'-'+name);response=c.get('/ivd/audit-packages/'+f['id']+'/zip');response.raise_for_status();raw=response.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for src,ext in [('trace.json','.json'),('summary.md','.md'),('manifest.json','-manifest.json')]:(out/(name+ext)).write_bytes(z.read(src))
            return f,raw
        def units(h,e,execution,document,application):
            pos=h['inventory']['positions'][0]
            def make(qty,name,identified):return post('/storage-units',{'position_id':pos['id'],'code':name+'-'+tag,'quantity':qty,'identified':identified,'evidence_ids':[e],'reason':'가상 제품 · 검토용 예시 실물 표찰·보관 범위 확인'},key='unit-'+uuid4().hex)
            u=make(12,'정정확인12',True);mixed=make(3,'미확인3',False)
            cr=post('/storage-units/'+u['id']+'/corrections',{'execution_id':execution,'quantity':12,'document_id':document,'application_id':application,'evidence_ids':[e],'reason':'구분된 단위12의 설명서·표시 교체 확인'},key='scope-'+uuid4().hex)
            r=post('/partial-releases',{'unit_id':u['id'],'correction_id':cr['id'],'quantity':12,'evidence_ids':[e],'reason':'정정 확인분12만 부분 해제','requester':'가상 격리 담당자','basis_date':str(today)},key='release-'+uuid4().hex)
            return u,mixed,cr,r
        def approve_release(r):return post('/partial-releases/'+r['id']+'/approve',{'reason':'실물 식별·문서·증빙·타 보류를 QA 확인'},True)
        def ship_request(h,r):return post('/shipping-requests',{'product_id':h['product_id'],'lot_id':h['lot_id'],'market':h['market'],'scheduled_on':str(today),'quantity':12,'requester':'가상 출고 요청자','release_approval_id':r['id']},key='request-'+uuid4().hex)
        def approve_shipping(sr):return post('/shipping-requests/'+sr['id']+'/approve',{'verification_id':sr['verifications'][-1]['id'],'reason':'해제 승인과 실제 출고일 문서 적용 검토'},key='approve-'+uuid4().hex)
        def ship(sr,qty,key):return post('/shipping-requests/'+sr['id']+'/record',{'quantity':qty,'customer':'가상 재출고 거래처','slip_no':'RELEASE-'+tag+'-'+key,'line_no':'1','shipped_on':str(today),'reason':'부분 해제 승인분 실제 출고 확인'},key='ship-'+tag+'-'+key)
        previous=root/'ivd-dispositions'/'demo.json'
        if not previous.exists():demo_ivd_dispositions.main()
        prior=json.loads(previous.read_text(encoding='utf-8'));h=get('/quality-holds/'+prior['hiv']['hold_id']);summary=get('/lots/'+h['lot_id']+'/partial-release-summary')
        if summary['units'] or summary['book_quantity']!=15:
            demo_ivd_dispositions.main();prior=json.loads(previous.read_text(encoding='utf-8'));h=get('/quality-holds/'+prior['hiv']['hold_id'])
        e=h['inventory']['positions'][0]['confirmation']['evidence_ids'][0];work=get('/dispositions/'+prior['hiv']['rework_request_id']);x=next(v for v in work['executions'] if v['effective']);doc=x['snapshot']['document_id'];app=x['snapshot']['application_id']
        before_old=[get('/shipments/'+v['id'])['authorization'] for v in h['applied']['shipped']['shipments']]
        u,mixed,cr,r=units(h,e,x['id'],doc,app);a=post('/audit-cases',{'product_id':h['product_id'],'markets':[h['market']],'lot_ids':[h['lot_id']],'incident_id':h['source_id'],'owner':'가상 감사 검토자'});f1,raw=freeze(a,'hiv-before-release');r=approve_release(r);assert approve_release(r)['id']==r['id']
        sr=ship_request(h,r);approve_shipping(sr);slip=ship(sr,8,'HIV-eight');assert ship(sr,8,'HIV-eight')['shipment_id']==slip['shipment_id']
        hs=get('/lots/'+h['lot_id']+'/partial-release-summary');assert (hs['available_quantity'],hs['quarantined_quantity'],hs['book_quantity'])==(4,3,7)
        assert get('/dispositions/'+prior['hiv']['destroy_request_id'])['executed_quantity']==10 and get('/recalls/'+h['recall_id'])['totals']['target']==75
        assert [get('/shipments/'+v['id'])['authorization'] for v in h['applied']['shipped']['shipments']]==before_old
        f2,_=freeze(a,'hiv-released12-shipped8');assert c.get('/ivd/audit-packages/'+f1['id']+'/zip').content==raw
        result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0,'hiv':{'hold_id':h['id'],'lot_id':h['lot_id'],'unit_id':u['id'],'unconfirmed_unit_id':mixed['id'],'correction_id':cr['id'],'execution_id':x['id'],'release_id':r['id'],'shipping_request_id':sr['id'],'shipment_id':slip['shipment_id'],'initial_after_destroy':15,'destroyed_history':10,'old_shipped_history':75,'recall_target':75,'confirmed_work_scope':12,'approved_release':12,'shipped':8,'available':4,'quarantined':3,'book':7,'old_slip_basis_preserved':True,'old_zip_preserved':True,'packages':[f1['id'],f2['id']]}}

        # Same product/lot number, separately allocated market stock. KR crosses tomorrow's boundary.
        number='PARTIAL-COVID-'+tag
        def covid_setup(market):
            pkg=pms.baseline(c,'COVID',market);pid=pkg['product']['id'];lot=post('/lots',{'product_id':pid,'market':market,'number':number,'package_id':pkg['id']})
            rr=c.post('/ivd/products/'+pid+'/evidence',json={'key':'partial-release-'+market+'-'+tag,'title':'가상 표찰·문서 교체·실물 확인','summary':'가상 제품 · 검토용 예시','citation':'가상://부분해제/'+tag});rr.raise_for_status();proof=rr.json()['id']
            pol=get('/shipping-policies?product_id='+pid+'&market='+market);post('/shipping-policies',{'product_id':pid,'market':market,'version':max((v['version'] for v in pol),default=0)+1,'required_types':['labeling'],'reason':'가상 시장별 재출고 기준'})
            document=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling')
            def ready(package,document,first,last):
                plan=post('/distribution-plans',{'product_id':pid,'market':market,'document_type':'labeling','document_id':document['id'],'package_id':package['id'],'lot_ids':[lot['id']],'departments':['생산','품질'],'effective_from':str(first),'effective_until':str(last),'reason':'가상 시장별 발효 기준'})
                post('/distribution-plans/'+plan['id']+'/state',{'state':'pending','reason':'개정본 확인'})
                for dep in ['생산','품질']:post('/distribution-plans/'+plan['id']+'/confirmations',{'department':dep,'document_id':document['id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat()})
                return post('/distribution-plans/'+plan['id']+'/state',{'state':'ready','reason':'범위·부서 확인 완료'})
            plan=ready(pkg,document,today-timedelta(days=1),today if market=='KR' else today+timedelta(days=40))
            def actual(prev=None):return post('/document-applications',{'plan_id':plan['id'],'lot_id':lot['id'],'document_id':document['id'],'work_date':str(today),'previous_id':prev,'evidence_ids':[proof],'reason':'가상 실물 표시 교체 확인'},key='actual-'+uuid4().hex)
            original=actual();post('/inventory/receipts',{'lot_id':lot['id'],'warehouse':'가상 시장별 창고','location':market+'-확인구역','quantity':15,'evidence_ids':[proof],'reason':'합성 입고15'},key='receipt-'+uuid4().hex)
            cp=pms.complaint(c,pkg,lot['number']);hold=post('/quality-holds',{'product_id':pid,'lot_id':lot['id'],'market':market,'source_kind':'complaint','source_id':cp['id'],'reason':'가상 외부 상자 로트 표기 누락','requester':'가상 조사자','evidence_ids':[proof]},key='hold-'+uuid4().hex);hold=post('/quality-holds/'+hold['id']+'/apply',{'reason':'가상 품질 조사 보류'})
            pos=hold['inventory']['positions'][0];post('/inventory/positions/'+pos['id']+'/quarantine-counts',{'physical_quantity':15,'quarantine_quantity':15,'previous_id':pos['count_id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat(),'evidence_ids':[proof],'reason':'장부·실물15 전량 격리 확인'});hold=post('/quality-holds/'+hold['id']+'/confirm-isolation',{'reason':'현재 실물15 격리'})
            d=post('/dispositions',{'position_id':pos['id'],'product_id':pid,'lot_id':lot['id'],'market':market,'hold_id':hold['id'],'kind':'document_rework','quantity':15,'reason':'가상 표기 교체 후 재검토','requester':'가상 작업 요청자','evidence_ids':[proof]},key='disposition-'+uuid4().hex);post('/dispositions/'+d['id']+'/submit',{'reason':'QA 의뢰'});post('/dispositions/'+d['id']+'/approve',{'reason':'작업 범위·수량 확인'},True);replacement=actual(original['id']);ex=post('/dispositions/'+d['id']+'/executions',{'quantity':15,'executed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat(),'evidence_ids':[proof],'document_id':document['id'],'application_id':replacement['id'],'reason':'가상 교체 작업 실행 확인'},key='execution-'+uuid4().hex)
            unit,mix,scope,release=units(hold,proof,ex['execution_id'],document['id'],replacement['id']);release=approve_release(release);request=ship_request(hold,release);approve_shipping(request)
            return pkg,lot,hold,release,request,ready,document
        kp,kl,kh,kr,ks,kready,kdoc=covid_setup('KR');ep,el,eh,er,es,_,edoc=covid_setup('EU');eu_slip=ship(es,8,'EU-eight');eu_before=get('/shipments/'+eu_slip['shipment_id'])['authorization'];eu_release_before=get('/partial-releases/'+er['id'])['approval']
        case=post('/audit-cases',{'product_id':'IVD-COVID-DEMO','markets':['KR','EU'],'lot_ids':[kl['id'],el['id']],'owner':'가상 시장별 감사 담당자'});cb,cbraw=freeze(case,'covid-before-boundary')
        res=c.post('/ivd/products/IVD-COVID-DEMO/documents',json={'section':'labeling','content':'가상 제품 · 검토용 예시. 국내 표시사항 새 발효 개정 '+tag,'citation':'가상://국내/발효/'+tag});res.raise_for_status();newdoc=res.json();newpkg=post('/packages/'+kp['id']+'/versions',{'documents':{'labeling':newdoc['id']}})
        m=next(m for m in newpkg['mappings'] if m['section']=='labeling');res=c.patch('/ivd/packages/'+newpkg['id']+'/requirements/'+m['key'],json={'reviewer':'가상 문서 검토자','document_id':newdoc['id'],'evidence_ids':[e['id'] for e in m['evidence']],'applicability':'applicable','state':'satisfied','rationale':'가상 국내 개정본 검토'});res.raise_for_status();newpkg=post('/packages/'+newpkg['id']+'/complete');tomorrow=today+timedelta(days=1);nextplan=kready(newpkg,newdoc,tomorrow,tomorrow+timedelta(days=30))
        revised=post('/shipping-requests/'+ks['id']+'/revise',{'scheduled_on':str(tomorrow),'quantity':12,'reason':'가상 예정일을 국내 새 표시 발효일로 변경'});assert revised['state']=='hold';ctx=revised['verifications'][-1]['snapshot']['partial_release'];assert ctx['changes']
        kfinal=get('/partial-releases/'+kr['id']);assert kfinal['state']=='needs_review' and kfinal['unit']['available']==0
        assert get('/shipments/'+eu_slip['shipment_id'])['authorization']==eu_before and get('/partial-releases/'+er['id'])['approval']==eu_release_before
        ca,_=freeze(case,'covid-kr-review-eu-preserved');assert c.get('/ivd/audit-packages/'+cb['id']+'/zip').content==cbraw
        result['covid']={'lot_number':number,'kr_lot_id':kl['id'],'eu_lot_id':el['id'],'kr_release_id':kr['id'],'eu_release_id':er['id'],'kr_request_id':ks['id'],'eu_request_id':es['id'],'eu_shipment_id':eu_slip['shipment_id'],'original_kr_document_revision':kdoc['revision'],'new_kr_document_revision':newdoc['revision'],'eu_document_revision':edoc['revision'],'new_effective_on':str(tomorrow),'kr_state':kfinal['state'],'kr_available':0,'kr_requarantined_release':12,'eu_available':get('/partial-releases/'+er['id'])['available_quantity'],'eu_basis_preserved':True,'old_zip_preserved':True,'changes':ctx['changes'],'packages':[cb['id'],ca['id']]}
    (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps({'hiv':result['hiv'],'covid':{k:v for k,v in result['covid'].items() if k!='changes'}},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
