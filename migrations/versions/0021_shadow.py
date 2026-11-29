"""Shadow sampling, isolated attempts, QA comparison and frozen reports."""
from alembic import op
import sqlalchemy as sa
revision='0021'
down_revision='0020'
branch_labels=None
depends_on=None
def tables():
    from backend.shadow import ShadowPolicy,ShadowRequest,ShadowPair,ShadowAttempt,ShadowReview,ShadowSignal,ShadowReport
    return (ShadowPolicy,ShadowRequest,ShadowPair,ShadowAttempt,ShadowReview,ShadowSignal,ShadowReport)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('섀도 비교 이력 보존: 다운그레이드 제한')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
