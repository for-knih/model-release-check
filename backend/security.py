"""Fail-closed local security boundary. No client-supplied actor is trusted."""
import os,json,hashlib,secrets,contextvars,time,threading
from datetime import datetime,timezone
from uuid import uuid4
from pathlib import Path
from fastapi import HTTPException,APIRouter,Request,UploadFile
from fastapi.responses import Response
from sqlalchemy import select,event,JSON,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,Session as ORMSession
from .db import Base,Session
principal=contextvars.ContextVar('security_principal',default=None)
required_business_role=contextvars.ContextVar('security_required_business_role',default=None)
approval_targets=contextvars.ContextVar('security_approval_targets',default=())
trace=contextvars.ContextVar('security_trace',default='background')
class Account(Base):
    __tablename__='security_accounts'
    id:Mapped[str]=mapped_column(primary_key=True)
    token_hash:Mapped[str]=mapped_column(unique=True)
    roles:Mapped[list]=mapped_column(JSON)
    grants:Mapped[list]=mapped_column(JSON)
    active:Mapped[bool]=mapped_column(default=True)
class SecurityEvent(Base):
    __tablename__='security_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    actor:Mapped[str]
    occurred_at:Mapped[str]
    action:Mapped[str]
    target:Mapped[str]
    outcome:Mapped[str]
    trace_id:Mapped[str]
    revision:Mapped[str|None]=mapped_column(nullable=True)
class Ownership(Base):
    __tablename__='security_ownership'
    target:Mapped[str]=mapped_column(primary_key=True)
    actor:Mapped[str]
class Attachment(Base):
    __tablename__='security_attachments'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    sha256:Mapped[str]
    status:Mapped[str]
    size:Mapped[int]
    media_type:Mapped[str]
class AIJob(Base):
    __tablename__='security_ai_jobs'
    id:Mapped[str]=mapped_column(primary_key=True)
    version_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_ai_versions.id'),nullable=True)
    settings_snapshot:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    account_id:Mapped[str]=mapped_column(ForeignKey('security_accounts.id'))
    review_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_reviews.id'))
    status:Mapped[str]
    result:Mapped[dict|None]=mapped_column(JSON,nullable=True)
def enabled():
    if os.getenv('SECURITY_MODE','enforce')=='legacy':
        if os.getenv('APP_ENV')!='test':raise HTTPException(503,'Legacy bypass is restricted to test processes')
        return False
    return True
def now():return datetime.now(timezone.utc).isoformat()
def audit(s,action,target,outcome='success',revision=None):
    p=principal.get();s.add(SecurityEvent(id=str(uuid4()),actor=p.id if p else 'anonymous',occurred_at=now(),action=action,target=str(target)[:300],outcome=outcome,trace_id=trace.get(),revision=str(revision) if revision is not None else None))
def audit_as(s,p,action,target,outcome='success'):
    pt=principal.set(p)
    try:audit(s,action,target,outcome)
    finally:principal.reset(pt)
def permission(p,role):
    if role not in p.roles:raise HTTPException(403,'Required role: '+role)
def scope(p,product,market=None):
    if not any(g['product_id']==product and (market is None or g['market']==market) for g in p.grants):raise HTTPException(404,'Resource not found')
def actor():
    p=principal.get()
    if p:return p.id
    return None
def check_data(p,data):
    if isinstance(data,dict):
        pid=data.get('product_id')
        if isinstance(data.get('id'),str) and data['id'].startswith('IVD-') and 'name' in data:scope(p,data['id'])
        if isinstance(pid,str):scope(p,pid,data.get('market') if data.get('market') in ('KR','EU') else None)
        markets=[]
        for key in ('markets','target_markets'):
            if isinstance(data.get(key),list):markets+=data[key]
        if isinstance(data.get('baseline_packages'),dict):markets+=list(data['baseline_packages'])
        if data.get('market') in ('KR','EU'):markets.append(data['market'])
        for market in markets:
            if market in ('KR','EU') and not any(g['market']==market for g in p.grants):raise HTTPException(404,'Resource not found')
        for v in data.values():check_data(p,v)
    elif isinstance(data,list):
        for v in data:check_data(p,v)
