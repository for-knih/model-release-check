"""Synthetic HTTP demo: shared quarantine, market isolation and explicit release."""
import io,json,os,zipfile
from pathlib import Path
from uuid import uuid4
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import httpx
import demo_ivd_pms as pms

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-holds';out.mkdir(parents=True,exist_ok=True)
    tag=uuid4().hex[:8];now=datetime.now(ZoneInfo('Asia/Seoul'));day=now.date();result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=90) as c:
        def get(path):
            r=c.get('/ivd'+path);r.raise_for_status();return r.json()
        def post(path,body=None,key=None,code=None):
            r=c.post('/ivd'+path,json={'reviewer':'가상 품질 검토자',**(body or {})},headers={'Idempotency-Key':key} if key else None)
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json().get('detail',r.json())
        def setup(product,market,number,quantity):
            pkg=pms.baseline(c,product,market);pid=pkg['product']['id'];lot=post('/lots',{'product_id':pid,'market':market,'number':number,'package_id':pkg['id']})
            r=c.post('/ivd/products/'+pid+'/evidence',json={'key':'hold-'+market+'-'+uuid4().hex,'title':'가상 입고·포장·격리 조사 증빙','summary':'가상 제품 · 검토용 예시. 합성 창고 확인 메타데이터','citation':'가상://격리/'+tag});r.raise_for_status();e=r.json()['id']
            kind='ifu' if product=='HIV' else 'labeling';policies=get('/shipping-policies?product_id='+pid+'&market='+market)
            post('/shipping-policies',{'product_id':pid,'market':market,'version':max((p['version'] for p in policies),default=0)+1,'required_types':[kind],'reason':'가상 내부 출고 기준'})
            doc=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling');plan=post('/distribution-plans',{'product_id':pid,'market':market,'document_type':kind,'document_id':doc['id'],'package_id':pkg['id'],'lot_ids':[lot['id']],'departments':['생산','품질'],'effective_from':str(day-timedelta(days=1)),'effective_until':str(day+timedelta(days=30)),'reason':'가상 문서 배포'})
            post('/distribution-plans/'+plan['id']+'/state',{'state':'pending','reason':'개정본 확인 요청'})
            for dep in ['생산','품질']:post('/distribution-plans/'+plan['id']+'/confirmations',{'department':dep,'document_id':doc['id'],'confirmed_at':now.isoformat()})
            post('/distribution-plans/'+plan['id']+'/state',{'state':'ready','reason':'필수 확인 완료'})
            post('/document-applications',{'plan_id':plan['id'],'lot_id':lot['id'],'document_id':doc['id'],'work_date':str(day),'evidence_ids':[e],'reason':'가상 실제 포장 확인'},'actual-'+uuid4().hex)
            inv=post('/inventory/receipts',{'lot_id':lot['id'],'warehouse':'가상 중앙 창고','location':market+'-01','quantity':quantity,'evidence_ids':[e],'reason':'합성 입고 확인'},'receipt-'+uuid4().hex)
            req=post('/shipping-requests',{'product_id':pid,'lot_id':lot['id'],'market':market,'scheduled_on':str(day),'quantity':quantity,'requester':'가상 출고 요청자'},'req-'+uuid4().hex)
            approve(req)
            return pkg,lot,e,req,inv
        def approve(req):return post('/shipping-requests/'+req['id']+'/approve',{'verification_id':req['verifications'][-1]['id'],'reason':'문서·증빙·품질 보류 검증 결과 확인'},'approve-'+uuid4().hex)
        def ship(req,qty,customer,key,code=None):return post('/shipping-requests/'+req['id']+'/record',{'quantity':qty,'customer':customer,'slip_no':'HOLD-'+tag+'-'+key,'line_no':'1','shipped_on':str(day),'reason':'가상 출고 실적'},'ship-'+tag+'-'+key,code)
        def hold(pkg,lot,cp,key):
            body={'product_id':pkg['product']['id'],'lot_id':lot['id'],'market':lot['market'],'source_kind':'complaint','source_id':cp['id'],'reason':'가상 포장 품질 조사 중 출고 보류','requester':'가상 조사자'}
            h=post('/quality-holds',body,key);assert post('/quality-holds',body,key)['id']==h['id']
            return post('/quality-holds/'+h['id']+'/apply',{'reason':'범위·기출고량 확인 후 보류 적용'})
        def isolate(h,e,qty,previous=None):
            pos=h['inventory']['positions'][0]
            post('/inventory/positions/'+pos['id']+'/quarantine-counts',{'physical_quantity':qty,'quarantine_quantity':qty,'previous_id':previous,'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat(),'evidence_ids':[e],'reason':'가상 창고 전량 실물 격리 확인'})
            return post('/quality-holds/'+h['id']+'/confirm-isolation',{'reason':'실물·장부 수량 대사 확인'})
        def release(h,e):
            post('/quality-holds/'+h['id']+'/release-review',{'investigation_result':'가상 조사 완료 및 포장 확인','difference_disposition':'장부·실물 차이 없음','evidence_ids':[e],'reason':'가상 해제 근거 검토'})
            return post('/quality-holds/'+h['id']+'/release',{'reason':'격리 확인·조사 증빙 검토 후 해제'})
        def freeze(pkg,lot,cp,name):
            a=post('/audit-cases',{'product_id':pkg['product']['id'],'markets':[pkg['market']],'lot_ids':[lot['id']],'incident_id':cp['id'],'owner':'가상 감사 검토자'})
            f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'보류·격리·출고·회수 근거 동결'},'freeze-'+tag+'-'+name)
            r=c.get('/ivd/audit-packages/'+f['id']+'/zip');r.raise_for_status();raw=r.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for src,suffix in [('trace.json','.json'),('summary.md','.md'),('manifest.json','-manifest.json')]:(out/(name+suffix)).write_bytes(z.read(src))
            return f,raw
        c.post('/ivd/sample').raise_for_status()
        hp,hl,he,hr,_=setup('HIV','EU','HOLD-HIV-'+tag,100)
        sa=ship(hr,40,'거래처 A','A');sb=ship(hr,35,'거래처 B','B');cp=pms.complaint(c,hp,hl['number']);hh=hold(hp,hl,cp,'hiv-'+tag)
        blocked=ship(hr,1,'거래처 C','blocked',409);assert hh['id'] in blocked['hold_ids']
        hh=isolate(hh,he,25);assert hh['inventory']['book_total']==25 and hh['inventory']['quarantine_total']==25
        hh=post('/quality-holds/'+hh['id']+'/recall-review',{'reason':'보류 전 A40/B35 기출고 회수 검토 의뢰'})
        pv=get('/recalls/'+hh['recall_id']+'/target-preview');rr=post('/recalls/'+hh['recall_id']+'/confirm-targets',{'expected_fingerprint':pv['fingerprint'],'reason':'실제 유효 출고량75 확인'});assert rr['totals']['target']==75
        frozen,raw=freeze(hp,hl,cp,'hiv-isolated25-shipped75');old_count=hh['inventory']['positions'][0]['count_id'];hh=isolate(hh,he,25,old_count)
        assert c.get('/ivd/audit-packages/'+frozen['id']+'/zip').content==raw
        result['hiv']={'lot_id':hl['id'],'request_id':hr['id'],'hold_id':hh['id'],'receipt':100,'shipped_by_customer':hh['applied']['shipped']['customers'],'shipped_total':75,'book_quantity':25,'quarantine_quantity':25,'blocked_hold_ids':blocked['hold_ids'],'recall_id':rr['id'],'recall_target':rr['totals']['target'],'package_id':frozen['id'],'previous_zip_preserved':True,'shipment_ids':[sa['shipment_id'],sb['shipment_id']]}
        kp,kl,ke,kr,_=setup('COVID','KR','HOLD-COVID-'+tag,20);ep,el,ee,er,_=setup('COVID','EU',kl['number'],20)
        kc=pms.complaint(c,kp,kl['number']);one=hold(kp,kl,kc,'kr-one-'+tag);two=hold(kp,kl,kc,'kr-two-'+tag)
        assert len(ship(kr,1,'국내 거래처','kr-blocked',409)['hold_ids'])==2
        ship(er,5,'EU 거래처','EU-ok');one=isolate(one,ke,20);post('/quality-holds/'+two['id']+'/confirm-isolation',{'reason':'같은 창고20 공유 격리 확인'})
        inv=get('/inventory/lots/'+kl['id']);assert inv['quarantine_total']==20
        release(one,ke);still=ship(kr,1,'국내 거래처','kr-still-blocked',409);assert still['hold_ids']==[two['id']]
        f1,raw1=freeze(kp,kl,kc,'covid-one-hold-remains');release(two,ke)
        ship(kr,1,'국내 거래처','kr-old-approval',409)
        verified=post('/shipping-requests/'+kr['id']+'/verify',{'reason':'두 보류 해제 후 문서·증빙 재검증'});approve(verified);ship(kr,5,'국내 거래처','kr-reviewed')
        f2,_=freeze(kp,kl,kc,'covid-released-reapproved');assert c.get('/ivd/audit-packages/'+f1['id']+'/zip').content==raw1
        result['covid']={'same_lot_number':kl['number'],'kr_lot_id':kl['id'],'eu_lot_id':el['id'],'kr_request_id':kr['id'],'eu_request_id':er['id'],'hold_ids':[one['id'],two['id']],'shared_quarantine_quantity':20,'remaining_hold_blocked':still['hold_ids'],'kr_final_inventory':get('/inventory/lots/'+kl['id']),'eu_final_inventory':get('/inventory/lots/'+el['id']),'post_release_document_reverification':True,'old_zip_preserved':True,'packages':[f1['id'],f2['id']]}
    (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'watermark':result['watermark'],'hiv':result['hiv'],'covid':{'shared_quarantine':20,'kr_stock':result['covid']['kr_final_inventory']['book_total'],'eu_stock':result['covid']['eu_final_inventory']['book_total'],'reverification':True}},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
