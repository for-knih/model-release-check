"""IVD immutable audit cases, entries, and frozen package versions."""
from alembic import op
import sqlalchemy as sa
revision='0010'
down_revision='0009'
branch_labels=None
depends_on=None

def upgrade():
    op.create_table('ivd_audit_cases',sa.Column('id',sa.String(),primary_key=True),sa.Column('product_id',sa.String(),sa.ForeignKey('ivd_products.id'),nullable=False),sa.Column('scope',sa.JSON(),nullable=False),sa.Column('owner',sa.String(),nullable=False),sa.Column('created_at',sa.String(),nullable=False),sa.Column('epoch',sa.Integer(),nullable=False))
    op.create_table('ivd_audit_entries',sa.Column('id',sa.String(),primary_key=True),sa.Column('audit_id',sa.String(),sa.ForeignKey('ivd_audit_cases.id'),nullable=False),sa.Column('kind',sa.String(),nullable=False),sa.Column('data',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False))
    op.create_table('ivd_audit_packages',sa.Column('id',sa.String(),primary_key=True),sa.Column('audit_id',sa.String(),sa.ForeignKey('ivd_audit_cases.id'),nullable=False),sa.Column('version',sa.Integer(),nullable=False),sa.Column('request_key',sa.String(),nullable=False),sa.Column('request_hash',sa.String(),nullable=False),sa.Column('snapshot',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False),sa.UniqueConstraint('audit_id','version'),sa.UniqueConstraint('audit_id','request_key'))

def downgrade():
    for name in ['ivd_audit_packages','ivd_audit_entries','ivd_audit_cases']:op.drop_table(name)
