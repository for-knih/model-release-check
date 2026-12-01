"""Versioned AI CAPA observation plans, frozen results, recurrence and closure."""
from alembic import op
import sqlalchemy as sa
revision='0024'
down_revision='0023'
branch_labels=None
depends_on=None
def tables():
    from backend.ai_effectiveness import AIPlan,AIResult,Recurrence,Closure
    return (AIPlan,AIResult,Recurrence,Closure)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('AI CAPA 효과성 기록 보존: 다운그레이드 제한')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
