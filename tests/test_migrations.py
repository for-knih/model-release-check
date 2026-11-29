from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect, text

def test_upgrade_preserves_existing_dataset_and_downgrade():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0001')
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('old','기존','v1')"));connection.commit()
        connection.execute(text("INSERT INTO cases (dataset_id,case_id,text,expected_label) VALUES ('old','c1','문의','기타')"));connection.commit()
        command.upgrade(cfg,'head')
        assert connection.execute(text("SELECT name,parent_id FROM datasets WHERE id='old'")).one()==('기존',None)
        assert {'analyses','case_sources'}<=set(inspect(connection).get_table_names())
        assert connection.execute(text('SELECT count(*) FROM cases')).scalar()==1
        command.downgrade(cfg,'0001')
        assert connection.execute(text('SELECT version FROM datasets')).scalar()=='v1'
        command.upgrade(cfg,'head')
        assert 'parent_id' in {c['name'] for c in inspect(connection).get_columns('datasets')}

def test_disposition_migration_preserves_inventory_and_guards_downgrade():
    from sqlalchemy import text
    import pytest
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0014')
        connection.execute(text('PRAGMA foreign_keys=ON'))
        statements=[
          "INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('p','가상 제품','{}',1,1)",
          "INSERT INTO ivd_product_revisions (id,product_id,revision,data,created_at) VALUES ('rev','p',1,'{}','2026-11-26')",
          "INSERT INTO ivd_packages (id,family_id,product_id,market,version,status,created_at,product_revision_id) VALUES ('pkg','fam','p','EU',1,'internal_complete','2026-11-26','rev')",
          "INSERT INTO ivd_lots (id,product_id,market,number,product_revision_id,package_id,snapshot,registered_by,created_at) VALUES ('lot','p','EU','L','rev','pkg','{}','QA','2026-11-26')",
          "INSERT INTO ivd_stock_positions (id,lot_id,warehouse,location,quantity,version,created_at) VALUES ('pos','lot','창고','A1',25,1,'2026-11-26')",
          "INSERT INTO ivd_quality_holds (id,product_id,lot_id,market,source_kind,source_id,state,reason,requester,evidence_ids,request_key,request_hash,created_at) VALUES ('hold','p','lot','EU','complaint','source','applied','가상 보류','QA','[]','hold-key','hash','2026-11-26')",
          "INSERT INTO ivd_stock_movements (id,position_id,kind,delta,request_key,request_hash,snapshot,created_at) VALUES ('move','pos','receipt',25,'receipt','hash','{}','2026-11-26')"
        ]
        for statement in statements:connection.execute(text(statement))
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('before-disposition','처분 전 자료','v1')"));connection.commit()
        command.upgrade(cfg,'0015')
        assert {'ivd_dispositions','ivd_disposition_executions','ivd_disposition_events'}<=set(inspect(connection).get_table_names())
        assert connection.execute(text("SELECT name FROM datasets WHERE id='before-disposition'")).scalar()=='처분 전 자료'
        assert connection.execute(text("SELECT quantity,version FROM ivd_stock_positions WHERE id='pos'")).one()==(25,1)
        assert connection.execute(text("SELECT delta FROM ivd_stock_movements WHERE id='move'")).scalar()==25
        command.downgrade(cfg,'0014');command.upgrade(cfg,'0015')
        connection.execute(text("INSERT INTO ivd_dispositions (id,position_id,hold_id,kind,quantity,state,spec,request_key,request_hash,created_at) VALUES ('d','pos','hold','destroy',1,'draft','{}','k','h','2026-11-26')"));connection.commit()
        with pytest.raises(RuntimeError,match='이력'):command.downgrade(cfg,'0014')

