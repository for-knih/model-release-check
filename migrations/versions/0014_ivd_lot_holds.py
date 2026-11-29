"""Market/lot safety epoch, warehouse stock ledger, shared quarantine confirmations."""
from alembic import op
import sqlalchemy as sa
revision='0014'
down_revision='0013'
branch_labels=None
depends_on=None

def c(name,typ=sa.String,fk=None,nullable=False,pk=False,unique=False):return sa.Column(name,typ(),*([sa.ForeignKey(fk)] if fk else []),nullable=nullable,primary_key=pk,unique=unique)
def upgrade():
    op.create_table('ivd_lot_safety',c('lot_id',fk='ivd_lots.id',pk=True),c('epoch',sa.Integer),c('generation',sa.Integer),c('tracking',sa.Boolean))
    op.create_table('ivd_quality_holds',c('id',pk=True),c('product_id',fk='ivd_products.id'),c('lot_id',fk='ivd_lots.id'),c('market'),c('source_kind'),c('source_id'),c('state'),c('reason'),c('requester'),c('evidence_ids',sa.JSON),c('request_key',unique=True),c('request_hash'),c('applied',sa.JSON,nullable=True),c('release_request',sa.JSON,nullable=True),c('release_decision',sa.JSON,nullable=True),c('recall_id',fk='ivd_recalls.id',nullable=True),c('created_at'))
    op.create_table('ivd_stock_positions',c('id',pk=True),c('lot_id',fk='ivd_lots.id'),c('warehouse'),c('location'),c('quantity',sa.Integer),c('version',sa.Integer),c('created_at'),sa.UniqueConstraint('lot_id','warehouse','location'),sa.CheckConstraint('quantity>=0'))
    op.create_table('ivd_stock_movements',c('id',pk=True),c('position_id',fk='ivd_stock_positions.id'),c('shipment_id',fk='ivd_shipments.id',nullable=True),c('kind'),c('delta',sa.Integer),c('request_key',unique=True),c('request_hash'),c('snapshot',sa.JSON),c('created_at'))
    op.create_table('ivd_quarantine_counts',c('id',pk=True),c('position_id',fk='ivd_stock_positions.id'),c('version',sa.Integer),c('previous_id',fk='ivd_quarantine_counts.id',nullable=True,unique=True),c('snapshot',sa.JSON),c('created_at'),sa.UniqueConstraint('position_id','version'))
    op.create_table('ivd_hold_events',c('id',pk=True),c('hold_id',fk='ivd_quality_holds.id'),c('kind'),c('snapshot',sa.JSON),c('created_at'))
def downgrade():
    conn=op.get_bind()
    if conn.execute(sa.text('SELECT 1 FROM ivd_quality_holds LIMIT 1')).first() or conn.execute(sa.text('SELECT 1 FROM ivd_stock_movements LIMIT 1')).first():raise RuntimeError('보류·재고 이력이 있어 자동 삭제 다운그레이드를 제한합니다')
    for name in ['ivd_hold_events','ivd_quarantine_counts','ivd_stock_movements','ivd_stock_positions','ivd_quality_holds','ivd_lot_safety']:op.drop_table(name)
