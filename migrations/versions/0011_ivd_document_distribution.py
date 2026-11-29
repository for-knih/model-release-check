"""Approved document distribution and immutable actual-application history."""
from alembic import op
import sqlalchemy as sa
revision='0011'
down_revision='0010'
branch_labels=None
depends_on=None

def upgrade():
    op.create_table('ivd_document_distribution_plans',sa.Column('id',sa.String(),primary_key=True),sa.Column('family_id',sa.String(),nullable=False),sa.Column('version',sa.Integer(),nullable=False),sa.Column('product_id',sa.String(),sa.ForeignKey('ivd_products.id'),nullable=False),sa.Column('market',sa.String(),nullable=False),sa.Column('document_type',sa.String(),nullable=False),sa.Column('document_id',sa.String(),sa.ForeignKey('ivd_documents.id'),nullable=False),sa.Column('package_id',sa.String(),sa.ForeignKey('ivd_packages.id'),nullable=False),sa.Column('change_id',sa.String(),sa.ForeignKey('ivd_changes.id'),nullable=True),sa.Column('definition',sa.JSON(),nullable=False),sa.Column('state',sa.String(),nullable=False),sa.Column('created_at',sa.String(),nullable=False),sa.UniqueConstraint('family_id','version'))
    op.create_table('ivd_document_distribution_confirmations',sa.Column('id',sa.String(),primary_key=True),sa.Column('plan_id',sa.String(),sa.ForeignKey('ivd_document_distribution_plans.id'),nullable=False),sa.Column('department',sa.String(),nullable=False),sa.Column('snapshot',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False),sa.UniqueConstraint('plan_id','department'))
    op.create_table('ivd_lot_document_applications',sa.Column('id',sa.String(),primary_key=True),sa.Column('plan_id',sa.String(),sa.ForeignKey('ivd_document_distribution_plans.id'),nullable=False),sa.Column('lot_id',sa.String(),sa.ForeignKey('ivd_lots.id'),nullable=False),sa.Column('document_type',sa.String(),nullable=False),sa.Column('version',sa.Integer(),nullable=False),sa.Column('previous_id',sa.String(),sa.ForeignKey('ivd_lot_document_applications.id'),nullable=True,unique=True),sa.Column('request_key',sa.String(),nullable=False,unique=True),sa.Column('request_hash',sa.String(),nullable=False),sa.Column('snapshot',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False),sa.UniqueConstraint('lot_id','document_type','version'))
    op.create_table('ivd_document_distribution_events',sa.Column('id',sa.String(),primary_key=True),sa.Column('plan_id',sa.String(),sa.ForeignKey('ivd_document_distribution_plans.id'),nullable=False),sa.Column('application_id',sa.String(),sa.ForeignKey('ivd_lot_document_applications.id'),nullable=True),sa.Column('kind',sa.String(),nullable=False),sa.Column('snapshot',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False))

def downgrade():
    for name in ['ivd_document_distribution_events','ivd_lot_document_applications','ivd_document_distribution_confirmations','ivd_document_distribution_plans']:op.drop_table(name)
