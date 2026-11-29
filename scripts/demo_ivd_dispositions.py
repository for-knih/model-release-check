"""Local synthetic QA disposition demo; no AI, logistics or authority transport."""
import io,json,os,zipfile
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import uuid4
import httpx
import demo_ivd_holds
import demo_ivd_pms as pms

def main():
    token=os.getenv('IVD_QA_DEMO_TOKEN')
    if not token:raise SystemExit('IVD_QA_DEMO_TOKEN에 서버 등록 QA 토큰을 지정하세요')
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-dispositions';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8]
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=90) as c:
        def get(path):
            r=c.get('/ivd'+path);r.raise_for_status();return r.json()
        def post(path,body=None,key=None,auth=False,code=None):
            r=c.post('/ivd'+path,json={'reviewer':'가상 실행 확인자',**(body or {})},headers={**({'Idempotency-Key':key} if key else {}),**({'Authorization':'Bearer '+token} if auth else {})})
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json().get('detail',r.json())
        source=root/'ivd-holds'/'demo.json'
        if not source.exists():demo_ivd_holds.main()
        data=json.loads(source.read_text(encoding='utf-8'));iv=get('/inventory/lots/'+data['hiv']['lot_id'])
        if iv['book_total']!=25:demo_ivd_holds.main();data=json.loads(source.read_text(encoding='utf-8'))
        h=get('/quality-holds/'+data['hiv']['hold_id']);pos=h['inventory']['positions'][0];proof=pos['confirmation']['evidence_ids'][0]
        cp=get('/complaints/'+h['source_id']);ca=pms.capa(c,cp)
        def request(h,e,qty,kind):
            pos=h['inventory']['positions'][0];d=post('/dispositions',{'position_id':pos['id'],'hold_id':h['id'],'product_id':h['product_id'],'lot_id':h['lot_id'],'market':h['market'],'quantity':qty,'kind':kind,'capa_id':ca['id'] if h['product_id']=='IVD-HIV-DEMO' else None,'reason':'가상 제품 · 검토용 예시 처분 요청','evidence_ids':[e],'requester':'가상 격리 담당자'},'request-'+uuid4().hex)
            return post('/dispositions/'+d['id']+'/submit',{'reason':'QA 검토 의뢰'})
        def approve(d):return post('/dispositions/'+d['id']+'/approve',{'reason':'격리·예약·근거 검토'},auth=True)
        execution_times={}
        def execute(d,e,qty,key,**extra):return post('/dispositions/'+d['id']+'/executions',{'quantity':qty,'executed_at':execution_times.setdefault(key,datetime.now(ZoneInfo('Asia/Seoul')).isoformat()),'evidence_ids':[e],'reason':'가상 실제 실행 증빙 확인',**extra},key)
        def freeze(h,name):
            a=post('/audit-cases',{'product_id':h['product_id'],'markets':[h['market']],'lot_ids':[h['lot_id']],'incident_id':h['source_id'],'owner':'가상 감사 담당자'})
            f=post('/audit-cases/'+a['id']+'/freeze',{'reason':'격리 처분 요청·승인·실행 및 잔량 동결'},'freeze-'+tag+'-'+name);r=c.get('/ivd/audit-packages/'+f['id']+'/zip');r.raise_for_status();raw=r.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                for src,suffix in [('trace.json','.json'),('summary.md','.md'),('manifest.json','-manifest.json')]:(out/(name+suffix)).write_bytes(z.read(src))
            return f,raw
        before,raw=freeze(h,'hiv-before25');d=request(h,proof,10,'destroy')
        post('/dispositions/'+d['id']+'/approve',{'reason':'이름만 QA로 위장'},code=403);d=approve(d);assert d['balance']['reserved_unexecuted_quantity']==10
        first=execute(d,proof,4,'hiv-part1-'+tag);assert execute(d,proof,4,'hiv-part1-'+tag)['execution_id']==first['execution_id'];done=execute(d,proof,6,'hiv-part2-'+tag)
        assert done['disposition']['balance']['current_quarantine_quantity']==15
        h=get('/quality-holds/'+h['id']);work=approve(request(h,proof,15,'document_rework'))
        items=get('/lots/'+h['lot_id']+'/document-applications')['items'];actual=next(x['actual'] for x in items if x['actual']);plan=get('/distribution-plans/'+actual['plan_id'])
        new=post('/document-applications',{'plan_id':plan['id'],'lot_id':h['lot_id'],'document_id':plan['document_id'],'previous_id':actual['id'],'work_date':datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat(),'evidence_ids':[proof],'reason':'가상 설명서 교체 작업 및 개정본 재확인'},'replace-'+tag)
        reworked=execute(work,proof,15,'rework-'+tag,document_id=plan['document_id'],application_id=new['id'])
        post('/quality-holds/'+h['id']+'/release-review',{'investigation_result':'설명서 교체 완료, QA 해제 판단 대기','difference_disposition':'폐기10/잔량15 대사 완료','evidence_ids':[proof],'reason':'가상 조사·교체 증빙 검토 요청'})
        blocked=post('/shipping-requests/'+data['hiv']['request_id']+'/record',{'quantity':1,'customer':'가상 거래처','slip_no':'DISP-BLOCK-'+tag,'line_no':'1','shipped_on':datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat(),'reason':'해제 승인 전 출고 시도'},'blocked-'+tag,code=409);assert h['id'] in blocked['hold_ids']
        recall=get('/recalls/'+h['recall_id']);assert recall['totals']['target']==75
        after,_=freeze(h,'hiv-destroy10-rework15');assert c.get('/ivd/audit-packages/'+before['id']+'/zip').content==raw
        krid=data['covid']['kr_lot_id'];inv=get('/inventory/lots/'+krid);e=inv['positions'][0]['confirmation']['evidence_ids'][0];pkg=pms.baseline(c,'COVID','KR');cc=pms.complaint(c,pkg,inv['lot_number'])
        kh=post('/quality-holds',{'product_id':inv['product_id'],'market':'KR','lot_id':krid,'source_kind':'complaint','source_id':cc['id'],'reason':'가상 외부 상자 로트 표기 조사','requester':'가상 요청자','evidence_ids':[e]},'covid-hold-'+tag);kh=post('/quality-holds/'+kh['id']+'/apply',{'reason':'가상 국내 보류 적용'})
        p=kh['inventory']['positions'][0];post('/inventory/positions/'+p['id']+'/quarantine-counts',{'physical_quantity':15,'quarantine_quantity':15,'previous_id':p['count_id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat(),'evidence_ids':[e],'reason':'가상 현재 재고15 격리 확인'});kh=post('/quality-holds/'+kh['id']+'/confirm-isolation',{'reason':'장부·실물15 확인'})
        ds=[request(kh,e,10,'destroy'),request(kh,e,10,'supplier_return')];barrier=Barrier(2)
        def concurrent(d):
            barrier.wait(timeout=10);return c.post('/ivd/dispositions/'+d['id']+'/approve',json={'reviewer':'가상 QA','reason':'동시 예약 초과 방지 검증'},headers={'Authorization':'Bearer '+token})
        with ThreadPoolExecutor(max_workers=2) as pool:responses=list(pool.map(concurrent,ds))
        assert sorted(r.status_code for r in responses)==[200,409],[r.text for r in responses]
        winner=next(r.json() for r in responses if r.status_code==200);assert winner['balance']['reserved_unexecuted_quantity']==10 and winner['balance']['additional_disposable_quantity']==5
        cancelled=post('/dispositions/'+winner['id']+'/cancel',{'reason':'실행 전 예약 취소로 가용 수량 복원'});assert cancelled['balance']['additional_disposable_quantity']==15
        cf,_=freeze(kh,'covid-concurrent-reservation-cancelled')
        result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0,'hiv':{'hold_id':h['id'],'position_id':pos['id'],'capa_id':ca['id'],'destroy_request_id':d['id'],'execution_ids':[first['execution_id'],done['execution_id']],'initial_quarantine':25,'destroyed':10,'final_quarantine':15,'rework_request_id':work['id'],'rework_execution_id':reworked['execution_id'],'document_revision':new['snapshot']['actual_document']['revision'],'application_id':new['id'],'release_pending_shipping_blocked':blocked['hold_ids'],'recall_target':75,'old_zip_preserved':True,'packages':[before['id'],after['id']]},'covid':{'hold_id':kh['id'],'position_id':p['id'],'concurrent_status_codes':sorted(r.status_code for r in responses),'reserved':10,'available_before_cancel':5,'available_after_cancel':15,'cancelled_request_id':winner['id'],'package_id':cf['id']}}
        (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
