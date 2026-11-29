"""Real local HTTP recall demonstration with synthetic customer data only."""
import csv,io,json
from pathlib import Path
from uuid import uuid4
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import httpx
import os

def main():
    output=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-recall';output.mkdir(parents=True,exist_ok=True)
    today=datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat();tag=uuid4().hex[:8]
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=45) as c:
        def get(path):
            r=c.get(path);r.raise_for_status();return r.json()
        def post(path,body=None,code=200,headers=None):
            r=c.post('/ivd'+path,json={'reviewer':'가상 회수 검토자',**(body or {})},headers=headers);assert r.status_code==code,r.text;return r.json()
        source_path=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-pms'/'demo.json'
        source=json.loads(source_path.read_text(encoding='utf-8')) if source_path.exists() else None
        if not source or c.get('/ivd/complaints/'+source['hiv']['complaint_id']).status_code!=200:
            import demo_ivd_pms
            demo_ivd_pms.main();source=json.loads(source_path.read_text(encoding='utf-8'))
        def prepare(which,quantities):
            cp=get('/ivd/complaints/'+source[which]['complaint_id']);ca=cp['capas'][0];lot=cp['lot'];pid=cp['product_id']
            proof=c.post('/ivd/products/'+pid+'/evidence',json={'key':'recall-'+tag,'title':'가상 회수 증빙','summary':'가상 제품 · 검토용 예시. 실제 거래처·유통·회수 증빙 아님','citation':'가상://회수 원장 '+tag}).json()['id']
            out=io.StringIO();w=csv.writer(out);w.writerow(['product_id','lot_number','customer','market','shipped_on','quantity','slip_no','line_no'])
            for i,q in enumerate(quantities,1):w.writerow([pid,lot['number'],f'가상 {which} 거래처 {i}',cp['market'],today,q,which+'-'+tag,i])
            content=out.getvalue().encode('utf-8-sig');(output/(which+'-shipments.csv')).write_bytes(content)
            preview=c.post('/ivd/shipments/preview',files={'file':('shipments.csv',content)}).json();assert preview['can_import']
            def upload():return c.post('/ivd/shipments/import',files={'file':('shipments.csv',content)},data={'expected_hash':preview['file_hash'],'reviewer':'가상 출고 담당자'})
            first=upload();assert first.status_code==201,first.text
            duplicate=upload();assert duplicate.status_code==201 and duplicate.json()['created_count']==0
            recall=post('/recalls',{'product_id':pid,'complaint_id':cp['id'],'capa_id':ca['id'],'lot_ids':[lot['id']],'reason':'이전 설명서가 동봉된 로트' if which=='hiv' else '외부 상자 로트 표기 누락','contact':'가상 담당자 / demo@example.invalid / 000-0000','owner':'가상 회수 담당자'},201)
            p=get('/ivd/recalls/'+recall['id']+'/target-preview');d=post('/recalls/'+recall['id']+'/confirm-targets',{'expected_fingerprint':p['fingerprint'],'reason':'합성 출고 전표·로트·시장 확인'})
            # The CSV may contain prior demo shipments for the reused lot; choose this run's customers by tag-free name.
            return cp,ca,proof,d,first.json(),content
        def notify(d,p,e):return post(f"/recalls/{d['id']}/partners/{p['id']}/notification",{'revision_id':d['latest_revision_id'],'notified_on':today,'response_due':today,'owner':'가상 통보 담당자','evidence_ids':[e]})
        def reply(d,p,e,unresolved=None):return post(f"/recalls/{d['id']}/partners/{p['id']}/response",{'revision_id':d['latest_revision_id'],'responded_on':today,'content':'합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고','owner':'가상 거래처 담당자','evidence_ids':[e],'unresolved':unresolved or []})
        def receipt(d,a,e,physical,onsite=0,previous=None,key=None):return post('/recalls/'+d['id']+'/receipts',{'account_id':a['id'],'physical':physical,'onsite':onsite,'evidence_ids':[e],'reason':'합성 부분 회수·현장 처리 확인' if not previous else '원본 입고 수량 대조 정정','previous_id':previous},201,{'Idempotency-Key':key or uuid4().hex})
        def export(d,name):
            x=post('/recalls/'+d['id']+'/exports',{},201)
            for key,ext in [('json','json'),('markdown','md')]:
                r=c.get(x[key+'_url']);r.raise_for_status();(output/(name+'.'+ext)).write_text(r.text,encoding='utf-8')
            return x
        hcp,hca,e,h,_,_=prepare('hiv',[100,80,20]);hid=h['id'];baseline=h['revisions'][0]
        assert h['totals']['target']>=200
        p=h['partners'][0];notice=c.get(f"/ivd/recalls/{hid}/partners/{p['id']}/notice");notice.raise_for_status();(output/'hiv-notice-draft.md').write_text(notice.text,encoding='utf-8');assert '미기재' in notice.text
        assert all(p['notification'] is None for p in h['partners'])
        # Repeated runs reuse a lot: quantities are the current total per customer, not a hard-coded overwrite.
        accounts=sorted(h['accounts'],key=lambda a:a['customer'])
        a=accounts[0];x=receipt(h,a,e,40,key=tag+'-part1');assert receipt(h,a,e,40,key=tag+'-part1')['id']==x['id']
        original=receipt(h,a,e,35);receipt(h,a,e,30,previous=original['id']);receipt(h,a,e,0,20)
        for a2 in accounts[1:]:
            if a2['customer'].endswith('2'):receipt(h,a2,e,a2['target'])
            else:receipt(h,a2,e,0,a2['target'])
        for p in h['partners']:notify(h,p,e)
        h=get('/ivd/recalls/'+hid)
        for p in h['partners']:
            unresolved=[{'account_id':a['id'],'quantity':a['unresolved'],'reason':'가상 사용 완료분','evidence_ids':[e]} for a in h['accounts'] if a['customer']==p['customer'] and a['unresolved']]
            reply(h,p,e,unresolved)
        for a in h['accounts']:
            if a['unresolved']:post(f"/recalls/{hid}/accounts/{a['id']}/exception",{'quantity':a['unresolved'],'reason':'합성 사용 완료 증빙 검토에 따른 미회수 예외 결정','evidence_ids':[e]})
        h=post('/recalls/'+hid+'/start-closure-review');assert not h['blockers'],h['blockers']
        h=post('/recalls/'+hid+'/close',{'confirmed':True,'reason':'거래처 회신·처리 원장·미회수 예외 근거를 확인하여 내부 종결'})
        assert get('/ivd/capas/'+hca['id'])['evaluations']==hca['evaluations']
        assert h['revisions'][0]==baseline
        hx=export(h,'hiv-recall')
        cp,ca,e2,co,imported,_=prepare('covid',[60,40]);cid=co['id'];v1=co['revisions'][0]
        shipment=get('/ivd/shipments?product_id='+cp['product_id']);row=next(x for x in shipment if x['id']==imported['shipment_ids'][0])
        post('/shipments/'+row['id']+'/corrections',{'expected_version':row['revision'],'quantity':row['quantity']+20,'reason':'합성 전표 누락 수량 20개를 대조하여 정정'})
        change=get('/ivd/recalls/'+cid+'/target-preview');assert change['shipping_changed'] and sum(x['delta'] for x in change['changes'])==20
        co=post('/recalls/'+cid+'/confirm-targets',{'expected_fingerprint':change['fingerprint'],'reason':'정정된 거래처 출고 수량 +20개 확인'})
        assert co['revisions'][0]==v1 and co['latest_version']==2
        first=sorted(co['partners'],key=lambda x:x['customer'])[0];notify(co,first,e2);reply(co,first,e2)
        co=post('/recalls/'+cid+'/start-closure-review');blocked=post('/recalls/'+cid+'/close',{'confirmed':True,'reason':'제한 원인 확인'},409)
        assert any('미회신' in b['reason'] for b in blocked['detail']['blockers'])
        cx=export(co,'covid-recall')
        result={'watermark':'가상 제품 · 검토용 예시','hiv':{'id':hid,'complaint_id':hcp['id'],'capa_id':hca['id'],'totals':h['totals'],'status':h['status'],'export':hx,'capa_effectiveness_unchanged':True,'duplicate_csv_new_rows':0,'receipt_replay_same_id':True,'original_target_preserved':True},'covid':{'id':cid,'before':sum(t['target'] for t in v1['snapshot']['targets']),'after':co['totals']['target'],'delta':20,'versions':[r['version'] for r in co['revisions']],'blockers':co['blockers'],'closure_http':409,'export':cx}}
        (output/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
