import {RehearsalWorkspace} from './RehearsalWorkspace';
import {MigrationValidationWorkspace} from './MigrationValidationWorkspace';
import {SoftwareValidationWorkspace} from './SoftwareValidationWorkspace';
import {EffectivenessWorkspace} from './EffectivenessWorkspace';
import {IncidentWorkspace} from './IncidentWorkspace';
import {ShadowWorkspace,AIVersionWorkspace} from './ShadowWorkspace';
import {QAFeedbackWorkspace} from './QAFeedbackWorkspace';
import {SecurityGate} from './SecurityGate';
import {ImpactReviewWorkspace} from './ImpactReviewWorkspace';
import {PartialReleaseWorkspace} from './PartialReleaseWorkspace';
import {DispositionWorkspace} from './DispositionWorkspace';
import {HoldWorkspace} from './HoldWorkspace';
import {ShippingWorkspace} from './ShippingWorkspace';
import {DistributionWorkspace} from './DistributionWorkspace';
import {AuditWorkspace} from './AuditWorkspace';
import React, {useState, useEffect} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
import {AnalysisPanel} from './AnalysisPanel';
import {TraceWorkspace} from './TraceWorkspace';
import {IVDWorkspace} from './IVDWorkspace';
import {IVDChangesWorkspace} from './IVDChangesWorkspace';
import {PMSWorkspace} from './PMSWorkspace';
import {RecallWorkspace} from './RecallWorkspace';
import {TrendsWorkspace} from './TrendsWorkspace';
import {MarketReportingWorkspace} from './MarketReportingWorkspace';
const API='http://localhost:8000';
type Row={case_id:string;text:string;expected_label:string;baseline:string;candidate:string};
type Metric={accuracy:number;macro_f1:number;classes:Record<string,{recall:number|null;support:number}>};
type Result={baseline:Metric;candidate:Metric;recommendation:string;reasons:string[];cases:Row[]};
type Run={id:string;status:string;error:string|null;snapshot:{dataset_id:string;mode:string;commit_sha:string;configuration_fingerprint:string;policy:{refund_min_recall:number;refund_max_drop:number}};result:Result|null};
type Review={id:number;reviewer:string;decision:string;reason:string;created_at:string};
async function api(path:string,init?:RequestInit){const r=await fetch(API+path,init);const data=await r.json();if(!r.ok)throw new Error(JSON.stringify(data.detail??data));return data;}
const pct=(n:number|null)=>n===null?'평가 불가':`${(n*100).toFixed(1)}%`;
function App(){
 const [mode,setMode]=useState('scenario'),[dataset,setDataset]=useState(''),[datasetName,setDatasetName]=useState('샘플 평가 세트 · 20건'),[min,setMin]=useState(.8),[drop,setDrop]=useState(.1);
 const [run,setRun]=useState<Run|null>(null),[error,setError]=useState(''),[busy,setBusy]=useState(false),[filter,setFilter]=useState('all'),[reviewer,setReviewer]=useState('데모 검토자'),[decision,setDecision]=useState('hold'),[reason,setReason]=useState(''),[reviews,setReviews]=useState<Review[]>([]);
 const [pending,setPending]=useState<{key:string;body:string}|null>(null);
 useEffect(()=>{const id=new URLSearchParams(window.location.search).get('run');if(id){api('/runs/'+encodeURIComponent(id)).then(setRun).catch(e=>setError(String(e)));api('/runs/'+encodeURIComponent(id)+'/reviews').then(setReviews).catch(e=>setError(String(e)))}},[]);
 useEffect(()=>{if(!run||!['queued','running'].includes(run.status))return;let stopped=false;const timer=setInterval(()=>{api(`/runs/${run.id}`).then(x=>{if(!stopped)setRun(x)}).catch(e=>setError(String(e)))},700);return()=>{stopped=true;clearInterval(timer)}},[run?.id,run?.status]);
 async function start(){setBusy(true);setError('');setReviews([]);try{let p=pending;if(!p){const id=dataset||(await api('/datasets/sample',{method:'POST'})).id;p={key:crypto.randomUUID(),body:JSON.stringify({dataset_id:id,mode,policy:{refund_min_recall:min,refund_max_drop:drop}})};}setPending(p);const x=await api('/runs',{method:'POST',headers:{'Content-Type':'application/json','Idempotency-Key':p.key},body:p.body});setRun(await api('/runs/'+x.run_id));setPending(null);setReason('')}catch(e){setError(String(e))}finally{setBusy(false)}}
 async function upload(file:File){setError('');try{const form=new FormData();form.append('file',file);const d=await api('/datasets',{method:'POST',body:form});setDataset(d.id);setDatasetName(`${file.name} · ${d.count}건`);setMode('local');setPending(null)}catch(e){setError(String(e))}}
 async function save(e:React.FormEvent){e.preventDefault();setError('');try{await api(`/runs/${run!.id}/reviews`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({reviewer,decision,reason})});setReviews(await api(`/runs/${run!.id}/reviews`))}catch(e){setError(String(e))}}
 const r=run?.result;const rows=r?.cases.filter(x=>filter==='all'||(filter==='regression'?x.baseline===x.expected_label&&x.candidate!==x.expected_label:x.baseline!==x.expected_label&&x.candidate===x.expected_label))??[];
 return <main><header><span className="mark">M / R</span><div><small>MODEL RELEASE CHECK · PORTFOLIO</small><h1>AI 모델 변경 검증 플랫폼</h1></div><span className="tag">한국어 문의 분류</span></header>
 <section className="intro"><small>RELEASE GATE / 01</small><h2>더 높은 정확도,<br/>배포해도 괜찮을까요?</h2><p>전체 지표와 환불 품질을 함께 비교하고, 실제 문의를 확인한 뒤 결정을 남기세요.</p></section>
 <TraceWorkspace onRun={(id)=>{api('/runs/'+id).then(setRun).catch(e=>setError(String(e)));setReviews([])}}/>
 <section className="panel"><h3>01 평가 설정</h3><div className="controls"><label>평가 방식<select value={mode} onChange={e=>{setMode(e.target.value);setPending(null)}}><option value="scenario">고정 예측 시나리오</option><option value="local">실제 로컬 모델 평가</option></select></label><label>환불 재현율 최소값<input type="number" min="0" max="1" step=".05" value={min} onChange={e=>{setMin(+e.target.value);setPending(null)}}/></label><label>환불 허용 하락폭<input type="number" min="0" max="1" step=".05" value={drop} onChange={e=>{setDrop(+e.target.value);setPending(null)}}/></label></div><p>{mode==='scenario'?'고정된 예측으로 품질 회귀를 재현합니다. 실제 모델 계산 결과가 아닙니다.':'키워드 기준 모델과 문자 n-gram TF-IDF + Logistic Regression을 실제 실행합니다.'}</p><div className="actions"><span>{datasetName}</span><label className="upload">CSV 등록<input type="file" accept=".csv" onChange={e=>e.target.files?.[0]&&upload(e.target.files[0])}/></label><button className="secondary" onClick={()=>{setDataset('');setDatasetName('샘플 평가 세트 · 20건');setPending(null)}}>샘플 선택</button><button disabled={busy||['queued','running'].includes(run?.status??'')} onClick={start}>{busy?'요청 중…':pending?'동일 요청 재시도':'평가 실행 →'}</button></div></section>
 {error&&<div role="alert" className="error">{error}</div>}
 {run&&<section className="panel"><h3>02 평가 진행 <span className="tag">{run.status}</span></h3><p>실행 ID: {run.id} · {run.snapshot.mode==='scenario'?'고정 예측 시나리오':'실제 로컬 모델 평가'}</p><p>queued → running → succeeded / failed</p><small>커밋: {run.snapshot.commit_sha} · 설정: {run.snapshot.configuration_fingerprint?.slice(0,16)}</small>{run.error&&<p className="error">{run.error}</p>}</section>}
 {r&&<><section className={'recommend '+r.recommendation}><small>SYSTEM RECOMMENDATION</small><h2>{r.recommendation==='hold'?'보류 권고':'승인 권고'}</h2>{r.reasons.length?r.reasons.map(x=><p key={x}>{x}</p>):<p>설정된 환불 품질 기준을 충족했습니다.</p>}<small>실행 기준: 환불 최소 {pct(run!.snapshot.policy.refund_min_recall)} · 허용 하락 {(run!.snapshot.policy.refund_max_drop*100).toFixed(1)}%p</small></section>
 <section className="panel"><h3>03 결과 비교</h3><table><thead><tr><th>지표</th><th>기준 모델</th><th>후보 모델</th></tr></thead><tbody>{(['accuracy','macro_f1'] as const).map(k=><tr key={k}><td>{k==='accuracy'?'전체 정확도':'Macro F1'}</td><td>{pct(r.baseline[k])}</td><td>{pct(r.candidate[k])}</td></tr>)}{Object.keys(r.baseline.classes).map(k=><tr key={k}><td>{k} 재현율 · 실제 {r.baseline.classes[k].support}건</td><td>{pct(r.baseline.classes[k].recall)}</td><td>{pct(r.candidate.classes[k].recall)}</td></tr>)}</tbody></table></section>
 <section className="panel"><div className="actions"><h3>04 사례별 원문 검토</h3><select aria-label="사례 필터" value={filter} onChange={e=>setFilter(e.target.value)}><option value="all">전체 사례</option><option value="regression">기준만 정답</option><option value="improvement">후보만 정답</option></select><span>{rows.length}건</span></div><div className="scroll"><table><thead><tr><th>ID / 문의 원문</th><th>기대</th><th>기준</th><th>후보</th></tr></thead><tbody>{rows.map(x=><tr key={x.case_id}><td><small>{x.case_id}</small><br/>{x.text}</td><td>{x.expected_label}</td><td className={x.baseline===x.expected_label?'correct':'wrong'}>{x.baseline}</td><td className={x.candidate===x.expected_label?'correct':'wrong'}>{x.candidate}</td></tr>)}</tbody></table></div></section>
 <section className="panel"><h3>05 검토자 최종 결정</h3><p>시스템 권고와 별도의 실행 단독 기록입니다. 릴리스 일반 승인은 위 릴리스 검토에서 제한 기준을 적용합니다.</p><form onSubmit={save}><div className="controls"><label>검토자<input required value={reviewer} onChange={e=>setReviewer(e.target.value)}/></label><label>최종 결정<select value={decision} onChange={e=>setDecision(e.target.value)}><option value="hold">보류</option><option value="approve">승인</option></select></label></div><label>검토 사유 {decision==='hold'&&'(필수)'}<textarea required={decision==='hold'} value={reason} onChange={e=>setReason(e.target.value)} placeholder="환불 재현율 하락과 기준만 정답인 원문을 확인한 사유를 입력하세요."/></label><button>결정 저장</button></form>{reviews.map(x=><div className="review" key={x.id}><strong>{x.decision==='hold'?'보류':'승인'} · {x.reviewer}</strong><p>{x.reason}</p><small>{x.created_at}</small></div>)}</section></>}
 {r&&run&&<AnalysisPanel key={run.id} runId={run.id} datasetId={run.snapshot.dataset_id} cases={r.cases} onDataset={(id,version)=>{setDataset(id);setDatasetName('새 평가 세트 · '+version.slice(0,12));setMode('local');setPending(null);window.scrollTo({top:0,behavior:'smooth'})}}/>}
 <footer>MODEL RELEASE CHECK · 합성 데이터 / 외부 API 없이 로컬 평가 가능</footer></main>
}
createRoot(document.getElementById('root')!).render(<SecurityGate>{new URLSearchParams(location.search).has('rehearsal')?<RehearsalWorkspace/>:new URLSearchParams(location.search).has('migration_validation')?<MigrationValidationWorkspace/>:new URLSearchParams(location.search).has('software_validation')?<SoftwareValidationWorkspace/>:new URLSearchParams(location.search).has('ai_effectiveness')?<EffectivenessWorkspace/>:new URLSearchParams(location.search).has('incidents')?<IncidentWorkspace/>:new URLSearchParams(location.search).has('shadow')?<ShadowWorkspace/>:new URLSearchParams(location.search).has('ai_versions')?<AIVersionWorkspace/>:new URLSearchParams(location.search).has('qa_feedback')?<QAFeedbackWorkspace/>:new URLSearchParams(location.search).has('impact_reviews')?<ImpactReviewWorkspace/>:new URLSearchParams(location.search).has('partial_releases')?<PartialReleaseWorkspace/>:new URLSearchParams(location.search).has('dispositions')?<DispositionWorkspace/>:new URLSearchParams(location.search).has('holds')?<HoldWorkspace/>:new URLSearchParams(location.search).has('shipping')?<ShippingWorkspace/>:new URLSearchParams(location.search).has('distribution')?<DistributionWorkspace/>:new URLSearchParams(location.search).has('audit')?<AuditWorkspace/>:new URLSearchParams(location.search).has('reporting')?<MarketReportingWorkspace/>:new URLSearchParams(location.search).has('trends')?<TrendsWorkspace/>:new URLSearchParams(location.search).has('recall')?<RecallWorkspace/>:new URLSearchParams(location.search).has('pms')?<PMSWorkspace/>:new URLSearchParams(location.search).has('ivd_changes')?<IVDChangesWorkspace/>:new URLSearchParams(location.search).has('ivd')?<IVDWorkspace/>:<App/>}</SecurityGate>);
