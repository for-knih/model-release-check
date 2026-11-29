"""Frozen audit packages. No external file reads, network calls, or ZIP extraction."""
import hashlib
import io
import json
import zipfile
import re
import zlib
from pathlib import PurePosixPath

MAX_BYTES=20*1024*1024

def encoded(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2).encode('utf-8')

def bundle(snapshot):
    files={'trace.json':encoded(snapshot)}
    lines=['# IVD 감사 증빙 패키지',snapshot['watermark'],f"감사 {snapshot['audit_id']} / 패키지 v{snapshot['version']}",'','## 선택 범위',json.dumps(snapshot['scope'],ensure_ascii=False),'','## 미해결 항목']
    lines.extend('- '+json.dumps(x,ensure_ascii=False) for x in snapshot['unresolved'])
    lines+=['','## 확인된 기록','|종류|원본 ID|개정본|시장|','|---|---|---|---|']
    for n in snapshot['timeline']:
        lines.append('|'+ '|'.join(str(n.get(k,'')).replace('|','&#124;').replace('\n',' ') for k in ['kind','id','revision','market'])+'|')
    # Renderer version is frozen with the package; legacy ZIP bytes keep their original format.
    if snapshot.get('export_schema_version',1)>=2:
        def cell(v):return str(v if v is not None else '').replace('|','&#124;').replace('\n',' ')
        positions={}
        for n in snapshot['timeline']:
            if n['kind']!='disposition':continue
            d=n['record'];b=d['balance'];positions[b['position_id']]=b;a=d['approval'] or {}
            lines+=['','## 격리 재고 처분 '+d['id'],f"{d['kind_label']} / {d['state_label']} / 승인 요청 {d['quantity']} / 유효 실행 {d['executed_quantity']} / 미실행 승인 잔량 {d['remaining_approved_quantity']}",f"보류 {d['hold_id']} / CAPA {d['capa_id']} / QA {a.get('reviewer','미승인')} / 결정 {a.get('decided_at','')}",f"판단 근거: {cell(a.get('reason',d['spec']['reason']))}",f"승인 당시 증빙: {cell(', '.join(e['id']+' Rev.'+str(e['revision']) for e in a.get('evidence',[])))}",'','|실행 ID|원본 실행 ID|수량|유효|확인자|실행 일시|증빙 개정본|','|---|---|---|---|---|---|---|']
            for e in d['executions']:
                x=e['snapshot'];proof=', '.join(p['id']+' Rev.'+str(p['revision']) for p in x['evidence'])
                lines.append('|'+ '|'.join(cell(v) for v in [e['id'],e['previous_id'],e['quantity'],e['effective'],x['reviewer'],x['executed_at'],proof])+'|')
                if x.get('document_rework'):
                    w=x['document_rework'];lines.append(f"문서 교체: {cell(w['previous_application_id'])} → {cell(w['application']['id'])} / 문서 {cell(w['document']['id'])} Rev.{w['document']['revision']}")
            lines+=['','처분·취소·정정 이력:','```json',json.dumps(d['history'],ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```']
        if positions:
            lines+=['','## 잔여 격리·예약 대사','|위치 ID|현재 격리|미실행 예약|추가 처분 가능|문서 해제 검토 중|','|---|---|---|---|---|']
            for id,b in sorted(positions.items()):lines.append('|'+ '|'.join(cell(v) for v in [id,b['current_quarantine_quantity'],b['reserved_unexecuted_quantity'],b['additional_disposable_quantity'],b['awaiting_rework_release_quantity']])+'|')
    if snapshot.get('export_schema_version',1)>=3:
        for n in snapshot['timeline']:
            if n['kind'] not in ['storage_unit','partial_release']:continue
            r=n['record'];lines+=['','## '+('보관 단위 현재 재고' if n['kind']=='storage_unit' else 'QA 부분 해제·출고 추적')+' '+n['id'],'```json',json.dumps(r,ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```']
    lines+=['','## 모의 감사 답변·후속 담당자','```json',json.dumps(snapshot['audit_entries'],ensure_ascii=False,indent=2).replace('```','\\u0060\\u0060\\u0060'),'```','','## 사본 제한','증빙 JSON은 등록 메타데이터 사본이며 원본 시험자료가 아닙니다.']
    files['summary.md']='\n'.join(lines).encode('utf-8')
    for n in snapshot['timeline']:
        if n['kind'] in ['document','evidence']:
            files[f"copies/{n['kind']}-{hashlib.sha256(n['id'].encode()).hexdigest()[:24]}.json"]=encoded(n)
    unavailable=[{'id':n['id'],'reason':'원본 파일 미등록: 등록 메타데이터 사본만 제공'} for n in snapshot['timeline'] if n['kind']=='evidence']
    files['unavailable.json']=encoded(unavailable)
    manifest={'schema_version':1,'audit_id':snapshot['audit_id'],'package_id':snapshot['package_id'],'version':snapshot['version'],'files':[{'path':p,'sha256':hashlib.sha256(v).hexdigest(),'bytes':len(v)} for p,v in sorted(files.items())],'unavailable':unavailable,'note':'manifest 자체는 해시 목록에서 제외. 전자서명 아님. 원본성·규제 적합성 판단 아님.'}
    files['manifest.json']=encoded(manifest)
    stream=io.BytesIO()
    with zipfile.ZipFile(stream,'w',zipfile.ZIP_DEFLATED) as z:
        for path,value in sorted(files.items()):
            info=zipfile.ZipInfo(path,date_time=(2026,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,value)
    return stream.getvalue(),manifest

def verify(data,expected=None):
    checks=[]
    try:
        if len(data)>MAX_BYTES:raise ValueError('ZIP 크기 제한 초과')
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            infos=z.infolist();names=[i.filename for i in infos]
            if len(names)!=len(set(names)):raise ValueError('중복 ZIP 경로')
            if len(infos)>5000 or sum(i.file_size for i in infos)>MAX_BYTES:raise ValueError('압축 해제 크기 제한 초과')
            if any(PurePosixPath(p).is_absolute() or '..' in PurePosixPath(p).parts or '\\' in p or ':' in p for p in names):raise ValueError('안전하지 않은 ZIP 경로')
            if 'manifest.json' not in names:return {'label':'패키지 파일 일치 여부','matches':False,'files':[{'path':'manifest.json','status':'missing'}],'authenticated_against_saved_package':expected is not None}
            manifest=json.loads(z.read('manifest.json'))
            if not isinstance(manifest,dict) or manifest.get('schema_version')!=1:raise ValueError('지원하지 않는 매니페스트')
            if expected is not None and manifest!=expected:checks.append({'path':'manifest.json','status':'changed','reason':'저장된 동결 패키지 매니페스트와 다름'})
            rows=manifest['files']
            if not isinstance(rows,list) or any(not isinstance(r,dict) or not isinstance(r.get('path'),str) or not re.fullmatch(r'[0-9a-f]{64}',str(r.get('sha256',''))) or type(r.get('bytes')) is not int or not 0<=r['bytes']<=MAX_BYTES for r in rows):raise ValueError('매니페스트 파일 스키마 오류')
            paths=[r['path'] for r in rows]
            if any(PurePosixPath(p).is_absolute() or '..' in PurePosixPath(p).parts or '\\' in p or ':' in p for p in paths):raise ValueError('안전하지 않은 매니페스트 경로')
            if len(paths)!=len(set(paths)) or 'manifest.json' in paths:raise ValueError('매니페스트 경로 중복/자기 참조')
            for r in rows:
                p=r['path']
                if p not in names:checks.append({'path':p,'status':'missing'});continue
                value=z.read(p);ok=hashlib.sha256(value).hexdigest()==r['sha256'] and len(value)==r['bytes']
                checks.append({'path':p,'status':'matched' if ok else 'changed'})
            for p in sorted(set(names)-set(paths)-{'manifest.json'}):checks.append({'path':p,'status':'unexpected'})
            if not rows:raise ValueError('빈 파일 목록')
    except (ValueError,KeyError,TypeError,RuntimeError,zipfile.BadZipFile,UnicodeError,OSError,EOFError,zlib.error) as exc:
        checks.append({'path':'ZIP','status':'invalid','reason':str(exc)})
    return {'label':'패키지 파일 일치 여부','matches':bool(checks) and all(c['status']=='matched' for c in checks),'files':checks,'authenticated_against_saved_package':expected is not None}