def test_traceability_migration_preserves_historical_reviews():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0002')
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('d','old','hash')"))
        connection.execute(text("INSERT INTO runs (id,dataset_id,idempotency_key,request_hash,status,dispatched,snapshot) VALUES ('r','d','key','hash','succeeded',1,'{}')"))
        connection.execute(text("INSERT INTO reviews (run_id,reviewer,decision,reason,created_at) VALUES ('r','QA','hold','historical reason','2026-01-01')"));connection.commit()
        command.upgrade(cfg,'head')
        assert connection.execute(text('SELECT reason,release_id,evidence FROM reviews')).one()==('historical reason',None,None)
        assert {'policy_versions','requirement_versions','run_requirements','releases','release_exports'}<=set(inspect(connection).get_table_names())
        command.downgrade(cfg,'0002')
        assert connection.execute(text('SELECT reason FROM reviews')).scalar()=='historical reason'

def test_ivd_migration_preserves_existing_data_and_enforces_evidence_links():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0003')
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('before-ivd','기존 평가','v1')"));connection.commit()
        command.upgrade(cfg,'0004')
        tables=set(inspect(connection).get_table_names())
        assert {'ivd_products','ivd_documents','ivd_evidence','ivd_packages','ivd_mappings','ivd_mapping_evidence','ivd_requests','ivd_events','ivd_exports'}<=tables
        assert len(inspect(connection).get_foreign_keys('ivd_mapping_evidence'))==2
        command.downgrade(cfg,'0003')
        assert connection.execute(text("SELECT name FROM datasets WHERE id='before-ivd'")).scalar()=='기존 평가'
        command.upgrade(cfg,'head')

def test_market_reporting_migration_preserves_previous_data():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0008')
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('before-reporting','가상 이전 자료','v1')"));connection.commit()
        command.upgrade(cfg,'0009')
        assert {'ivd_reporting_cases','ivd_reporting_deadlines','ivd_internal_reports','ivd_reporting_submissions'}<=set(inspect(connection).get_table_names())
        command.downgrade(cfg,'0008')
        assert connection.execute(text("SELECT name FROM datasets WHERE id='before-reporting'")).scalar()=='가상 이전 자료'
        command.upgrade(cfg,'head')

def test_trend_migration_preserves_recall_data_and_roundtrips():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0007')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('trend-old','가상 보존 제품','{}',1,1)"));connection.commit()
        command.upgrade(cfg,'0008')
        assert {'ivd_trend_rules','ivd_quality_signals','ivd_signal_reviews','ivd_trend_reports','ivd_recall_accounts'}<=set(inspect(connection).get_table_names())
        command.downgrade(cfg,'0007')
        assert connection.execute(text("SELECT name FROM ivd_products WHERE id='trend-old'")).scalar()=='가상 보존 제품'
        command.upgrade(cfg,'head')

def test_recall_migration_preserves_pms_and_quantity_constraint():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0006')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('recall-old','가상 제품','{}',1,1)"));connection.commit()
        command.upgrade(cfg,'0007')
        assert {'ivd_shipments','ivd_recall_revisions','ivd_recall_accounts','ivd_recall_receipts','ivd_recall_exports'}<=set(inspect(connection).get_table_names())
        assert any(c['name']=='ck_recall_quantity_limit' for c in inspect(connection).get_check_constraints('ivd_recall_accounts'))
        command.downgrade(cfg,'0006')
        assert connection.execute(text("SELECT name FROM ivd_products WHERE id='recall-old'")).scalar()=='가상 제품'
        command.upgrade(cfg,'head')

def test_pms_migration_preserves_ivd_revision_and_roundtrips():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0005')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('pms-old','가상 제품','{}',1,1)"));connection.commit()
        command.upgrade(cfg,'0006')
        tables=set(inspect(connection).get_table_names())
        assert {'ivd_lots','ivd_complaints','ivd_capas','ivd_effectiveness_plans','ivd_effectiveness_results','ivd_pms_exports'}<=tables
        assert connection.execute(text("SELECT name FROM ivd_products WHERE id='pms-old'")).scalar()=='가상 제품'
        assert len(inspect(connection).get_foreign_keys('ivd_lots'))==3
        command.downgrade(cfg,'0005')
        assert connection.execute(text("SELECT name FROM ivd_products WHERE id='pms-old'")).scalar()=='가상 제품'
        command.upgrade(cfg,'head')

