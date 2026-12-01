"""Add verified historical references without recalculating any deadline."""
from alembic import op
import sqlalchemy as sa
revision='0026'
down_revision='0025'
branch_labels=None
depends_on=None
def tables():
    from backend.migration_validation import DeadlineProvenance,Sandbox,Inspection,Reconciliation,Recovery,TransitionDecision
    return (DeadlineProvenance,Sandbox,Inspection,Reconciliation,Recovery,TransitionDecision)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
    from backend.migration_v0026 import backfill
    backfill(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('전환 대사·과거 근거 이력 보존: 다운그레이드 제한')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
