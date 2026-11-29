"""Shipping gate tables; legacy shipment rows are untouched."""
from alembic import op
import sqlalchemy as sa
revision='0012'
down_revision='0011'
branch_labels=None
depends_on=None

def col(name,kind=sa.String,nullable=False,fk=None,unique=False,pk=False):
    return sa.Column(name,kind(),*( [sa.ForeignKey(fk)] if fk else []),nullable=nullable,unique=unique,primary_key=pk)
def upgrade():
    op.create_table('ivd_shipping_policies',col('id',pk=True),col('product_id',fk='ivd_products.id'),col('market'),col('version',sa.Integer),col('snapshot',sa.JSON),col('created_at'),sa.UniqueConstraint('product_id','market','version'))
    op.create_table('ivd_shipping_requests',col('id',pk=True),col('product_id',fk='ivd_products.id'),col('lot_id',fk='ivd_lots.id'),col('market'),col('version',sa.Integer),col('spec',sa.JSON),col('state'),col('request_key',unique=True),col('request_hash'),col('created_at'))
    op.create_table('ivd_shipping_verifications',col('id',pk=True),col('request_id',fk='ivd_shipping_requests.id'),col('version',sa.Integer),col('snapshot',sa.JSON),col('created_at'),sa.UniqueConstraint('request_id','version'))
    op.create_table('ivd_shipping_approvals',col('id',pk=True),col('request_id',fk='ivd_shipping_requests.id'),col('verification_id',fk='ivd_shipping_verifications.id',unique=True),col('request_key',unique=True),col('request_hash'),col('snapshot',sa.JSON),col('created_at'))
    op.create_table('ivd_shipment_authorizations',col('id',pk=True),col('shipment_id',fk='ivd_shipments.id',unique=True),col('request_id',fk='ivd_shipping_requests.id',unique=True),col('approval_id',fk='ivd_shipping_approvals.id',unique=True),col('request_key',unique=True),col('request_hash'),col('snapshot',sa.JSON),col('created_at'))
    op.create_table('ivd_shipping_events',col('id',pk=True),col('request_id',fk='ivd_shipping_requests.id'),col('kind'),col('snapshot',sa.JSON),col('created_at'))
def downgrade():
    for name in ['ivd_shipping_events','ivd_shipment_authorizations','ivd_shipping_approvals','ivd_shipping_verifications','ivd_shipping_requests','ivd_shipping_policies']:op.drop_table(name)