def test_change_migration_backfills_frozen_product_revision():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0004')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional) VALUES ('legacy','과거 가상 제품','{}',1)"))
        connection.execute(text("INSERT INTO ivd_packages (id,family_id,product_id,market,version,status,created_at) VALUES ('old-pkg','family','legacy','EU',1,'internal_complete','2026-01-01')"));connection.commit()
        command.upgrade(cfg,'0005')
        assert connection.execute(text("SELECT current_revision FROM ivd_products WHERE id='legacy'")).scalar()==1
        revision=connection.execute(text("SELECT product_revision_id FROM ivd_packages WHERE id='old-pkg'")).scalar();assert revision
        import json
        data=json.loads(connection.execute(text('SELECT data FROM ivd_product_revisions WHERE id=:id'),{'id':revision}).scalar())
        assert data['name']=='과거 가상 제품'
        command.downgrade(cfg,'0004')
        assert connection.execute(text("SELECT name FROM ivd_products WHERE id='legacy'")).scalar()=='과거 가상 제품'
        command.upgrade(cfg,'head')


def test_audit_migration_preserves_reporting_records():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0009')
        connection.execute(text("INSERT INTO ivd_reporting_bases (id,code,version,market,snapshot) VALUES ('legacy-basis','KEEP',1,'EU','{}')"));connection.commit()
        command.upgrade(cfg,'0010')
        assert {'ivd_audit_cases','ivd_audit_entries','ivd_audit_packages'}<=set(inspect(connection).get_table_names())
        assert connection.execute(text("SELECT code FROM ivd_reporting_bases WHERE id='legacy-basis'")).scalar()=='KEEP'
        command.downgrade(cfg,'0009')
        assert connection.execute(text("SELECT code FROM ivd_reporting_bases WHERE id='legacy-basis'")).scalar()=='KEEP'
        command.upgrade(cfg,'head')


def test_distribution_migration_preserves_audit_packages():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0010')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('legacy-dist','보존 제품','{}',1,1)"))
        connection.execute(text("INSERT INTO ivd_audit_cases (id,product_id,scope,owner,created_at,epoch) VALUES ('audit-dist','legacy-dist','{}','QA','2026-11-25',0)"))
        connection.execute(text("INSERT INTO ivd_audit_packages (id,audit_id,version,request_key,request_hash,snapshot,created_at) VALUES ('frozen-dist','audit-dist',1,'old','hash','{}','2026-11-25')"));connection.commit()
        command.upgrade(cfg,'0011')
        assert 'ivd_lot_document_applications' in inspect(connection).get_table_names()
        assert connection.execute(text("SELECT request_key FROM ivd_audit_packages WHERE id='frozen-dist'")).scalar()=='old'
        command.downgrade(cfg,'0010')
        assert connection.execute(text("SELECT version FROM ivd_audit_packages WHERE id='frozen-dist'")).scalar()==1
        command.upgrade(cfg,'head')


def test_shipping_migration_preserves_legacy_shipment_rows():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0011')
        connection.execute(text("INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('ship-product','과거 제품','{}',1,1)"))
        connection.execute(text("INSERT INTO ivd_product_revisions (id,product_id,revision,data,created_at) VALUES ('ship-rev','ship-product',1,'{}','2026-11-25')"))
        connection.execute(text("INSERT INTO ivd_packages (id,family_id,product_id,market,version,status,created_at,product_revision_id) VALUES ('ship-pkg','ship-family','ship-product','EU',1,'internal_complete','2026-11-25','ship-rev')"))
        connection.execute(text("INSERT INTO ivd_lots (id,product_id,market,number,product_revision_id,package_id,snapshot,registered_by,created_at) VALUES ('ship-lot','ship-product','EU','OLD-LOT','ship-rev','ship-pkg','{}','QA','2026-11-25')"))
        connection.execute(text("INSERT INTO ivd_shipments (id,product_id,lot_id,market,customer,shipped_on,slip_no,line_no,quantity,revision) VALUES ('old-shipment','ship-product','ship-lot','EU','과거 거래처','2026-11-20','OLD-SLIP','1',17,1)"));connection.commit()
        command.upgrade(cfg,'0012')
        assert connection.execute(text("SELECT quantity,slip_no FROM ivd_shipments WHERE id='old-shipment'")).one()==(17,'OLD-SLIP')
        assert connection.execute(text('SELECT count(*) FROM ivd_shipment_authorizations')).scalar()==0
        command.downgrade(cfg,'0011')
        assert connection.execute(text("SELECT quantity FROM ivd_shipments WHERE id='old-shipment'")).scalar()==17
        command.upgrade(cfg,'head')


