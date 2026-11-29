"""Opt-in real PostgreSQL tests; each fixture owns an isolated temporary schema."""
import os
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
import pytest
from uuid import uuid4
from sqlalchemy import select,func,create_engine,text
from sqlalchemy.schema import CreateSchema,DropSchema
from alembic import command
from alembic.config import Config
from backend.ivd_recall_models import RecallReceipt
from backend.ivd_trend_models import QualitySignal
from test_platform import client
from test_ivd_recall import prepared,csv_bytes,upload
from test_ivd_pms import setup,complaint
from test_ivd_trends import query,rules

pytestmark=pytest.mark.skipif(not os.getenv('TEST_POSTGRES_URL'),reason='requires TEST_POSTGRES_URL pointing to a dedicated local PostgreSQL database')

def test_postgres_actual_migrations_roundtrip_preserves_prior_data():
    url=os.environ['TEST_POSTGRES_URL'];schema='migration_ivd_'+uuid4().hex;admin=create_engine(url)
    with admin.begin() as c:c.execute(CreateSchema(schema))
    engine=create_engine(url,connect_args={'options':'-csearch_path='+schema+' -clock_timeout=5000'})
    try:
        with engine.connect() as c:
            cfg=Config('alembic.ini');cfg.attributes['connection']=c
            command.upgrade(cfg,'0006')
            c.execute(text("INSERT INTO datasets (id,name,version) VALUES ('pg-preserved','가상 이전 데이터','v1')"));c.commit()
            command.upgrade(cfg,'head');assert c.execute(text('SELECT version_num FROM alembic_version')).scalar()=='0021'
            command.downgrade(cfg,'0006');assert c.execute(text("SELECT name FROM datasets WHERE id='pg-preserved'")).scalar()=='가상 이전 데이터'
            command.upgrade(cfg,'head');assert c.execute(text("SELECT name FROM datasets WHERE id='pg-preserved'")).scalar()=='가상 이전 데이터'
    finally:
        engine.dispose()
        with admin.begin() as c:c.execute(DropSchema(schema,cascade=True))
        admin.dispose()

@pytest.mark.parametrize('same_key',[False,True])
def test_postgres_concurrent_receipts_database_limit(client,same_key):
    c,sessions=client;_,_,e,_,_,d,_=prepared(c);a=d['accounts'][0];barrier=Barrier(2)
    with sessions() as s:assert s.bind.dialect.name=='postgresql'
    def execute(key):
        barrier.wait(timeout=10)
        return c.post(f"/ivd/recalls/{d['id']}/receipts",json={'reviewer':'PG QA','account_id':a['id'],'physical':a['target'],'onsite':0,'evidence_ids':[e],'reason':'실제 PostgreSQL 동시 처리'},headers={'Idempotency-Key':key})
    with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(execute,['pg-a','pg-a' if same_key else 'pg-b']))
    assert sorted(r.status_code for r in results)==([201,201] if same_key else [201,409]),[r.text for r in results]
    if same_key:assert results[0].json()['id']==results[1].json()['id']
    current=c.get('/ivd/recalls/'+d['id']).json();assert next(x for x in current['accounts'] if x['id']==a['id'])['physical']==a['target']
    with sessions() as s:assert s.scalar(select(func.count()).select_from(RecallReceipt))==1

def test_postgres_concurrent_signal_signature_reused(client):
    c,sessions=client;p,l,e=setup(c);complaint(c,p,l['number']);upload(c,csv_bytes(p,l,(1000,)));q=query(p,l);ids=rules(c,'PG');barrier=Barrier(2)
    def execute(_):
        barrier.wait(timeout=10)
        return c.post('/ivd/trends/detect',json={'query':q,'rule_ids':ids})
    with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(execute,range(2)))
    assert [r.status_code for r in results]==[200,200],[r.text for r in results]
    assert results[0].json()['signals'][0]['id']==results[1].json()['signals'][0]['id']
    with sessions() as s:
        assert s.bind.dialect.name=='postgresql'
        assert s.scalar(select(func.count()).select_from(QualitySignal))==1
