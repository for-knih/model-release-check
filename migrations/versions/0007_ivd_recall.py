"""Shipment traceability and recall reconciliation with database quantity guards."""
from alembic import op
import sqlalchemy as sa
revision='0007'
down_revision='0006'

def upgrade():
    S=sa.String;I=sa.Integer;J=sa.JSON;T=sa.Text
    def c(n,t=S,null=False,**kw):return sa.Column(n,t(),nullable=null,**kw)
    def fk(n,target,null=False,**kw):return sa.Column(n,S(),sa.ForeignKey(target),nullable=null,**kw)
    op.create_table('ivd_shipments',c('id',primary_key=True),fk('product_id','ivd_products.id'),fk('lot_id','ivd_lots.id'),c('market'),c('customer'),c('shipped_on'),c('slip_no'),c('line_no'),c('quantity',I),c('revision',I),sa.UniqueConstraint('slip_no','line_no'),sa.CheckConstraint('quantity >= 0'))
    op.create_table('ivd_shipment_revisions',c('id',primary_key=True),fk('shipment_id','ivd_shipments.id'),c('version',I),c('snapshot',J),sa.UniqueConstraint('shipment_id','version'))
    op.create_table('ivd_recalls',c('id',primary_key=True),fk('product_id','ivd_products.id'),fk('complaint_id','ivd_complaints.id',True),fk('capa_id','ivd_capas.id',True),c('lot_ids',J),c('reason',T),c('contact'),c('owner'),c('status'),c('epoch',I),c('latest_version',I),c('closed_review',J,True),c('created_at'))
    op.create_table('ivd_recall_revisions',c('id',primary_key=True),fk('recall_id','ivd_recalls.id'),c('version',I),c('snapshot',J),c('reviewer'),c('reason'),c('created_at'),sa.UniqueConstraint('recall_id','version'))
    op.create_table('ivd_recall_accounts',c('id',primary_key=True),fk('revision_id','ivd_recall_revisions.id'),c('scope_key'),c('market'),fk('lot_id','ivd_lots.id'),c('customer'),c('target',I),c('physical',I),c('onsite',I),sa.UniqueConstraint('revision_id','scope_key'),sa.CheckConstraint('target >= 0 AND physical >= 0 AND onsite >= 0 AND physical + onsite <= target',name='ck_recall_quantity_limit'))
    op.create_table('ivd_recall_partners',c('id',primary_key=True),fk('recall_id','ivd_recalls.id'),c('partner_key'),c('market'),c('customer'),c('notification',J,True),c('response',J,True),sa.UniqueConstraint('recall_id','partner_key'))
    op.create_table('ivd_recall_receipts',c('id',primary_key=True),fk('recall_id','ivd_recalls.id'),fk('account_id','ivd_recall_accounts.id'),c('scope_key'),fk('previous_id','ivd_recall_receipts.id',True,unique=True),c('idempotency_key'),c('request_hash'),c('physical',I),c('onsite',I),c('evidence_ids',J),c('reason'),c('reviewer'),c('created_at'),sa.UniqueConstraint('recall_id','idempotency_key'),sa.CheckConstraint('physical >= 0 AND onsite >= 0'))
    op.create_table('ivd_recall_exceptions',c('id',primary_key=True),fk('account_id','ivd_recall_accounts.id',unique=True),c('quantity',I),c('reason'),c('evidence_ids',J),c('reviewer'),c('decided_at'))
    op.create_table('ivd_recall_events',c('id',I,primary_key=True),fk('recall_id','ivd_recalls.id'),c('actor'),c('action'),c('payload',J),c('created_at'))
    op.create_table('ivd_recall_exports',c('id',primary_key=True),fk('recall_id','ivd_recalls.id'),c('snapshot',J),c('markdown',T),c('created_at'))

def downgrade():
    for t in ['ivd_recall_exports','ivd_recall_events','ivd_recall_exceptions','ivd_recall_receipts','ivd_recall_partners','ivd_recall_accounts','ivd_recall_revisions','ivd_recalls','ivd_shipment_revisions','ivd_shipments']:op.drop_table(t)