def test_partial_shipping_migration_preserves_old_authorization_and_relaxes_cardinality():
    import pytest
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0012')
        statements=[
          "INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('p','가상 제품','{}',1,1)",
          "INSERT INTO ivd_product_revisions (id,product_id,revision,data,created_at) VALUES ('rev','p',1,'{}','2026-11-26')",
          "INSERT INTO ivd_packages (id,family_id,product_id,market,version,status,created_at,product_revision_id) VALUES ('pkg','fam','p','EU',1,'internal_complete','2026-11-26','rev')",
          "INSERT INTO ivd_lots (id,product_id,market,number,product_revision_id,package_id,snapshot,registered_by,created_at) VALUES ('lot','p','EU','L','rev','pkg','{}','QA','2026-11-26')",
          "INSERT INTO ivd_shipping_requests (id,product_id,lot_id,market,version,spec,state,request_key,request_hash,created_at) VALUES ('r','p','lot','EU',1,'{}','shipped','rk','rh','2026-11-26')",
          "INSERT INTO ivd_shipping_verifications (id,request_id,version,snapshot,created_at) VALUES ('v','r',1,'{}','2026-11-26')",
          "INSERT INTO ivd_shipping_approvals (id,request_id,verification_id,request_key,request_hash,snapshot,created_at) VALUES ('a','r','v','ak','ah','{}','2026-11-26')",
          "INSERT INTO ivd_shipments (id,product_id,lot_id,market,customer,shipped_on,slip_no,line_no,quantity,revision) VALUES ('s1','p','lot','EU','A','2026-11-26','S1','1',17,1)",
          "INSERT INTO ivd_shipment_authorizations (id,shipment_id,request_id,approval_id,request_key,request_hash,snapshot,created_at) VALUES ('link1','s1','r','a','sk1','sh','{}','2026-11-26')"
        ]
        for statement in statements:connection.execute(text(statement))
        connection.commit();command.upgrade(cfg,'0013')
        assert connection.execute(text("SELECT approval_id FROM ivd_shipment_authorizations WHERE id='link1'")).scalar()=='a'
        command.downgrade(cfg,'0012');assert connection.execute(text("SELECT quantity FROM ivd_shipments WHERE id='s1'")).scalar()==17
        command.upgrade(cfg,'0013')
        connection.execute(text("INSERT INTO ivd_shipments (id,product_id,lot_id,market,customer,shipped_on,slip_no,line_no,quantity,revision) VALUES ('s2','p','lot','EU','B','2026-11-26','S2','1',5,1)"))
        connection.execute(text("INSERT INTO ivd_shipment_authorizations (id,shipment_id,request_id,approval_id,request_key,request_hash,snapshot,created_at) VALUES ('link2','s2','r','a','sk2','sh','{}','2026-11-26')"));connection.commit()
        assert connection.execute(text('SELECT count(*) FROM ivd_shipment_authorizations')).scalar()==2
        with pytest.raises(RuntimeError,match='1:1'):command.downgrade(cfg,'0012')


def test_hold_migration_preserves_existing_records_and_downgrade():
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        connection.execute(text('PRAGMA foreign_keys=ON'))
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection
        command.upgrade(cfg,'0013')
        connection.execute(text("INSERT INTO datasets (id,name,version) VALUES ('before-hold','기존 불변 자료','v1')"));connection.commit()
        command.upgrade(cfg,'0014')
        assert {'ivd_quality_holds','ivd_lot_safety','ivd_stock_positions','ivd_stock_movements','ivd_quarantine_counts','ivd_hold_events'}<=set(inspect(connection).get_table_names())
        assert connection.execute(text('SELECT count(*) FROM ivd_lot_safety')).scalar()==0
        assert connection.execute(text("SELECT name FROM datasets WHERE id='before-hold'")).scalar()=='기존 불변 자료'
        command.downgrade(cfg,'0013');assert connection.execute(text("SELECT version FROM datasets WHERE id='before-hold'")).scalar()=='v1'
        command.upgrade(cfg,'head')

