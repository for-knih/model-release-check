"""Construct a synthetic 0025 database with real rule snapshots and explicit legacy gaps."""
import json,hashlib,copy
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4
from sqlalchemy import create_engine,update
from sqlalchemy.orm import sessionmaker
from alembic import command
from alembic.config import Config
from backend import ivd,qms_software as qms,ivd_reporting as reporting,security
from backend.ivd_models import Product,ProductRevision,Evidence
from backend.ivd_pms_models import Complaint
from backend.ivd_reporting_models import ReportingBasis,HolidayCalendar,ReportingRule,ReportingCase,ReportingDecision,ReportingDeadline

def initialize(path,revision='0025'):
 cfg=Config('alembic.ini');engine=create_engine('sqlite:///'+Path(path).resolve().as_posix())
 with engine.begin() as c:cfg.attributes['connection']=c;command.upgrade(cfg,revision)
 engine.dispose()
def legacy_database(path):
    initialize(path);engine=create_engine('sqlite:///'+Path(path).resolve().as_posix());uid=lambda:str(uuid4());pid='IVD-HIV-DEMO';market='KR';stamp=ivd.now();bid=uid();calid=uid();eid=uid();baseid=uid();candidateid=uid();cid=uid();family=cid;settingid=uid()
    b={'definition':{'code':'MIGRATION-BASIS','version':1,'market':market,'fictional':True,'source_id':'KR-MFDS','clause_or_page':'가상 내부 검증 §1','application_reason':'가상 제품 · 내부 검증 예시','reviewer':'legacy-qa'},'label':'가상 내부 근거'}
    calendar={'definition':{'code':'MIGRATION-HOLIDAY','version':1,'market':market,'timezone':'Asia/Seoul','coverage_from':'2020-01-01','coverage_until':'2035-12-31','holidays':['2026-11-30'],'fictional':True,'reason':'가상 월요일 휴일'}}
    def rule(id,version,start,days):return {'id':id,'code':'MIGRATION-RULE','version':version,'market':market,'basis_id':bid,'calendar_id':calid,'snapshot':{'definition':{'code':'MIGRATION-RULE','version':version,'market':market,'effective_from':start,'effective_until':'2035-12-31','anchor':'awareness','period_days':days,'day_kind':'business','timezone':'Asia/Seoul','fictional':True,'reviewer':'legacy-qa','approval_reason':'가상 내부 규칙'},'basis':{'id':bid,**b},'calendar':{'id':calid,**calendar},'label':'가상 내부 규칙'}}
    base=rule(baseid,1,'2020-01-01',1);candidate=rule(candidateid,2,'2026-11-24',2);reqs=[];preserved=[];case_ids={};deadline_ids={};decision_ids={}
    with engine.begin() as c:
        c.execute(Product.__table__.insert(),{'id':pid,'name':'HIV 가상 전환 검증 제품','metadata_json':{'origin':'synthetic migration fixture'},'fictional':True,'current_revision':1});c.execute(ProductRevision.__table__.insert(),{'id':uid(),'product_id':pid,'revision':1,'data':{'name':'HIV 가상 제품','fictional':True},'created_at':stamp})
        c.execute(Evidence.__table__.insert(),{'id':eid,'product_id':pid,'evidence_key':'legacy-calc-proof','revision':1,'title':'가상 산정 증빙','summary':'가상 제품 · 내부 검증 예시','citation':'synthetic://calculation','previous_id':None});c.execute(ReportingBasis.__table__.insert(),{'id':bid,'code':'MIGRATION-BASIS','version':1,'market':market,'snapshot':b});c.execute(HolidayCalendar.__table__.insert(),{'id':calid,'code':'MIGRATION-HOLIDAY','version':1,'market':market,'snapshot':calendar});c.execute(ReportingRule.__table__.insert(),[base,candidate])
        for name in ('known','unconfirmed','unknown','candidate'):
            cp=uid();case_id=uid();deadline_id=uid();case_ids[name]=case_id;deadline_ids[name]=deadline_id;aware=None if name=='unconfirmed' else '2026-11-24T10:00:00+09:00' if name=='candidate' else '2026-11-23T10:00:00+09:00';received='2026-11-24' if name=='candidate' else '2026-11-23';selected=candidate if name=='candidate' else base
            c.execute(Complaint.__table__.insert(),{'id':cp,'received_on':received,'product_id':pid,'market':market,'claimed_lot':None,'lot_id':None,'problem_type':'outdated_ifu','description':'가상 제품 · 과거 보고 자료 '+name,'evidence_ids':[],'owner':'legacy-owner','due_date':'2026-12-30','status':'needs_confirmation','observed_facts':'합성 이관 자료','hypothesis':None,'confirmed_cause':None,'reporting_review':None,'duplicate_of':None,'synthetic':True,'created_at':stamp})
            case={'id':case_id,'product_id':pid,'source_kind':'complaint','source_id':cp,'source_snapshot':{'id':cp,'product_id':pid,'market':market,'synthetic':True},'market':market,'owner':'legacy-owner','received_on':received,'awareness_at':aware,'decision':'needs_review' if name=='unknown' else 'required','evidence_ids':[eid] if name in ('known','unconfirmed') else [],'followup_pending':False,'epoch':0,'created_at':stamp};c.execute(ReportingCase.__table__.insert(),case)
            calc=reporting.calculate_deadline(SimpleNamespace(**case),SimpleNamespace(id=selected['id'],snapshot=selected['snapshot']),None)
            if name=='unknown':calc={**calc,'rule':None,'status':'confirmed','label':'기존 확정 값 · 규칙 자료 미확인','missing':[],'due_at':'2026-11-24T10:00:00+09:00','due_at_utc':'2026-11-24T01:00:00+00:00'}
            else:
                dec=uid();decision_ids[name]=dec;c.execute(ReportingDecision.__table__.insert(),{'id':dec,'case_id':case_id,'version':1,'basis_id':bid,'snapshot':{'decision':'required','reviewer':'legacy-qa','reason':'합성 기존 검토 기록','basis':{'id':bid,**b},'evidence_ids':[eid]}});calc['calculation_decision_id']=dec
            if name in ('known','unconfirmed'):calc['calculation_evidence_refs']=[{'id':eid,'revision':1}]
            calc.update(reviewer='legacy-qa',approved_at=stamp,change_reason='합성 기존 산정 근거 보존');c.execute(ReportingDeadline.__table__.insert(),{'id':deadline_id,'case_id':case_id,'version':1,'phase':'initial','rule_id':None if name=='unknown' else selected['id'],'snapshot':calc})
            if name=='known':preserved.append({'case_id':case_id,'deadline_id':deadline_id,'deadline_version':1,'snapshot':copy.deepcopy(calc)})
        for req in qms.REQUIREMENTS:
            rid=uid();c.execute(qms.SWRequirement.__table__.insert(),{'id':rid,'product_id':pid,'market':market,'identifier':req['identifier'],'version':1,'snapshot':req});reqs.append({'id':rid,**req})
        config={'baseline':{'id':baseid,'code':base['code'],'version':1,'market':market,'snapshot':base['snapshot']},'candidate':{'id':candidateid,'code':candidate['code'],'version':2,'market':market,'snapshot':candidate['snapshot']},'effective_from':'2026-11-24'}
        request={'product_id':pid,'market':market,'baseline_rule_id':baseid,'candidate_rule_id':candidateid,'effective_from':'2026-11-24','feature':'reporting_initial_deadline','reason':'가상 기존 소프트웨어 검증 기록','requirement_ids':[r['identifier'] for r in qms.REQUIREMENTS],'preservation_case_ids':[case_ids['known']],'reviewer':'qms-author'}
        c.execute(qms.SWChange.__table__.insert(),{'id':cid,'product_id':pid,'market':market,'family_id':cid,'revision':1,'parent_id':None,'baseline_id':baseid,'candidate_id':candidateid,'effective_from':'2026-11-24','creator':'qms-author','snapshot':{'request':request,'requirements':reqs,'preservation_cases':preserved,'configuration':config,'watermark':qms.WATERMARK},'created_at':stamp});c.execute(qms.SWSetting.__table__.insert(),{'id':settingid,'product_id':pid,'market':market,'active_change_id':None,'epoch':0})
        for name,roles,scope in [('qms-author',['author','qa'],'KR'),('qms-qa',['qa'],'KR'),('qms-eu',['auditor'],'EU')]:c.execute(security.Account.__table__.insert(),{'id':name,'token_hash':hashlib.sha256(('synthetic-'+name).encode()).hexdigest(),'roles':roles,'grants':[{'product_id':pid,'market':scope}],'active':True})
    S=sessionmaker(engine,expire_on_commit=False)
    with S() as s:
        ch=s.get(qms.SWChange,cid);results=qms.execute_suite(s,ch,qms.CASE_IDS);assert all(r['passed'] for r in results);rid=uid();run=qms.SWRun(id=rid,change_id=cid,request_key='historical-source-run',request_hash='synthetic-fixture',snapshot={'change_id':cid,'configuration':config,'requirements':reqs,'results':results,'provenance':qms.provenance(),'executed_at':stamp,'executor_account':'qms-author','watermark':qms.WATERMARK},created_at=stamp);s.add(run);s.commit();g=qms.gate(s,ch,run);assert g['can_approve'];did=uid();decision=qms.SWDecision(id=did,change_id=cid,run_id=rid,request_key='historical-qa',request_hash='synthetic-fixture',snapshot={'choice':'approve','reviewer':'qms-qa','decided_at':stamp,'reason':'합성 이전 스키마의 QA 기록','gate':g,'change':qa_serial(ch),'run':qa_serial(run),'unresolved':[],'watermark':qms.WATERMARK});s.add(decision);s.commit();csetting=s.get(qms.SWSetting,settingid);s.add(qms.SWApplication(id=uid(),setting_id=settingid,change_id=cid,decision_id=did,request_key='historical-applied',request_hash='synthetic-fixture',snapshot={'configuration':config,'reviewer':'qms-qa','applied_at':stamp,'decision':qa_serial(decision),'reason':'합성 이전 적용 이력','watermark':qms.WATERMARK}));csetting.active_change_id=cid;csetting.epoch=1;s.commit()
    engine.dispose();return {'change_id':cid,'product_id':pid,'market':market,'case_ids':case_ids,'deadline_ids':deadline_ids,'decision_ids':decision_ids,'evidence_id':eid,'candidate_id':candidateid}
def qa_serial(obj):return {col.name:getattr(obj,col.name) for col in obj.__table__.columns}