def object_scope(s,p,obj,seen=None):
    seen=seen or set();key=(type(obj),str(getattr(obj,'id','')))
    if key in seen:return
    seen.add(key)
    table=obj.__table__
    if table.name=='ivd_products':scope(p,obj.id)
    if hasattr(obj,'product_id'):scope(p,obj.product_id,getattr(obj,'market',None))
    elif getattr(obj,'market',None) in ('KR','EU') and not any(g['market']==obj.market for g in p.grants):raise HTTPException(404,'Resource not found')
    for col in table.columns:
        val=getattr(obj,col.name,None)
        if isinstance(val,(dict,list)):check_data(p,val)
        for fk in col.foreign_keys:
            target=next((m.class_ for m in Base.registry.mappers if m.local_table is fk.column.table),None)
            if target and val is not None:
                parent=s.get(target,val)
                if parent:object_scope(s,p,parent,seen)
                elif fk.column.table.name.startswith('ivd_') and not any(isinstance(x,target) and getattr(x,'id',None)==val for x in s.new):raise HTTPException(404,'Resource not found')
_lookup_cache=None
def resolve(s,p,value):
    # One parameterized table-name lookup, then the same scoped ORM/parent checks.
    # No record data or unscoped identifier is returned to the client.
    global _lookup_cache
    if not isinstance(value,str):return []
    from sqlalchemy import literal,bindparam,union_all,inspect
    # Business-only candidate schema can omit later control-plane tables.
    if 'security_available_tables' not in s.info:s.info['security_available_tables']=set(inspect(s.get_bind()).get_table_names())
    available=s.info['security_available_tables']
    models={m.local_table.name:m for m in Base.registry.mappers if m.local_table.name in available and m.local_table.name.startswith('ivd_') and len(m.primary_key)==1 and m.primary_key[0].type.python_type is str}
    signature=tuple(sorted(models))
    if _lookup_cache is None or _lookup_cache[0]!=signature:
        statement=union_all(*[select(literal(name)).select_from(m.local_table).where(m.primary_key[0]==bindparam('resource_id')) for name,m in sorted(models.items())])
        _lookup_cache=(signature,statement)
    found=[]
    for name in s.execute(_lookup_cache[1],{'resource_id':value}).scalars():
        obj=s.get(models[name].class_,value)
        if obj:object_scope(s,p,obj);found.append(obj)
    return found
@event.listens_for(ORMSession,'before_flush')
def transactional_audit(s,ctx,instances):
    p=principal.get()
    if not p:return
    business=[o for o in list(s.new)+list(s.dirty)+list(s.deleted) if o.__table__.name.startswith('ivd_')]
    if business:
        fresh=s.scalar(select(Account).where(Account.id==p.id).with_for_update().execution_options(populate_existing=True))
        if not fresh or not fresh.active:raise HTTPException(403,'Authorization revoked before commit')
        p=fresh
        if required_business_role.get():permission(p,required_business_role.get())
        if approval_targets.get():
            permission(p,'qa')
            for target in approval_targets.get():
                owner=s.get(Ownership,target)
                if owner and owner.actor==p.id:raise HTTPException(403,'Self approval is forbidden')
    for obj in list(s.dirty)+list(s.deleted):
        if isinstance(obj,SecurityEvent):raise HTTPException(403,'Audit events are append-only')
    for obj in list(s.new)+list(s.dirty)+list(s.deleted):
        if obj.__table__.name.startswith('ivd_') and s.is_modified(obj):
            object_scope(s,p,obj)
            audit(s,'business_write',obj.__table__.name+':'+str(getattr(obj,'id','')),revision=getattr(obj,'revision',getattr(obj,'version',None)))
            from .shadow import worker_context as shadow_worker_context
            if not shadow_worker_context.get() and obj in s.new and getattr(obj,'id',None) and not s.get(Ownership,str(obj.id)):
                s.add(Ownership(target=str(obj.id),actor=p.id))
