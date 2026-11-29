"""Synthetic local HTTP trend/signals/report reproduction demonstration."""
import csv,io,json
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import uuid4
import httpx
import os

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-trends';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat()
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=45) as c:
        def send(method,path,body=None):
            r=c.request(method,'/ivd'+path,json=body);r.raise_for_status();return r.json()
        def post(path,body=None):return send('POST',path,body or {})
        def actor(path,body=None):return post(path,{'reviewer':'가상 품질 검토자',**(body or {})})
        def get(path):return send('GET',path)
        p=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'ivd-pms'/'demo.json';source=json.loads(p.read_text(encoding='utf-8')) if p.exists() else None
        if not source or c.get('/ivd/complaints/'+source['hiv']['complaint_id']).status_code!=200:
            import demo_ivd_pms;demo_ivd_pms.main();source=json.loads(p.read_text(encoding='utf-8'))
        def lot(cp,name):return actor('/lots',{'product_id':cp['product_id'],'market':cp['market'],'number':name+'-'+tag,'package_id':cp['lot']['package_id']})
        def complaint(cp,l):return actor('/complaints',{'received_on':today,'product_id':cp['product_id'],'market':cp['market'],'lot_number':l['number'] if l else None,'problem_type':cp['problem_type'],'description':'가상 제품 · 검토용 예시: '+('이전 설명서 동봉' if cp['problem_type']=='outdated_ifu' else '외부 상자 로트 표기 누락'),'observed_facts':'합성 사진 메타데이터','owner':'가상 품질 담당자','due_date':today,'synthetic':True})
        def shipping(cp,l,qty,name):
            text=io.StringIO();w=csv.writer(text);w.writerow(['product_id','lot_number','customer','market','shipped_on','quantity','slip_no','line_no']);w.writerow([cp['product_id'],l['number'],'가상 추세 거래처',cp['market'],today,qty,name+'-'+tag,1]);data=text.getvalue().encode('utf-8-sig')
            preview=c.post('/ivd/shipments/preview',files={'file':('shipping.csv',data)}).json();r=c.post('/ivd/shipments/import',files={'file':('shipping.csv',data)},data={'reviewer':'가상 출고 담당자','expected_hash':preview['file_hash']});r.raise_for_status();return r.json()['shipment_ids'][0]
        def query(cp,lots):return {'product_id':cp['product_id'],'market':cp['market'],'problem_type':cp['problem_type'],'lot_ids':[l['id'] for l in lots],'complaint_start':today,'complaint_end':today,'shipment_start':today,'shipment_end':today,'min_shipments':100,'min_incidents':1}
        def report(q,ids,name,reason):
            x=post('/trend-reports',{'query':q,'rule_ids':ids,'reviewer':'가상 보고서 검토자','reason':reason})
            for key,ext in [('json','json'),('markdown','md')]:
                r=c.get(x[key+'_url']);r.raise_for_status();(out/(name+'.'+ext)).write_bytes(r.content)
            return x
        sample=post('/trend-rules/sample');rule_ids=[r['id'] for r in sample]
        h=get('/complaints/'+source['hiv']['complaint_id']);l1=lot(h,'HIV-TREND-A');l2=lot(h,'HIV-TREND-B');cases=[]
        for l in [l1,l2]:
            shipping(h,l,500,l['number'])
            for _ in range(3):cases.append(complaint(h,l))
        dup=complaint(h,l1);actor('/complaints/'+dup['id']+'/duplicate',{'representative_id':cases[0]['id'],'reason':'같은 사진·같은 사건으로 검토 확정'})
        hq=query(h,[l1,l2]);det=post('/trends/detect',{'query':hq,'rule_ids':rule_ids});again=post('/trends/detect',{'query':hq,'rule_ids':rule_ids});assert {x['id'] for x in det['signals']}=={x['id'] for x in again['signals']}
        multi=next(x for x in det['signals'] if x['snapshot']['automatic_detection']['rule']['kind']=='multi_lot')
        actor('/quality-signals/'+multi['id']+'/reviews',{'status':'investigating','reason':'같은 유형이 두 로트에 반복되어 등록 근거 조사'})
        actor('/quality-signals/'+multi['id']+'/reviews',{'status':'action_linked','reason':'기존 설명서 개정 CAPA의 조사·효과성 자료로 연결','capa_id':h['capas'][0]['id']})
        hx=report(hq,rule_ids,'hiv-trend','두 로트 반복의 신호·CAPA 근거를 확인하여 기간 보고 확정')
        co=get('/complaints/'+source['covid']['complaint_id']);cl=lot(co,'COVID-TREND');a=complaint(co,cl);b=complaint(co,cl);unknown=complaint(co,None)
        actor('/complaints/'+b['id']+'/duplicate',{'representative_id':a['id'],'reason':'동일 상자의 중복 접수 확인'})
        cq=query(co,[cl]);old=post('/trends/aggregate',cq);assert old['incident_count']==1 and old['shipment_quantity'] is None and old['unconfirmed_lot_receipts']>=1
        custom=post('/trend-rules',{'code':'TREND-DEMO-'+tag.upper(),'version':1,'title':'가상 수량 정정 시연의 내부 비율 규칙','kind':'rate','threshold':0.5,'min_shipments':100,'min_incidents':1,'effective_from':'2000-01-01','effective_until':'2100-12-31'})
        cx=report(cq,[custom['id']],'covid-before','분모 누락과 중복·미확인 제외를 명시한 보류 보고 확정');frozen=c.get(cx['json_url']).json()
        ship=shipping(co,cl,500,'COVID-TREND-QTY');actor('/shipments/'+ship+'/corrections',{'expected_version':1,'quantity':1000,'reason':'합성 출고 원장 대조로 수량을 500에서 1,000으로 정정'})
        now=post('/trends/aggregate',cq);assert now['rate_per_1000']==1 and now['shipment_quantity']==1000
        assert c.get(cx['json_url']).json()==frozen
        latest=report(cq,[custom['id']],'covid-after','수량 정정 후 최신 집계를 별도 개정 보고로 확정')
        actor('/complaints/'+b['id']+'/duplicate-reset',{'reason':'추가 합성 조사에서 별도 사건으로 재분류'})
        reclassified=post('/trends/aggregate',cq);assert reclassified['rate_per_1000']==2 and c.get(latest['json_url']).json()['aggregation']['rate_per_1000']==1
        summary={'watermark':'가상 제품 · 검토용 예시','hiv':{'query':hq,'raw_receipts':det['aggregation']['raw_receipts'],'incidents':6,'quantity':1000,'rate':6,'repeat_lots':2,'signal_ids':[s['id'] for s in det['signals']],'capa_id':h['capas'][0]['id'],'report':hx,'same_signal_reused':True},'covid':{'query':cq,'before':{'rate':None,'quantity':None,'incidents':1},'after_correction':{'rate':1,'quantity':1000,'incidents':1},'after_reclassification':{'rate':2,'quantity':1000,'incidents':2},'unconfirmed_complaint_id':unknown['id'],'frozen_before':cx,'frozen_after':latest,'old_reports_preserved':True}}
        (out/'demo.json').write_bytes(json.dumps(summary,ensure_ascii=False,indent=2).encode('utf-8'));print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
