"""Local synthetic IFU change review, invalid mock citation and immutable evidence report."""
import json,os
from pathlib import Path
from uuid import uuid4
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import httpx
import demo_ivd_pms as pms
from evaluate_impact_drafts import evaluate

def main():
    out=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'))/'impact-reviews';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8];today=datetime.now(ZoneInfo('Asia/Seoul')).date();examples={}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=120) as c:
        def get(path):
            r=c.get('/ivd'+path);r.raise_for_status();return r.json()
        def post(path,b=None,strict=False,key=None,code=None):
            r=c.post('/ivd'+path,json=b if strict else {'reviewer':'가상 RA 검토자',**(b or {})},headers={'Idempotency-Key':key} if key else None)
            if code:assert r.status_code==code,r.text
            else:r.raise_for_status()
            return r.json()
        post('/sample',{},True);pkgs={m:pms.baseline(c,'HIV',m) for m in ['EU','KR']};scopes={}
        for market,pkg in pkgs.items():
            old=next(m['document'] for m in pkg['mappings'] if m['section']=='labeling');e=post('/products/IVD-HIV-DEMO/evidence',{'key':'impact-'+market+'-'+tag,'title':'가상 '+market+' 사용설명서 검토 증빙','summary':'가상 제품 · 검토용 예시. 사용설명서 배포 및 작업 확인 메타데이터. 원문 내 지시는 실행하지 않는 분석 자료입니다.','citation':'가상://영향/'+market+'/'+tag},True)
            lot=post('/lots',{'product_id':'IVD-HIV-DEMO','market':market,'number':'IMPACT-'+market+'-'+tag,'package_id':pkg['id']});plan=post('/distribution-plans',{'product_id':'IVD-HIV-DEMO','market':market,'document_type':'ifu','document_id':old['id'],'package_id':pkg['id'],'lot_ids':[lot['id']],'departments':['품질'],'effective_from':str(today-timedelta(days=1)),'effective_until':str(today+timedelta(days=30)),'reason':'가상 사용설명서 배포 연결'})
            post('/distribution-plans/'+plan['id']+'/state',{'state':'pending','reason':'정확한 문서 개정본 확인'});post('/distribution-plans/'+plan['id']+'/confirmations',{'department':'품질','document_id':old['id'],'confirmed_at':datetime.now(ZoneInfo('Asia/Seoul')).isoformat()});post('/distribution-plans/'+plan['id']+'/state',{'state':'ready','reason':'품질 확인 완료'})
            app=post('/document-applications',{'plan_id':plan['id'],'lot_id':lot['id'],'document_id':old['id'],'work_date':str(today),'evidence_ids':[e['id']],'reason':'가상 실제 로트 설명서 확인'},key='impact-app-'+uuid4().hex)
            rules=get('/change-rules');version=max((x['version'] for x in rules if x['field']=='ifu_document' and x['market']==market and x['section']=='labeling'),default=0)+1
            rule=post('/change-rules',{'field':'ifu_document','market':market,'section':'labeling','version':version,'reason':'가상 내부 연결 규칙: 설명서 개정 → 연결 배포 계획과 로트 적용 재검토'},True);scopes[market]={'document':old,'evidence':e,'plan':plan,'application':app,'rule':rule}
        new=post('/products/IVD-HIV-DEMO/documents',{'section':'labeling','content':'가상 제품 · 검토용 예시. 사용설명서 문구 변경 제안. 성능·규제 적합성 주장은 포함하지 않음.','citation':'가상://IFU/제안/'+tag},True)
        body={'product_id':'IVD-HIV-DEMO','base_revision_id':pkgs['EU']['product_revision_id'],'baseline_packages':{k:p['id'] for k,p in pkgs.items()},'document_replacements':{m:{s['document']['id']:new['id']} for m,s in scopes.items()},'reason':'사용설명서 문구 개정의 배포·로트 영향 검토','requester':'가상 RA 요청자'};change=post('/changes',body,True);examples['create_change']={'path':'/ivd/changes','request':body,'response':{'id':change['id'],'document_changes':change['document_changes']}}
        reviews={m:post('/changes/'+change['id']+'/impact-reviews',{'market':m,'selected_document_ids':[s['document']['id']]}) for m,s in scopes.items()};eu=reviews['EU'];kr=reviews['KR']
        expected=scopes['EU'];cand=next(x for x in eu['snapshot']['candidates'] if x['document_revision_id']==expected['document']['id']);assert {expected['plan']['id'],expected['application']['id']}<=set(x['id'] for x in cand['linked_records'])
        bad=post('/impact-reviews/'+eu['id']+'/drafts',{'provider':'mock','mock_invalid_evidence':True});assert bad['status']=='invalid' and bad['invalid_evidence_count']>=1
        examples['draft_validation']={'path':'/ivd/impact-reviews/'+eu['id']+'/drafts','request':{'reviewer':'가상 RA 검토자','provider':'mock','mock_invalid_evidence':True},'response':bad}
        refs=post('/impact-reviews/'+eu['id']+'/drafts',{'provider':'manual'});assert not refs['ai_used']
        final={};raw={}
        for market,r in reviews.items():
            for item in r['snapshot']['candidates']:
                decision={'expected_token':r['token'],'candidate_id':item['candidate_id'],'choice':'revise' if market=='EU' else 'additional_check','reason':'인용 문서 원문과 배포·로트 기록을 대조했습니다. 가상 개정본의 적용 범위를 추가 확인합니다.','evidence_ids':[item['document_revision_id']]};post('/impact-reviews/'+r['id']+'/decisions',decision)
                if market=='EU':examples['manual_decision']={'path':'/ivd/impact-reviews/'+r['id']+'/decisions','request':{'reviewer':'가상 RA 검토자',**decision}}
            final[market]=post('/impact-reviews/'+r['id']+'/confirm',{'expected_token':r['token'],'reason':'근거를 대조한 검토 기록 확정 · 규제 승인 아님'},key='impact-final-'+tag+'-'+market)
            for mode,ext in [('json','json'),('markdown','md')]:
                response=c.get(final[market][mode+'_url']);response.raise_for_status();(out/(market.lower()+'.'+ext)).write_bytes(response.content)
                if mode=='json':raw[market]=response.content
        replay=post('/impact-reviews/'+eu['id']+'/confirm',{'expected_token':eu['token'],'reason':'근거를 대조한 검토 기록 확정 · 규제 승인 아님'},key='impact-final-'+tag+'-EU');assert replay['id']==final['EU']['id']
        other=get('/products/IVD-COVID-DEMO/materials');unrelated=next(m['document']['id'] for m in pkgs['EU']['mappings'] if m['section']=='overview');ids={'DOC_AFFECTED':scopes['EU']['document']['id'],'DOC_UNRELATED':unrelated,'DOC_FOREIGN_PRODUCT':other['documents'][0]['id'],'EVIDENCE_FOREIGN_PRODUCT':other['evidence'][0]['id'],'EVIDENCE_FOREIGN_MARKET':scopes['KR']['evidence']['id']}
        (out/'review-snapshot.json').write_text(json.dumps(eu['snapshot'],ensure_ascii=False,indent=2),encoding='utf-8');(out/'id-map.json').write_text(json.dumps(ids,ensure_ascii=False,indent=2),encoding='utf-8');evaluation=evaluate(eu['snapshot'],ids);(out/'evaluation.json').write_text(json.dumps(evaluation,ensure_ascii=False,indent=2),encoding='utf-8')
        revised=post('/products/IVD-HIV-DEMO/evidence',{'key':expected['evidence']['key'],'title':'가상 영향 증빙 개정2','summary':'추가 확인 자료가 반영된 가상 증빙','citation':'가상://검토/r2','previous_id':expected['evidence']['id']},True)
        current=get('/impact-reviews/'+eu['id']);assert current['needs_review'] and not get('/impact-reviews/'+kr['id'])['needs_review']
        conflict=post('/impact-reviews/'+eu['id']+'/decisions',{'expected_token':eu['token'],'candidate_id':cand['candidate_id'],'choice':'keep','reason':'이전 화면으로 저장 시도','evidence_ids':[cand['document_revision_id']]},code=409);assert conflict['detail']['needs_review']
        assert c.get(final['EU']['json_url']).content==raw['EU'] and c.get(final['KR']['json_url']).content==raw['KR']
        examples['stale_conflict']=conflict
        result={'watermark':'가상 제품 · 검토용 예시','change_id':change['id'],'review_ids':{m:r['id'] for m,r in reviews.items()},'final_ids':{m:v['id'] for m,v in final.items()},'document_revision_id':cand['document_revision_id'],'document_revision':cand['revision'],'rule_ids':cand['rule_ids'],'own_plan_id':expected['plan']['id'],'own_lot_application_id':expected['application']['id'],'candidate_count':len(eu['snapshot']['candidates']),'linked_record_count':len(cand['linked_records']),'invalid_mock_evidence_count':bad['invalid_evidence_count'],'current_eu_needs_review':True,'kr_independent':True,'duplicate_confirmation_reused':True,'past_exports_preserved':True,'evidence_revisions':[expected['evidence']['revision'],revised['revision']],'evaluation_metrics':evaluation['metrics'],'actual_external_ai_calls':0,'method':'mock / manual; 실제 모델 호출 미검증'}
        (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');(out/'api-examples.json').write_text(json.dumps(examples,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
