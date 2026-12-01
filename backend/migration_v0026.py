"""Frozen 0026 derivation: metadata only, never invokes a deadline calculator."""
import json
from uuid import uuid5,NAMESPACE_URL
from sqlalchemy import MetaData,Table,select

def as_json(v):return json.loads(v) if isinstance(v,str) else v

def derive(deadline,case,rules,bases,evidence):
    snap=as_json(deadline['snapshot']);archived=snap.get('rule');reason=[];rule_id=None;basis_id=None;refs=[]
    if not archived or not archived.get('id'):reason.append('과거 규칙 스냅샷 없음')
    else:
        row=rules.get(archived['id'])
        if not row:reason.append('보관된 규칙 ID가 등록 자료에 없음')
        elif row['market']!=case['market'] or (deadline['rule_id'] and deadline['rule_id']!=row['id']):reason.append('기존 FK·시장과 과거 규칙 스냅샷 불일치')
        elif {k:v for k,v in archived.items() if k!='id'}!=as_json(row['snapshot']):reason.append('과거 규칙 개정본의 스냅샷 불일치')
        else:
            rid=row['id'];basis=as_json(row['snapshot']).get('basis');b=bases.get(basis.get('id')) if basis else None
            if not b or b['market']!=case['market'] or {k:v for k,v in basis.items() if k!='id'}!=as_json(b['snapshot']):reason.append('과거 근거 문서 개정본 확인 불가')
            else:rule_id=rid;basis_id=b['id']
    for ref in snap.get('calculation_evidence_refs',[]):
        e=evidence.get(ref.get('id'))
        if not e or e['product_id']!=case['product_id'] or e['revision']!=ref.get('revision'):reason.append('산정 증빙 개정본 참조 확인 불가: '+str(ref.get('id')))
        else:refs.append({'id':e['id'],'revision':e['revision']})
    status='review_needed' if reason else 'linked'
    return {'id':str(uuid5(NAMESPACE_URL,'ivd.deadline-provenance:'+deadline['id'])),'deadline_id':deadline['id'],'case_id':case['id'],'product_id':case['product_id'],'market':case['market'],'rule_revision_id':rule_id,'basis_revision_id':basis_id,'evidence_revisions':refs,'review_status':status,'reason':'과거 산정 근거 확인 필요: '+'; '.join(reason) if reason else '기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치','source_revision':'0026'}

def backfill(connection):
    metadata=MetaData();names=['ivd_reporting_deadlines','ivd_reporting_cases','ivd_reporting_rules','ivd_reporting_bases','ivd_evidence','ivd_deadline_provenance'];tables={n:Table(n,metadata,autoload_with=connection) for n in names}
    def data(name):return {r['id']:dict(r) for r in connection.execute(select(tables[name])).mappings()}
    cases=data('ivd_reporting_cases');rules=data('ivd_reporting_rules');bases=data('ivd_reporting_bases');evidence=data('ivd_evidence');existing={r[0] for r in connection.execute(select(tables['ivd_deadline_provenance'].c.deadline_id))}
    for deadline in connection.execute(select(tables['ivd_reporting_deadlines'])).mappings():
        if deadline['id'] in existing:continue
        case=cases.get(deadline['case_id'])
        if case:connection.execute(tables['ivd_deadline_provenance'].insert().values(**derive(dict(deadline),case,rules,bases,evidence)))