_buckets={};_rate_lock=threading.Lock()
def rate(key,limit):
    with _rate_lock:
        bucket=int(time.time()//60);k=(key,bucket);_buckets[k]=_buckets.get(k,0)+1
        for old in list(_buckets):
            if old[1]<bucket-1:del _buckets[old]
        if _buckets[k]>limit:raise HTTPException(429,'Request limit exceeded')
def authenticate(s,header):
    if os.getenv('APP_ENV','local') not in ('local','test'):raise HTTPException(503,'Production identity provider is not configured')
    digest=hashlib.sha256(header.removeprefix('Bearer ').encode()).hexdigest()
    p=s.scalar(select(Account).where(Account.token_hash==digest,Account.active.is_(True))) if header.startswith('Bearer ') else None
    if not p:
        audit(s,'login_failure','authentication','denied');s.commit();raise HTTPException(401,'Authentication required')
    return p
APPROVAL_WORDS={'approve','confirm','finalize','complete','release','reapprove','close','freeze'}
def install(app):
    @app.middleware('http')
    async def security_request_trace(request,call_next):
        if not request.url.path.startswith('/security'):return await call_next(request)
        t=trace.set(str(uuid4()))
        try:
            response=await call_next(request);response.headers['X-Request-ID']=trace.get();return response
        finally:trace.reset(t)
    from fastapi.routing import APIRoute
    for route in app.routes:
        if not isinstance(route,APIRoute) or not route.path.startswith('/ivd'):continue
        original=route.app
        async def secured(scope_,receive,send,original=original,route=route):
            if not enabled():return await original(scope_,receive,send)
            request=Request(scope_,receive);t=trace.set(str(uuid4()));pt=None;at=approval_targets.set(());rt=required_business_role.set(None)
            try:
                with Session() as s:
                    try:p=authenticate(s,request.headers.get('authorization',''))
                    except HTTPException:
                        rate(('login',scope_.get('client',('unknown',))[0]),10);audit(s,'login_failure',route.path,'denied');s.commit();raise
                    pt=principal.set(p);rate((p.id,'requests'),120)
                    if 'export' in route.path or route.path.endswith('/zip'):rate((p.id,'exports'),10)
                    write=request.method not in ('GET','HEAD')
                    if write and not ({'author','qa'} & set(p.roles)) and not ('admin' in p.roles and (route.path.endswith('/sample') or route.path in ('/ivd/change-rules','/ivd/shipping-policies','/ivd/trend-rules'))):raise HTTPException(403,'Write permission required')
                    if not write and not ({'author','qa','auditor','admin'} & set(p.roles)):raise HTTPException(403,'Read permission required')
                    objects=[]
                    for v in scope_.get('path_params',{}).values():objects.extend(resolve(s,p,v))
                    for k,v in request.query_params.items():resolve(s,p,v)
                    if request.query_params.get('product_id'):scope(p,request.query_params['product_id'],request.query_params.get('market'))
                    if write:
                        if 'application/json' in request.headers.get('content-type',''):
                            body=await request.json()
                            if not isinstance(body,dict):raise HTTPException(422,'JSON object required')
                            check_data(p,body)
                            def refs(v):
                                if isinstance(v,dict):
                                    for x in v.values():refs(x)
                                elif isinstance(v,list):
                                    for x in v:refs(x)
                                elif isinstance(v,str):resolve(s,p,v)
                            refs(body)
                            for k in ('reviewer','requester','actor','requested_by','confirmed_by'):
                                if k in body:body[k]=p.id
                            raw=json.dumps(body).encode();sent=False
                            async def replacement():
                                nonlocal sent
                                if not sent:sent=True;return {'type':'http.request','body':raw,'more_body':False}
                                return {'type':'http.disconnect'}
                            receive=replacement
                        if set(route.path.split('/')) & APPROVAL_WORDS:
                            permission(p,'qa')
                            approval_targets.set(tuple(str(o.id) for o in objects if getattr(o,'id',None)))
                            owners=[s.get(Ownership,str(o.id)) for o in objects if getattr(o,'id',None)]
                            if not owners or not any(owners):raise HTTPException(409,'Request ownership must be established before approval')
                            if any(o and o.actor==p.id for o in owners):raise HTTPException(403,'Self approval is forbidden')
                        if route.path.endswith('/sample') or route.path=='/ivd/change-rules':permission(p,'admin')
                    action='approval' if set(route.path.split('/')) & APPROVAL_WORDS else 'ai_request' if ('drafts' in route.path or 'summary' in route.path) else 'download' if ('exports' in route.path or route.path.endswith('/zip')) else 'read' if not write else 'write_request'
                    audit(s,action,request.url.path,outcome='attempted',revision=','.join(str(getattr(o,'revision',getattr(o,'version',''))) for o in objects));s.commit()
                messages=[]
                async def capture(message):messages.append(message)
                await original(scope_,receive,capture)
                # Filter before returning any bytes: nested out-of-scope data fail closed.
                start=next(m for m in messages if m['type']=='http.response.start')
                headers=dict(start['headers']);raw=b''.join(m.get('body',b'') for m in messages if m['type']=='http.response.body')
                if b'application/json' in headers.get(b'content-type',b'') and start['status']<400:
                    data=json.loads(raw)
                    if isinstance(data,list):
                        safe=[]
                        for item in data:
                            try:
                                check_data(p,item)
                                if isinstance(item,dict) and isinstance(item.get('id'),str):
                                    with Session() as rs:resolve(rs,p,item['id'])
                                safe.append(item)
                            except HTTPException:pass
                        data=safe
                    else:
                        check_data(p,data)
                        if isinstance(data,dict) and isinstance(data.get('items'),list):
                            items=[]
                            with Session() as rs:
                                for item in data['items']:
                                    try:
                                        check_data(p,item)
                                        if isinstance(item,dict):resolve(rs,p,item.get('id'))
                                        items.append(item)
                                    except HTTPException:pass
                            data['items']=items
                    raw=json.dumps(data,ensure_ascii=False).encode();start['headers']=[(k,v) for k,v in start['headers'] if k!=b'content-length']+[(b'content-length',str(len(raw)).encode())]
                    messages=[start,{'type':'http.response.body','body':raw}]
                with Session() as log:
                    audit(log,'request_result',request.url.path,'success' if start['status']<400 else 'denied');log.commit()
                start['headers'].append((b'x-request-id',trace.get().encode()))
                for message in messages:await send(message)
            except HTTPException as e:
                with Session() as s:audit(s,'request',route.path,'denied');s.commit()
                response=Response(json.dumps({'detail':e.detail}),status_code=e.status_code,media_type='application/json');await response(scope_,receive,send)
            finally:
                if pt is not None:principal.reset(pt)
                required_business_role.reset(rt)
                approval_targets.reset(at)
                trace.reset(t)
        route.app=secured
router=APIRouter(prefix='/security',tags=['Security'])
@router.get('/me')
def me(request:Request):
    rate(('login',request.client.host if request.client else 'local'),10)
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));pt=principal.set(p)
        try:audit(s,'login_success',p.id);s.commit()
        finally:principal.reset(pt)
        return {'id':p.id,'roles':p.roles,'grants':p.grants}
