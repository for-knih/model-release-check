"""Scoped software requirements, validation runs, decisions and rule cutover history."""
from alembic import op
import sqlalchemy as sa
revision='0025'
down_revision='0024'
branch_labels=None
depends_on=None
def tables():
    from backend.qms_software import SWRequirement,SWChange,SWRun,SWManual,SWDecision,SWSetting,SWApplication
    return (SWRequirement,SWChange,SWRun,SWManual,SWDecision,SWSetting,SWApplication)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('소프트웨어 검증 증빙 보존: 다운그레이드 제한')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