def test_partial_release_migration_preserves_existing_stock_and_history():
    import pytest
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection;command.upgrade(cfg,'0015')
        statements=[
          "INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('p','가상 제품','{}',1,1)",
          "INSERT INTO ivd_product_revisions (id,product_id,revision,data,created_at) VALUES ('rev','p',1,'{}','2026-11-26')",
          "INSERT INTO ivd_packages (id,family_id,product_id,market,version,status,created_at,product_revision_id) VALUES ('pkg','fam','p','EU',1,'internal_complete','2026-11-26','rev')",
          "INSERT INTO ivd_lots (id,product_id,market,number,product_revision_id,package_id,snapshot,registered_by,created_at) VALUES ('lot','p','EU','L','rev','pkg','{}','QA','2026-11-26')",
          "INSERT INTO ivd_stock_positions (id,lot_id,warehouse,location,quantity,version,created_at) VALUES ('pos','lot','창고','A1',15,1,'2026-11-26')"
        ]
        for statement in statements:connection.execute(text(statement))
        connection.commit();command.upgrade(cfg,'0016');assert connection.execute(text("SELECT quantity,version FROM ivd_stock_positions WHERE id='pos'")).one()==(15,1)
        assert {'ivd_storage_units','ivd_unit_corrections','ivd_partial_releases','ivd_released_shipments','ivd_unit_events'}<=set(inspect(connection).get_table_names())
        command.downgrade(cfg,'0015');command.upgrade(cfg,'0016')
        connection.execute(text("INSERT INTO ivd_storage_units (id,position_id,code,initial_quantity,quantity,quarantined,available,identified,snapshot,request_key,request_hash,created_at) VALUES ('u','pos','U1',12,12,12,0,1,'{}','key','hash','2026-11-26')"));connection.commit()
        with pytest.raises(RuntimeError,match='이력'):command.downgrade(cfg,'0015')

def test_structured_impact_migration_preserves_old_change_requests():
    import pytest
    engine=create_engine('sqlite://')
    with engine.connect() as connection:
        cfg=Config('alembic.ini');cfg.attributes['connection']=connection;command.upgrade(cfg,'0016')
        for sql in ["INSERT INTO ivd_products (id,name,metadata_json,fictional,current_revision) VALUES ('p','가상 제품','{}',1,1)","INSERT INTO ivd_product_revisions (id,product_id,revision,data,created_at) VALUES ('rev','p',1,'{}','2026-11-27')","INSERT INTO ivd_changes (id,product_id,base_revision_id,changes,evidence_replacements,reason,requester,status,created_at) VALUES ('old','p','rev','[]','{}','과거 변경','QA','draft','2026-11-27')"]:connection.execute(text(sql))
        connection.commit();command.upgrade(cfg,'0017')
        assert connection.execute(text("SELECT reason,document_changes FROM ivd_changes WHERE id='old'")).one()==('과거 변경','[]')
        assert {'ivd_impact_review_guard','ivd_impact_reviews','ivd_impact_drafts','ivd_impact_review_finals'}<=set(inspect(connection).get_table_names())
        command.downgrade(cfg,'0016');assert connection.execute(text("SELECT reason FROM ivd_changes WHERE id='old'")).scalar()=='과거 변경';command.upgrade(cfg,'0017')
        connection.execute(text("INSERT INTO ivd_impact_reviews (id,change_id,market,version,snapshot,token,decisions,created_at) VALUES ('r','old','EU',1,'{}','t','{}','2026-11-27')"));connection.commit()
        with pytest.raises(RuntimeError,match='이력'):command.downgrade(cfg,'0016')