@router.get('/events')
def events(request:Request):
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));permission(p,'admin')
        result=[]
        for e in s.scalars(select(SecurityEvent).order_by(SecurityEvent.occurred_at)):
            try:
                for component in e.target.replace(':','/').split('/'):resolve(s,p,component)
            except HTTPException:continue
            result.append({'id':e.id,'actor':e.actor,'action':e.action,'target':e.target,'revision':e.revision,'outcome':e.outcome,'trace_id':e.trace_id,'occurred_at':e.occurred_at})
        return result

# Private attachment store is never mounted with StaticFiles. Unavailable scanner fails closed.
@router.post('/attachments',status_code=201)
async def upload_attachment(request:Request,product_id:str,market:str,file:UploadFile):
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));permission(p,'author');scope(p,product_id,market);rate((p.id,'uploads'),10)
        content=await file.read(5_000_001)
        if not content or len(content)>5_000_000:raise HTTPException(413,'File must be 1 byte..5 MB')
        if file.content_type not in ('application/pdf','text/plain'):raise HTTPException(422,'Only PDF/text allowed')
        if file.content_type=='application/pdf' and not content.startswith(b'%PDF-'):raise HTTPException(422,'Invalid PDF signature')
        if file.content_type=='text/plain':
            try:content.decode('utf-8')
            except UnicodeDecodeError:raise HTTPException(422,'Invalid UTF-8 text')
        id=str(uuid4());root=Path(os.getenv('PRIVATE_STORAGE','private-storage'));root.mkdir(parents=True,exist_ok=True);(root/id).write_bytes(content)
        a=Attachment(id=id,product_id=product_id,market=market,sha256=hashlib.sha256(content).hexdigest(),status=scan_attachment(content),size=len(content),media_type=file.content_type);s.add(a)
        pt=principal.set(p)
        try:audit(s,'attachment_quarantined',id);s.commit()
        finally:principal.reset(pt)
        return {'id':id,'status':a.status,'reason':'Only clean attachments may be downloaded; unavailable scanner remains pending'}
