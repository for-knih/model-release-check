"""Rehearsal versions, immutable attempts, stages and independent QA review."""
from alembic import op
import sqlalchemy as sa
revision='0027'
down_revision='0026'
branch_labels=None
depends_on=None
def tables():
    from backend.rehearsals import Rehearsal,Attempt,Step,Review
    return (Rehearsal,Attempt,Step,Review)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('리허설 실패·복구·QA 이력 보존: 다운그레이드 제한')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
