"""Local mock audit: reuse PMS/reporting records, freeze and compare ZIP evidence."""
import io,json,os,zipfile
from datetime import date,timedelta
from pathlib import Path
from uuid import uuid4
import httpx

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-audit';out.mkdir(parents=True,exist_ok=True)
    source=root/'ivd-pms/demo.json'
    if not source.exists():
        import demo_ivd_pms;demo_ivd_pms.main()
    src=json.loads(source.read_text(encoding='utf-8'));tag=uuid4().hex[:8];today=date.today();result={'watermark':'가상 제품 · 검토용 예시','external_transmissions':0}
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=60) as c:
        def get(p):
            r=c.get('/ivd'+p);r.raise_for_status();return r.json()
        def post(p,v=None,key=None):
            payload=(v or {}) if '/products/' in p and p.endswith('/evidence') else {'reviewer':'가상 감사 검토자',**(v or {})}
            r=c.post('/ivd'+p,json=payload,headers={'Idempotency-Key':key} if key else None);r.raise_for_status();return r.json()
        def scope(cp,markets):return post('/audit-cases',{'product_id':cp['product_id'],'markets':markets,'incident_id':cp['id'],'owner':'가상 감사 담당자'})
        def freeze(a,name):
            key=name+'-'+tag;v={'reason':'가상 제품 · 검토용 예시 감사 자료와 미해결 항목 동결'};f=post('/audit-cases/'+a['id']+'/freeze',v,key);assert post('/audit-cases/'+a['id']+'/freeze',v,key)['id']==f['id']
            r=c.get('/ivd/audit-packages/'+f['id']+'/zip');r.raise_for_status();raw=r.content;(out/(name+'.zip')).write_bytes(raw)
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                (out/(name+'-manifest.json')).write_bytes(z.read('manifest.json'))
                (out/(name+'.md')).write_bytes(z.read('summary.md'))
                snap=json.loads(z.read('trace.json'));(out/(name+'.json')).write_text(json.dumps(snap,ensure_ascii=False,indent=2),encoding='utf-8')
            check=c.post('/ivd/audit-packages/'+f['id']+'/check',files={'file':('audit.zip',raw)}).json();assert check['matches'];return f,snap,raw
        hiv=get('/complaints/'+src['hiv']['complaint_id']);ha=scope(hiv,['EU'])
        hq=post('/audit-cases/'+ha['id']+'/questions',{'text':'이 로트에 어떤 설명서 개정본이 적용됐는가?','owner':'가상 문서 담당자','due_date':(today+timedelta(days=7)).isoformat()})
        live=get('/audit-cases/'+ha['id'])
        cited=[n['key'] for n in live['timeline'] if n['kind'] in ['lot','document','capa','change_market']]
        post('/audit-cases/'+ha['id']+'/answers',{'question_id':hq['id'],'text':'로트 원장에 고정된 당시 문서 패키지와 CAPA에 연결된 변경 후 최종 패키지를 함께 확인했습니다. 가상 제품 · 검토용 예시.','record_keys':cited})
        hf,hs,hr=freeze(ha,'hiv-eu-audit')
        kinds={n['kind'] for n in hs['timeline']};assert {'complaint','lot','document','capa','change','effectiveness'}<=kinds
        assert src['hiv']['change_id'] in {n['id'] for n in hs['timeline']}
        result['hiv']={'audit_id':ha['id'],'package_id':hf['id'],'linked_kinds':sorted(kinds),'old_lot_package_ids':[n['record']['package_id'] for n in hs['timeline'] if n['kind']=='lot'],'final_package_ids':[n['record']['final_package_id'] for n in hs['timeline'] if n['kind']=='change_market']}
        # Existing COVID complaint and its original lot, no synthetic event replacement.
        covid=get('/complaints/'+src['covid']['complaint_id']);cfg={x['market']:x for x in post('/reporting-config/sample')}
        rcases={}
        for market in ['KR','EU']:
            rc=post('/reporting-cases',{'source_kind':'complaint','source_id':covid['id'],'market':market,'owner':market+' 가상 담당자','received_on':covid['received_on']})
            post('/reporting-cases/'+rc['id']+'/decisions',{'decision':'required' if market=='KR' else 'not_required','basis_id':cfg[market]['basis']['id'],'clause_or_page':'가상 내부 기준 §감사','application_reason':'가상 사건 시장별 독립 검토','reason':'모의 감사 근거 검토','reviewed_on':today.isoformat()});rcases[market]=rc['id']
        ca=scope(covid,['KR','EU']);q=post('/audit-cases/'+ca['id']+'/questions',{'text':'어떤 근거로 회수 및 시장별 보고 여부를 결정했는가?','owner':'가상 규제 담당자','due_date':(today+timedelta(days=7)).isoformat()})
        # Existing completed package is preserved; create a descendant with new evidence revision.
        lot=covid['lot'];oldpkg=get('/packages/'+lot['package_id']);materials=get('/products/'+covid['product_id']+'/materials');original_evidence=oldpkg['evidence_list'][0];old=max((e for e in materials['evidence'] if e['key']==original_evidence['key']),key=lambda e:e['revision'])
        ev=post('/products/'+covid['product_id']+'/evidence',{'key':old['key'],'title':'가상 감사 보완 자료 '+tag,'summary':'가상 제품 · 검토용 예시. 시장별 보고·회수 검토 근거 메타데이터','citation':'가상://감사/'+tag,'previous_id':old['id']})
        # Revision route accepts an existing immutable evidence id as previous_id.
        work=post('/packages/'+oldpkg['id']+'/versions',{'evidence_replacements':{original_evidence['id']:ev['id']}})
        # If this evidence was not in this old package, map it to the selected section explicitly.
        mapping=next(m for m in work['mappings'] if m['section']=='labeling')
        # Mapping API uses requirement_key, available in package serializer as key.
        key=mapping.get('key') or mapping.get('requirement_key')
        r=c.patch('/ivd/packages/'+work['id']+'/requirements/'+key,json={'reviewer':'가상 감사 검토자','document_id':mapping['document']['id'],'evidence_ids':[ev['id']],'state':'reviewing','applicability':'applicable','rationale':'가상 보완 증빙 연결'});r.raise_for_status()
        req=post('/audit-cases/'+ca['id']+'/supplements',{'question_id':q['id'],'package_id':work['id'],'section':'labeling','reason':'시장별 보고 판단 근거 자료 보완','owner':'가상 규제 담당자','due_date':(today+timedelta(days=7)).isoformat()})
        before,bs,br=freeze(ca,'covid-before');assert any(u['id']==req['id'] for u in bs['unresolved'])
        post('/requests/'+req['id']+'/answer',{'answer':'등록된 시장별 판단과 합성 증빙 개정본 확인','evidence_ids':[ev['id']]});post('/requests/'+req['id']+'/start-review');post('/requests/'+req['id']+'/close',{'confirmed':True,'reason':'가상 보완 자료 재검토 완료'})
        post('/audit-cases/'+ca['id']+'/answers',{'question_id':q['id'],'text':'국내·EU의 독립 검토 기록과 보완 증빙 확인. 실제 법정 적합성 판단 아님.','record_keys':['market_reporting:'+x for x in rcases.values()]+['evidence:'+ev['id']]})
        after,ats,ar=freeze(ca,'covid-after');assert not any(u['id']==req['id'] for u in ats['unresolved'])
        assert c.get('/ivd/audit-packages/'+before['id']+'/zip').content==br
        diff=get('/audit-packages/'+before['id']+'/compare/'+after['id']);(out/'covid-diff.json').write_text(json.dumps(diff,ensure_ascii=False,indent=2),encoding='utf-8')
        market_exports={}
        for market in ['KR','EU']:
            a=scope(covid,[market]);f,snapshot,_=freeze(a,'covid-'+market.lower());market_exports[market]={'audit_id':a['id'],'package_id':f['id'],'reporting_case_id':rcases[market]};assert all(n['market']==market for n in snapshot['timeline'] if n['kind']=='market_reporting')
        result['covid']={'audit_id':ca['id'],'before_package_id':before['id'],'after_package_id':after['id'],'supplement_id':req['id'],'new_evidence_id':ev['id'],'old_package_preserved':get('/packages/'+oldpkg['id'])==oldpkg,'frozen_zip_preserved':True,'unresolved_before':len(bs['unresolved']),'unresolved_after':len(ats['unresolved']),'market_exports':market_exports}
    (out/'demo.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