@router.get('/attachments/{id}')
def download_attachment(id:str,request:Request):
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));a=s.get(Attachment,id)
        if not a:raise HTTPException(404,'Not found')
        scope(p,a.product_id,a.market)
        if a.status!='clean':
            audit_as(s,p,'attachment_download',id,'denied');s.commit();raise HTTPException(409,'Attachment awaits successful scanning')
        data=(Path(os.getenv('PRIVATE_STORAGE','private-storage'))/id).read_bytes()
        if hashlib.sha256(data).hexdigest()!=a.sha256:raise HTTPException(409,'Attachment integrity mismatch')
        pt=principal.set(p)
        try:audit(s,'attachment_download',id);s.commit()
        finally:principal.reset(pt)
        return Response(data,media_type=a.media_type)
@router.post('/impact-jobs',status_code=202)
def enqueue_job(body:dict,request:Request):
    from .ivd_impact_review_models import ImpactReview
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));permission(p,'author');r=s.get(ImpactReview,body.get('review_id'))
        if not r:raise HTTPException(404,'Not found')
        object_scope(s,p,r)
        from . import ai_versions,ivd_impact_reviews
        ivd_impact_reviews.guard(s)
        from . import rollout
        slot=rollout.slot_for(s,r.snapshot['product_id'],r.market)
        if slot and slot.plan_id:
            a=rollout.assign(s,p,r,body.get('request_id') or str(uuid4()),body.get('group_id'),body.get('assigned_reviewer_id'));s.commit();return {'id':a.job_id,'status':s.get(AIJob,a.job_id).status,'assignment_id':a.id}
        settings=ai_versions.pin_active(s,r.snapshot['product_id'],r.market)
        job=AIJob(id=str(uuid4()),account_id=p.id,review_id=r.id,version_id=settings.get('version_id'),settings_snapshot=settings,status='queued',result=None);s.add(job);s.flush()
        from . import shadow
        shadow.attach(s,p,job,r)
        audit_as(s,p,'ai_queued',job.id);s.commit();return {'id':job.id,'status':job.status}
def run_job(id):
    """Worker entry: reload account and source immediately before processing and saving."""
    from .ivd_impact_review_models import ImpactReview
    from .ivd_impact_reviews import generate_draft,DraftInput
    from . import shadow
    with Session() as s:
        from . import ivd_impact_reviews,rollout
        ivd_impact_reviews.guard(s)
        job=s.scalar(select(AIJob).where(AIJob.id==id).with_for_update())
        if not job or job.status!='queued':return
        from sqlalchemy import update
        if s.execute(update(AIJob).where(AIJob.id==id,AIJob.status=='queued').values(status='running')).rowcount!=1:s.rollback();return
        p=s.get(Account,job.account_id);audit_as(s,p,'ai_started',id);s.commit();r=s.get(ImpactReview,job.review_id)
        try:
            if not p.active:raise HTTPException(403,'Revoked')
            permission(p,'author');object_scope(s,p,r)
        except HTTPException:job.status='cancelled';job.result=None;audit_as(s,p,'ai_cancelled',id,'denied');s.commit();return
        pt=principal.set(p)
        try:result=generate_draft(r.id,DraftInput(provider='mock',reviewer=p.id),pinned_settings=job.settings_snapshot or {'mode':'legacy-unversioned','version_id':None},frozen_input=rollout.frozen_for_job(s,job.id) or shadow.frozen_for_job(s,job.id),office_job_id=job.id)
        except HTTPException:
            job.status='cancelled';job.result=None;audit(s,'ai_cancelled',id,'denied');s.commit();return
        finally:principal.reset(pt)
        s.refresh(p)
        try:
            if not p.active:raise HTTPException(403,'Revoked')
            object_scope(s,p,r)
        except HTTPException:job.status='cancelled';job.result=None;audit_as(s,p,'ai_cancelled',id,'denied');s.commit();return
        job.status='succeeded';job.result=result;audit_as(s,p,'ai_completed',id);s.commit()
