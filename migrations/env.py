import os
from alembic import context
from sqlalchemy import create_engine
from backend.db import Base
from backend import ivd_models
from backend import ivd_pms_models
from backend import ivd_recall_models
from backend import ivd_trend_models
from backend import ivd_reporting_models
from backend import ivd_audit_models
from backend import ivd_distribution_models
from backend import ivd_shipping_models
from backend import ivd_hold_models
from backend import ivd_disposition_models
from backend import ivd_partial_release_models
from backend import ivd_impact_review_models
from backend import qa_feedback
from backend import ai_versions
from backend import shadow,rollout,ai_incidents,ai_effectiveness,qms_software,migration_validation,rehearsals
config = context.config
url = os.getenv('DATABASE_URL', config.get_main_option('sqlalchemy.url'))
def migrate(connection):
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
if config.attributes.get('connection') is not None:
    migrate(config.attributes['connection'])
else:
    with create_engine(url).connect() as connection:
        migrate(connection)
from backend import security
