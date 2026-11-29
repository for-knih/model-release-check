"""Identified storage units, correction scopes, QA partial releases and shipment trace."""
from alembic import op
import sqlalchemy as sa
revision='0016'
down_revision='0015'
branch_labels=None
depends_on=None
def c(name,typ=sa.String,fk=None,nullable=False,pk=False,unique=False):return sa.Column(name,typ(),*([sa.ForeignKey(fk)] if fk else []),nullable=nullable,primary_key=pk,unique=unique)
def upgrade():
    op.create_table('ivd_storage_units',c('id',pk=True),c('position_id',fk='ivd_stock_positions.id'),c('code'),c('initial_quantity',sa.Integer),c('quantity',sa.Integer),c('quarantined',sa.Integer),c('available',sa.Integer),c('identified',sa.Boolean),c('snapshot',sa.JSON),c('request_key',unique=True),c('request_hash'),c('created_at'),sa.UniqueConstraint('position_id','code'),sa.CheckConstraint('quantity=quarantined+available'),sa.CheckConstraint('quarantined>=0 AND available>=0 AND initial_quantity>0'))
    op.create_table('ivd_unit_corrections',c('id',pk=True),c('unit_id',fk='ivd_storage_units.id'),c('execution_id',fk='ivd_disposition_executions.id'),c('version',sa.Integer),c('previous_id',fk='ivd_unit_corrections.id',nullable=True,unique=True),c('quantity',sa.Integer),c('snapshot',sa.JSON),c('request_key',unique=True),c('request_hash'),c('created_at'),sa.UniqueConstraint('unit_id','version'),sa.CheckConstraint('quantity>0'))
    op.create_table('ivd_partial_releases',c('id',pk=True),c('unit_id',fk='ivd_storage_units.id'),c('correction_id',fk='ivd_unit_corrections.id'),c('quantity',sa.Integer),c('state'),c('spec',sa.JSON),c('approval',sa.JSON,nullable=True),c('request_key',unique=True),c('request_hash'),c('created_at'),sa.CheckConstraint('quantity>0'))
    op.create_table('ivd_released_shipments',c('id',pk=True),c('shipment_id',fk='ivd_shipments.id',unique=True),c('release_id',fk='ivd_partial_releases.id'),c('unit_id',fk='ivd_storage_units.id'),c('snapshot',sa.JSON),c('created_at'))
    op.create_table('ivd_unit_events',c('id',pk=True),c('unit_id',fk='ivd_storage_units.id'),c('release_id',fk='ivd_partial_releases.id',nullable=True),c('kind'),c('snapshot',sa.JSON),c('created_at'))
def downgrade():
    if op.get_bind().execute(sa.text('SELECT 1 FROM ivd_storage_units LIMIT 1')).first():raise RuntimeError('보관 단위·부분 해제 이력 보존: downgrade 제한')
    for table in ['ivd_unit_events','ivd_released_shipments','ivd_partial_releases','ivd_unit_corrections','ivd_storage_units']:op.drop_table(table)