@router.get('/impact-jobs/{id}')
def get_job(id:str,request:Request):
    from .ivd_impact_review_models import ImpactReview
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));job=s.get(AIJob,id)
        if not job or job.account_id!=p.id:raise HTTPException(404,'Not found')
        object_scope(s,p,s.get(ImpactReview,job.review_id));return {'id':id,'status':job.status,'result':job.result,'version_id':job.version_id,'settings_snapshot':job.settings_snapshot}

def recheck(review_id):
    p=principal.get()
    if not p:return
    from .ivd_impact_review_models import ImpactReview
    with Session() as s:
        fresh=s.get(Account,p.id)
        if not fresh or not fresh.active:raise HTTPException(403,'Authorization revoked')
        permission(fresh,'author');object_scope(s,fresh,s.get(ImpactReview,review_id))
@event.listens_for(ORMSession,'do_orm_execute')
def filter_reads(state):
    p=principal.get()
    if not p or not state.is_select:return
    from sqlalchemy import and_,or_,false
    from sqlalchemy.orm import with_loader_criteria
    for mapper in Base.registry.mappers:
        cls=mapper.class_;table=mapper.local_table
        if not table.name.startswith('ivd_'):continue
        if table.name=='ivd_products':condition=cls.id.in_([g['product_id'] for g in p.grants])
        elif 'product_id' in table.c:
            if 'market' in table.c:condition=or_(false(),*[and_(cls.product_id==g['product_id'],cls.market==g['market']) for g in p.grants])
            else:condition=cls.product_id.in_([g['product_id'] for g in p.grants])
        elif 'market' in table.c:condition=cls.market.in_([g['market'] for g in p.grants])
        else:continue
        state.statement=state.statement.options(with_loader_criteria(cls,condition,include_aliases=True))
@router.put('/accounts/{id}')
def update_account(id:str,body:dict,request:Request):
    allowed={'author','qa','auditor','admin'}
    with Session() as s:
        p=authenticate(s,request.headers.get('authorization',''));permission(p,'admin');a=s.get(Account,id)
        if not a:raise HTTPException(404,'Account not found')
        if set(body)-{'roles','grants','active'}:raise HTTPException(422,'Unsupported account fields')
        if 'roles' in body and (not isinstance(body['roles'],list) or not set(body['roles'])<=allowed):raise HTTPException(422,'Invalid roles')
        if 'grants' in body and (not isinstance(body['grants'],list) or any(set(g)!={'product_id','market'} or g['market'] not in ('KR','EU') for g in body['grants'])):raise HTTPException(422,'Explicit product/market assignments required')
        pt=principal.set(p)
        try:
            for k,v in body.items():setattr(a,k,v)
            audit(s,'permissions_changed',id);s.commit()
        finally:principal.reset(pt)
        return {'id':id,'active':a.active,'roles':a.roles,'grants':a.grants}

def scan_attachment(content):
    """Optional ClamAV INSTREAM scanner; unknown/error never means clean."""
    host=os.getenv('CLAMD_HOST')
    if not host:return 'pending'
    import socket,struct
    try:
        with socket.create_connection((host,int(os.getenv('CLAMD_PORT','3310'))),timeout=5) as c:
            c.sendall(b'zINSTREAM\0')
            for start in range(0,len(content),65536):
                chunk=content[start:start+65536];c.sendall(struct.pack('!I',len(chunk))+chunk)
            c.sendall(struct.pack('!I',0));reply=c.recv(4096).decode('ascii','replace').strip('\0\r\n ')
            if reply.endswith(': OK'):return 'clean'
            if reply.endswith(' FOUND'):return 'rejected'
    except (OSError,ValueError):pass
    return 'pending'
