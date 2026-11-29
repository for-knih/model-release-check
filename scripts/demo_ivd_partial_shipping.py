"""Local synthetic partial shipping, correction/return separation and recall reconciliation."""
import io,json,os,zipfile
from pathlib import Path
from uuid import uuid4
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import httpx

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-partial-shipping';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date();result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=60) as c:
        def get(p):
            r=c.get('/ivd'+p);r.raise_for_status();return r.json()
        def post(p,v=None,key=None,actor=True,code=None):
            r=c.post('/ivd'+p,json={'reviewer':'가상 부분 출고 검토자',**(v or {})} if actor else v or {},headers={'Idempotency-Key':key} if key else None)
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json().get('detail',r.json())
        def policy(pid,kind):
            rows=get('/shipping-policies?product_id='+pid+'&market=EU');return post('/shipping-policies',{'product_id':pid,'market':'EU','version':max((r['version'] for r in rows),default=0)+1,'required_types':[kind],'reason':'가상 내부 부분 출고 검증 기준'})
        def ready(pkg,lot,kind,first,last):
            doc=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling');p=post('/distribution-plans',{'product_id':pkg['product']['id'],'market':'EU','document_type':kind,'document_id':doc['id'],'package_id':pkg['id'],'lot_ids':[lot['id']],'departments':['생산','품질'],'effective_from':str(first),'effective_until':str(last),'reason':'가상 승인 문서 부분 출고 적용 기준'})
            post('/distribution-plans/'+p['id']+'/state',{'state':'pending','reason':'정확한 개정본 확인 요청'})
            for dep in ['생산','품질']:post('/distribution-plans/'+p['id']+'/confirmations',{'department':dep,'document_id':doc['id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat()})
            return post('/distribution-plans/'+p['id']+'/state',{'state':'ready','reason':'부서 확인·범위 충돌 없음 확인'})
        def actual(p,lot,e,day,previous=None):return post('/document-applications',{'plan_id':p['id'],'lot_id':lot['id'],'document_id':p['document_id'],'work_date':str(day),'evidence_ids':[e['id']],'previous_id':previous,'reason':'가상 포장 작업의 실제 개정본 확인'},'actual-'+uuid4().hex)
        def req(pkg,lot,day):return post('/shipping-requests',{'product_id':pkg['product']['id'],'lot_id':lot['id'],'market':'EU','scheduled_on':str(day),'quantity':100,'requester':'가상 부분 출고 요청자'},'request-'+uuid4().hex)
        def approve(r):return post('/shipping-requests/'+r['id']+'/approve',{'verification_id':r['verifications'][-1]['id'],'reason':'잔량 문서 기준과 수량을 명시 검토'},'approve-'+uuid4().hex)
        def slip(r,qty,customer,day,key,code=None):return post('/shipping-requests/'+r['id']+'/record',{'quantity':qty,'customer':customer,'slip_no':'PART-'+tag+'-'+key,'line_no':'1','shipped_on':str(day),'reason':'가상 부분 출고 실적 확인'},'slip-'+tag+'-'+key,code=code)
        def freeze(r,cp,name):
            a=post('/audit-cases',{'product_id':r['product_id'],'markets':['EU'],'lot_ids':[r['lot_id']],'incident_id':cp['id'],'owner':'가상 감사 담당자'});f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'부분 출고·잔량·정정·반품·회수 개정본 동결'},name+'-'+tag);response=c.get('/ivd/audit-packages/'+f['id']+'/zip');response.raise_for_status();raw=response.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for name2,suffix in [('trace.json','.json'),('summary.md','.md'),('manifest.json','-manifest.json')]:(out/(name+suffix)).write_bytes(z.read(name2))
            return f,raw
        import demo_ivd_pms
        pkg=demo_ivd_pms.baseline(c,'HIV','EU');lot=post('/lots',{'product_id':'IVD-HIV-DEMO','market':'EU','number':'PART-HIV-'+tag,'package_id':pkg['id']});e=post('/products/IVD-HIV-DEMO/evidence',{'key':'partial-'+tag,'title':'가상 출고·정정·회수 증빙','summary':'가상 제품 · 검토용 예시. 합성 전표 메타데이터','citation':'가상://부분/'+tag},actor=False);policy('IVD-HIV-DEMO','ifu');p=ready(pkg,lot,'ifu',today-timedelta(days=1),today+timedelta(days=90));actual(p,lot,e,today);r=req(pkg,lot,today);approve(r)
        a=slip(r,40,'거래처 A',today,'A');assert slip(r,40,'거래처 A',today,'A')['shipment_id']==a['shipment_id'];b=slip(r,35,'거래처 B',today,'B');post('/shipping-requests/'+r['id']+'/cancel-remaining',{'quantity':25,'reason':'가상 미출고 잔량 25개 취소'},'cancel-'+tag)
        primary=get('/shipping-requests/'+r['id']);assert primary['quantity_balance']['effective_shipped_quantity']==75 and primary['quantity_balance']['remaining_quantity']==0
        cp=demo_ivd_pms.complaint(c,pkg,lot['number']);rr=post('/recalls',{'product_id':'IVD-HIV-DEMO','complaint_id':cp['id'],'lot_ids':[lot['id']],'reason':'가상 이전 설명서 관련 회수 수량 검토','owner':'가상 회수 검토자','contact':'가상 담당 연락처'})
        def confirm(rr,why):
            preview=get('/recalls/'+rr['id']+'/target-preview');return post('/recalls/'+rr['id']+'/confirm-targets',{'expected_fingerprint':preview['fingerprint'],'reason':why})
        rr=confirm(rr,'실제 유효 출고 A40/B35 확인. 미출고 취소 제외');assert rr['totals']['target']==75;old=rr['revisions'][0];f1,raw1=freeze(primary,cp,'hiv-75-target')
        post('/shipping-requests/'+r['id']+'/shipments/'+b['shipment_id']+'/corrections',{'expected_revision':1,'quantity':30,'reason':'합성 전표 입력 오류 35→30 검토 확정','evidence_ids':[e['id']]},'correct-'+tag)
        preview=get('/recalls/'+rr['id']+'/target-preview');assert preview['changes'][0]['delta']==-5;rr=confirm(rr,'입력 정정으로 B35→30, 대상 합계70 재확정');assert rr['revisions'][0]==old and rr['totals']['target']==70
        account=next(x for x in rr['accounts'] if x['customer']=='거래처 A');receipt=post('/recalls/'+rr['id']+'/receipts',{'account_id':account['id'],'physical':5,'onsite':0,'reason':'가상 실제 반품5 확인','evidence_ids':[e['id']]},'receipt-'+tag);post('/shipping-requests/'+r['id']+'/returns',{'receipt_id':receipt['id'],'quantity':5,'reason':'기존 실물 회수에 연결. 출고 사실/잔량 변경 없음'},'return-'+tag)
        updated=get('/shipping-requests/'+r['id']);f2,_=freeze(updated,cp,'hiv-corrected-return');assert c.get('/ivd/audit-packages/'+f1['id']+'/zip').content==raw1
        result['hiv']={'request_id':r['id'],'primary_balance':primary['quantity_balance'],'shipments':{'A':a['shipment_id'],'B':b['shipment_id']},'recall_id':rr['id'],'recall_v1_targets':old['snapshot']['targets'],'recall_v2_total':rr['totals']['target'],'correction_delta':-5,'after_correction_and_return':updated['quantity_balance'],'receipt_id':receipt['id'],'old_recall_preserved':True,'old_zip_preserved':True,'packages':{'primary':f1['id'],'corrected':f2['id']}}
        base=demo_ivd_pms.baseline(c,'COVID','EU');l2=post('/lots',{'product_id':'IVD-COVID-DEMO','market':'EU','number':'PART-COVID-'+tag,'package_id':base['id']});e2=post('/products/IVD-COVID-DEMO/evidence',{'key':'partial-covid-'+tag,'title':'가상 표시사항 작업 확인','summary':'가상 제품 · 검토용 예시','citation':'가상://표시/'+tag},actor=False);policy('IVD-COVID-DEMO','labeling');yesterday=today-timedelta(days=1);oldplan=ready(base,l2,'labeling',yesterday-timedelta(days=1),yesterday);oldactual=actual(oldplan,l2,e2,yesterday);cr=req(base,l2,yesterday);approve(cr);first=slip(cr,40,'거래처 C',yesterday,'C-first');first_basis=get('/shipments/'+first['shipment_id'])['authorization']
        newdoc=post('/products/IVD-COVID-DEMO/documents',{'section':'labeling','content':'가상 제품 · 검토용 예시. 부분 출고 후 발효 표시사항 '+tag,'citation':'가상://발효/'+tag},actor=False);work=post('/packages/'+base['id']+'/versions',{'documents':{'labeling':newdoc['id']}})
        for m in work['mappings']:
            response=c.patch('/ivd/packages/'+work['id']+'/requirements/'+m['key'],json={'reviewer':'가상 문서 검토자','rationale':'합성 표시사항 개정 검토','document_id':m['document']['id'],'evidence_ids':[x['id'] for x in m['evidence']],'applicability':'applicable','state':'satisfied'});response.raise_for_status()
        approved_pkg=post('/packages/'+work['id']+'/complete');newplan=ready(approved_pkg,l2,'labeling',today,today+timedelta(days=90));failed=slip(cr,60,'거래처 C',today,'C-blocked',code=409);assert failed['request']['state']=='hold';ccp=demo_ivd_pms.complaint(c,base,l2['number']);cf1,_=freeze(get('/shipping-requests/'+cr['id']),ccp,'covid-remaining-hold')
        actual(newplan,l2,e2,today,oldactual['id']);cr=post('/shipping-requests/'+cr['id']+'/revise',{'scheduled_on':str(today),'quantity':100,'reason':'잔량60의 실제 출고일과 새 표시 기준 재검토'});approve(cr);second=slip(cr,60,'거래처 C',today,'C-second');cr=get('/shipping-requests/'+cr['id']);cf2,_=freeze(cr,ccp,'covid-completed');assert get('/shipments/'+first['shipment_id'])['authorization']==first_basis
        result['covid']={'request_id':cr['id'],'first_date':str(yesterday),'second_date':str(today),'old_document_revision':oldplan['definition']['document']['revision'],'new_document_revision':newdoc['revision'],'first_shipment_id':first['shipment_id'],'second_shipment_id':second['shipment_id'],'remaining_hold_observed':True,'final_balance':cr['quantity_balance'],'first_basis_preserved':True,'packages':{'hold':cf1['id'],'completed':cf2['id']}}
    (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
