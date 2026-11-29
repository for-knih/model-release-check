import React,{useState} from 'react';
let accessToken='';
const originalFetch=window.fetch.bind(window);
window.fetch=(input:RequestInfo|URL,init?:RequestInit)=>{
 const url=typeof input==='string'?input:input instanceof URL?input.href:input.url;
 if(url.startsWith('http://localhost:8000/ivd')||url.startsWith('http://localhost:8000/security')){
  const headers=new Headers(init?.headers??(input instanceof Request?input.headers:undefined));
  if(accessToken)headers.set('Authorization','Bearer '+accessToken);
  return originalFetch(input,{...init,headers});
 }
 return originalFetch(input,init);
};
document.addEventListener('click',async event=>{
 const anchor=(event.target as HTMLElement).closest('a');
 if(!anchor||!anchor.href.startsWith('http://localhost:8000/ivd'))return;
 event.preventDefault();
 const response=await fetch(anchor.href);
 if(!response.ok){alert('다운로드 권한 또는 자료 상태를 확인하세요. '+response.status);return;}
 const url=URL.createObjectURL(await response.blob());const a=document.createElement('a');a.href=url;a.download=anchor.download||'review-export';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
});
export function SecurityGate({children}:{children:React.ReactNode}){
 const [input,setInput]=useState(''),[me,setMe]=useState<any>(null),[error,setError]=useState('');
 if(!me)return <main><section className="panel"><h1>PMS·RA 보안 작업함</h1><p>가상 제품 · 검토용 예시. 로컬 합성 계정 전용이며 실제 인증 공급자·MFA는 미연동입니다.</p><label>접근 토큰<input type="password" value={input} autoComplete="off" onChange={e=>setInput(e.target.value)}/></label><button onClick={async()=>{accessToken=input;try{const r=await fetch('http://localhost:8000/security/me');if(!r.ok)throw Error('인증 실패');setMe(await r.json());setInput('');setError('')}catch(e){accessToken='';setError(String(e))}}}>접속</button>{error&&<p role="alert">{error}</p>}</section></main>;
 return <><aside className="panel">사용자 {me.id} · 역할 {me.roles.join(', ')} · 범위 {me.grants.map((g:any)=>g.product_id+'/'+g.market).join(', ')}<button onClick={()=>{accessToken='';location.reload()}}>로그아웃</button></aside>{children}</>;
}
