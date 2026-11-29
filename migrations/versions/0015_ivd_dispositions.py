"""QA disposition reservations, evidenced partial executions and immutable corrections."""
from alembic import op
import sqlalchemy as sa
revision='0015'
down_revision='0014'
branch_labels=None
depends_on=None
def c(name,typ=sa.String,fk=None,nullable=False,pk=False,unique=False):return sa.Column(name,typ(),*([sa.ForeignKey(fk)] if fk else []),nullable=nullable,primary_key=pk,unique=unique)
def upgrade():
    op.create_table('ivd_dispositions',c('id',pk=True),c('position_id',fk='ivd_stock_positions.id'),c('hold_id',fk='ivd_quality_holds.id'),c('capa_id',fk='ivd_capas.id',nullable=True),c('kind'),c('quantity',sa.Integer),c('state'),c('spec',sa.JSON),c('approval',sa.JSON,nullable=True),c('request_key',unique=True),c('request_hash'),c('created_at'),sa.CheckConstraint('quantity>0'))
    op.create_table('ivd_disposition_executions',c('id',pk=True),c('disposition_id',fk='ivd_dispositions.id'),c('previous_id',fk='ivd_disposition_executions.id',nullable=True,unique=True),c('quantity',sa.Integer),c('snapshot',sa.JSON),c('request_key',unique=True),c('request_hash'),c('created_at'),sa.CheckConstraint('quantity>=0'))
    op.create_table('ivd_disposition_events',c('id',pk=True),c('disposition_id',fk='ivd_dispositions.id'),c('kind'),c('snapshot',sa.JSON),c('created_at'))
def downgrade():
    if op.get_bind().execute(sa.text('SELECT 1 FROM ivd_dispositions LIMIT 1')).first():raise RuntimeError('처분 승인·실행 이력 보존을 위해 downgrade를 제한합니다')
    for table in ['ivd_disposition_events','ivd_disposition_executions','ivd_dispositions']:op.drop_table(table)
