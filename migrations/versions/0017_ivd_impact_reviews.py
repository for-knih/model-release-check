"""Structured advisory drafts, frozen scoped review evidence and idempotent decisions."""
from alembic import op
import sqlalchemy as sa
revision='0017'
down_revision='0016'
branch_labels=None
depends_on=None
def c(name,typ=sa.String,fk=None,nullable=False,pk=False,unique=False):return sa.Column(name,typ(),*([sa.ForeignKey(fk)] if fk else []),nullable=nullable,primary_key=pk,unique=unique)
def upgrade():
    op.add_column('ivd_changes',sa.Column('document_changes',sa.JSON(),nullable=False,server_default=sa.text("'[]'")))
    op.create_table('ivd_impact_review_guard',c('id',sa.Integer,pk=True),c('epoch',sa.Integer));op.execute(sa.text('INSERT INTO ivd_impact_review_guard (id,epoch) VALUES (1,0)'))
    op.create_table('ivd_impact_reviews',c('id',pk=True),c('change_id',fk='ivd_changes.id'),c('market'),c('version',sa.Integer),c('snapshot',sa.JSON),c('token'),c('decisions',sa.JSON),c('created_at'),sa.UniqueConstraint('change_id','market','version'))
    op.create_table('ivd_impact_drafts',c('id',pk=True),c('review_id',fk='ivd_impact_reviews.id'),c('provider'),c('snapshot',sa.JSON),c('created_at'))
    op.create_table('ivd_impact_review_finals',c('id',pk=True),c('review_id',fk='ivd_impact_reviews.id',unique=True),c('export_id',fk='ivd_change_exports.id'),c('request_key',unique=True),c('request_hash'),c('snapshot',sa.JSON),c('created_at'))
def downgrade():
    if op.get_bind().execute(sa.text('SELECT 1 FROM ivd_impact_reviews LIMIT 1')).first() or op.get_bind().execute(sa.text("SELECT 1 FROM ivd_changes WHERE CAST(document_changes AS TEXT) NOT IN ('[]','null') LIMIT 1")).first():raise RuntimeError('영향 검토·문서 변경 이력 보존: downgrade 제한')
    for table in ['ivd_impact_review_finals','ivd_impact_drafts','ivd_impact_reviews','ivd_impact_review_guard']:op.drop_table(table)
    with op.batch_alter_table('ivd_changes') as batch:batch.drop_column('document_changes')
