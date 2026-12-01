"""Incident scopes, targets, immutable events and mandatory prevention cases."""
from alembic import op
import sqlalchemy as sa
revision='0023'
down_revision='0022'
branch_labels=None
depends_on=None
def tables():
    from backend.ai_incidents import Incident,ScopeRevision,Target,IncidentEvent,Prevention
    return (Incident,ScopeRevision,Target,IncidentEvent,Prevention)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('사고 감사 이력 삭제 금지')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
