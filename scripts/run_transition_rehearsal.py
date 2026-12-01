"""Run a local rehearsal against the API; QA credentials/choice are explicit."""
import argparse,json,os,sys,urllib.request,urllib.error
from pathlib import Path

def request(url,token,body=None,key=None):
 headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'}
 if key:headers['Idempotency-Key']=key
 req=urllib.request.Request(url,data=json.dumps({'reviewer':'server-account',**body}).encode() if body is not None else None,headers=headers)
 try:
  with urllib.request.urlopen(req,timeout=300) as r:return json.loads(r.read())
 except urllib.error.HTTPError as exc:raise RuntimeError(str(exc.code)+' '+exc.read().decode()) from exc

def main(argv=None):
 p=argparse.ArgumentParser(description='합성 로컬 전환 리허설 CLI');p.add_argument('--api-url',default='http://127.0.0.1:8000/ivd');p.add_argument('--sandbox-id');p.add_argument('--candidate-version');p.add_argument('--parent-run-id');p.add_argument('--run-id');p.add_argument('--run-key');p.add_argument('--attempt-key',required=True);p.add_argument('--qa-key');p.add_argument('--qa-choice',choices=['approve','hold']);p.add_argument('--acknowledge-historical-unknowns',action='store_true');p.add_argument('--fault',choices=['none','missing_evidence','restored_evidence_api_outage'],default='none');p.add_argument('--reason',default='합성 로컬 전환 리허설과 업무 복구 검증');p.add_argument('--output-dir',type=Path,required=True);args=p.parse_args(argv)
 author=os.getenv('REHEARSAL_AUTHOR_TOKEN','');qa=os.getenv('REHEARSAL_QA_TOKEN','');base=args.api_url.rstrip('/')
 if not author:raise RuntimeError('REHEARSAL_AUTHOR_TOKEN 환경변수 필요')
 if args.qa_choice and not qa:raise RuntimeError('명시적 QA 결정을 위해 REHEARSAL_QA_TOKEN 필요')
 run_id=args.run_id
 if not run_id:
  if not args.sandbox_id or not args.candidate_version or not args.run_key:raise RuntimeError('새 리허설에는 sandbox-id, candidate-version, run-key 필요')
  run=request(base+'/rehearsals',author,{'sandbox_id':args.sandbox_id,'candidate_app_version':args.candidate_version,'parent_id':args.parent_run_id,'fault':args.fault,'reason':args.reason},args.run_key);run_id=run['id']
 attempt=request(base+'/rehearsals/'+run_id+'/attempts',author,{'reason':args.reason},args.attempt_key);attempt=request(base+'/rehearsal-attempts/'+attempt['id']+'/execute',author,{'reason':args.reason})
 if args.qa_choice:
  sql=next(x['snapshot'] for x in attempt['steps'] if x['name']=='sql_reconciliation');acks=[r['target_id'] for r in sql.get('comparison',{}).get('classifications',[]) if r['category']=='확인 필요'] if args.acknowledge_historical_unknowns else []
  request(base+'/rehearsal-attempts/'+attempt['id']+'/decisions',qa,{'choice':args.qa_choice,'acknowledged_ids':acks,'reason':args.reason},args.qa_key or args.attempt_key+'-qa');attempt=request(base+'/rehearsal-attempts/'+attempt['id'],author)
 args.output_dir.mkdir(parents=True,exist_ok=True);(args.output_dir/'rehearsal.json').write_text(json.dumps(attempt,ensure_ascii=False,indent=2),encoding='utf-8')
 req=urllib.request.Request(base+'/rehearsal-attempts/'+attempt['id']+'/export?format=markdown',headers={'Authorization':'Bearer '+author})
 with urllib.request.urlopen(req,timeout=60) as r:(args.output_dir/'rehearsal.md').write_bytes(r.read())
 summary={'run_id':run_id,'attempt_id':attempt['id'],'attempt_version':attempt['version'],'transition_status':attempt['transition_status'],'recovery_status':attempt['recovery_status'],'status':attempt['display_status'],'recovery_elapsed_seconds':attempt['snapshot'].get('local_recovery_elapsed_seconds'),'output_dir':str(args.output_dir.resolve()),'watermark':'합성 데이터 · 로컬 전환 리허설 측정값'};print(json.dumps(summary,ensure_ascii=False))
 return 1 if attempt['transition_status']=='failed' else 0 if attempt['state']=='approved' else 2
if __name__=='__main__':
 try:sys.exit(main())
 except Exception as exc:print(json.dumps({'error':str(exc)},ensure_ascii=False),file=sys.stderr);sys.exit(2)
