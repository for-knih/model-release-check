"""Limited rollout routing and stop evidence."""
from alembic import op
import sqlalchemy as sa
revision='0022'
down_revision='0021'
branch_labels=None
depends_on=None
def tables():
    from backend.rollout import ReviewerGroup,GroupMember,QualityCriteria,RolloutPlan,PlanRevision,RolloutSlot,Assignment,RolloutReview,RolloutEvent,RolloutComparison,Regeneration,RolloutIssue
    return (ReviewerGroup,GroupMember,QualityCriteria,RolloutPlan,PlanRevision,RolloutSlot,Assignment,RolloutReview,RolloutEvent,RolloutComparison,Regeneration,RolloutIssue)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('보존된 제한 적용 이력 삭제 금지')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
