"""Human decisions and synthetic clocks; records mock submissions, never sends them."""
import json,os
from pathlib import Path
from datetime import datetime,timedelta,timezone
from uuid import uuid4
from zoneinfo import ZoneInfo
import httpx

def main():
    root=Path(os.getenv('IVD_DEMO_REPORT_ROOT','reports'));out=root/'ivd-reporting';out.mkdir(parents=True,exist_ok=True);tag=uuid4().hex[:8]
    with httpx.Client(base_url=os.getenv('IVD_API_URL','http://127.0.0.1:8000'),timeout=45) as c:
        def get(path):
            r=c.get('/ivd'+path);r.raise_for_status();return r.json()
        def post(path,body=None,expected=200,headers=None):
            r=c.post('/ivd'+path,json={'reviewer':'가상 시장 보고 검토자',**(body or {})},headers=headers);assert r.status_code==expected,r.text;return r.json()
        source_path=root/'ivd-pms/demo.json';src=json.loads(source_path.read_text(encoding='utf-8')) if source_path.exists() else None
        if not src or c.get('/ivd/complaints/'+src['hiv']['complaint_id']).status_code!=200:
            import demo_ivd_pms;demo_ivd_pms.main();src=json.loads(source_path.read_text(encoding='utf-8'))
        configs=post('/reporting-config/sample');cfg={x['market']:x for x in configs};today=datetime.now(ZoneInfo('Asia/Seoul')).date().isoformat()
        anchor='2026-11-20T10:00:00+09:00'
        def create(cp,market,awareness):return post('/reporting-cases',{'source_kind':'complaint','source_id':cp['id'],'market':market,'owner':market+' 가상 담당자','received_on':cp['received_on'],'awareness_at':awareness},201)
        def decide(case,needed):return post(f"/reporting-cases/{case['id']}/decisions",{'decision':needed,'basis_id':cfg[case['market']]['basis']['id'],'clause_or_page':'가상 내부 검토 기준 §1 · 법정 보고 조항 아님','application_reason':'합성 제품·사건의 시장별 검토 흐름 시연','reason':'등록된 근거 개정본과 원본 사건을 검토','reviewed_on':today},201)
        def apply(case,rule=None,phase='initial',override=None):return post(f"/reporting-cases/{case['id']}/deadlines",{'rule_id':rule['id'] if rule else None,'phase':phase,'basis_override':override,'reason':'검토자가 기산 시각과 가상 내부 규칙을 확인한 새 기한 기록'},201)
        def export(report,name):
            for kind,ext in [('json','json'),('markdown','md')]:
                r=c.get(f"/ivd/internal-reports/{report['id']}/export",params={'format':kind});r.raise_for_status();(out/(name+'.'+ext)).write_bytes(r.content)
            return {'id':report['id'],'version':report['version']}
        h=get('/complaints/'+src['hiv']['complaint_id']);kr=create(h,'KR',anchor);eu=create(h,'EU',anchor)
        decide(kr,'not_required');decide(eu,'required');apply(kr,cfg['KR']['rule']);eu=apply(eu,cfg['EU']['rule']);eu_before=get('/reporting-cases/'+eu['id'])
        updated_rule={**cfg['KR']['rule']['definition'],'version':2,'period_days':5,'reviewer':'가상 규칙 개정 승인자','approval_reason':'가상 내부 5영업일 규칙으로 개정'}
        r2=post('/reporting-rules',updated_rule,201);decide(kr,'required');kr=apply(kr,r2)
        assert get('/reporting-cases/'+eu['id'])==eu_before
        hk=post(f"/reporting-cases/{kr['id']}/reports",{'phase':'initial','note':'국내 시장 독립 검토 예시'},201);he=post(f"/reporting-cases/{eu['id']}/reports",{'phase':'initial','note':'EU 시장 독립 검토 예시'},201)
        hkx=export(hk,'hiv-kr-internal');hex=export(he,'hiv-eu-internal')
        original=get('/complaints/'+src['covid']['complaint_id'])
        cp=post('/complaints',{'received_on':today,'product_id':original['product_id'],'market':'KR','lot_number':original['lot']['number'],'problem_type':'missing_lot_label','description':'가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락 / '+tag,'observed_facts':'합성 상자 사진에서 표기 확인 중','owner':'가상 조사 담당자','due_date':today,'synthetic':True},201)
        case=create(cp,'KR',None);unknown=apply(case);assert unknown['current_deadlines']['initial']['status']=='unconfirmed'
        unconfirmed=post(f"/reporting-cases/{case['id']}/reports",{'phase':'initial','note':'기산·규칙 미확정 단계'},201);ux=export(unconfirmed,'covid-unconfirmed')
        proof=c.post('/ivd/products/'+cp['product_id']+'/evidence',json={'key':'market-report-'+tag,'title':'가상 보고 검토·접수 증빙','summary':'가상 제품 · 검토용 예시. 실제 기관 제출 아님','citation':'가상://보고 검토 '+tag}).json()['id']
        post(f"/reporting-cases/{case['id']}/facts",{'awareness_at':anchor,'evidence_ids':[proof],'reason':'가상 조직 인지 기록 확인·근거 증빙 연결'})
        decide(case,'required');case=apply(case,cfg['KR']['rule']);initial_due=case['current_deadlines']['initial'];assert initial_due['due_at']=='2026-11-25T10:00:00+09:00'
        initial=post(f"/reporting-cases/{case['id']}/reports",{'phase':'initial','note':'초기 조사 진행 중임을 표시한 내부 초안'},201)
        post(f"/internal-reports/{initial['id']}/review",{'reason':'근거·가상 기한·확인 중 항목을 검토'})
        submitted_at=(datetime.now(timezone.utc)-timedelta(seconds=1)).isoformat();body={'submitted_at':submitted_at,'receipt_no':'MOCK-'+tag,'evidence_ids':[proof],'mock':True,'followup_required':True,'reason':'로컬 모의 제출 접수 기록. 외부 전송 없음'}
        submitted=post(f"/internal-reports/{initial['id']}/submissions",body,201,{'Idempotency-Key':'mock-'+tag});assert submitted['state']=='mock_submitted'
        assert post(f"/internal-reports/{initial['id']}/submissions",body,201,{'Idempotency-Key':'mock-'+tag})==submitted
        old=get('/internal-reports/'+initial['id']);ix=export(submitted,'covid-initial-mock')
        follow_rule={**cfg['KR']['rule']['definition'],'version':3,'anchor':'selected','period_days':4,'reviewer':'가상 후속 규칙 승인자','approval_reason':'가상 후속 보고는 모의 제출 기록 시각부터 4영업일'}
        r3=post('/reporting-rules',follow_rule,201);case=apply(case,r3,'followup',submitted_at)
        post(f"/complaints/{cp['id']}/investigation",{'observed_facts':'추가 합성 포장 원장 대조 완료','confirmed_cause':'합성 조사에서 외부 상자 표기 확인 누락을 확인','evidence_ids':[proof]})
        follow=post(f"/reporting-cases/{case['id']}/reports",{'phase':'followup','additional_facts':[{'text':'추가 합성 포장 원장을 확인했습니다.','evidence_ids':[proof]}],'action_updates':[{'text':'가상 포장 표기 확인 조치를 추가 검토했습니다.','evidence_ids':[proof]}],'note':'후속 초안 · 아직 제출하지 않음'},201)
        assert 'additional_facts' in follow['snapshot']['comparison']['changed_sections'];assert get('/internal-reports/'+initial['id'])==old
        fx=export(follow,'covid-followup-draft')
        job={'as_of':'2026-11-26T10:00:00+09:00','simulation':True};first=post('/reporting-alert-jobs',job);second=post('/reporting-alert-jobs',job);assert second['created_count']==0
        result={'watermark':'가상 제품 · 검토용 예시','hiv':{'kr_case_id':kr['id'],'eu_case_id':eu['id'],'eu_unchanged_after_kr_revision':True,'kr_due':kr['current_deadlines']['initial']['due_at'],'eu_due':eu_before['current_deadlines']['initial']['due_at'],'kr_report':hkx,'eu_report':hex},'covid':{'case_id':case['id'],'complaint_id':cp['id'],'unknown_deadline_recorded':True,'initial_due':initial_due['due_at'],'initial_calendar_version':initial_due['rule']['calendar']['definition']['version'],'followup_due':case['current_deadlines']['followup']['due_at'],'initial_mock_submission_preserved':True,'submission_retry_same_record':True,'unconfirmed_report':ux,'initial_report':ix,'followup_report':fx,'changed_sections':follow['snapshot']['comparison']['changed_sections']},'notifications':{'first_created':first['created_count'],'second_created':second['created_count'],'second_reused':second['reused_count']},'external_transmissions':0}
        (out/'demo.json').write_bytes(json.dumps(result,ensure_ascii=False,indent=2).encode('utf-8'));print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
