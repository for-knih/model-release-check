"""QA feedback, error associations, frozen regression dataset versions and runs."""
from alembic import op
import sqlalchemy as sa
revision='0019'
down_revision='0018'
branch_labels=None
depends_on=None
def upgrade():
    from backend.qa_feedback import Feedback,FeedbackError,RegressionCase,RegressionDataset,DatasetEntry,RegressionRun
    for cls in (Feedback,FeedbackError,RegressionCase,RegressionDataset,DatasetEntry,RegressionRun):cls.__table__.create(op.get_bind())
def downgrade():
    from backend.qa_feedback import Feedback,FeedbackError,RegressionCase,RegressionDataset,DatasetEntry,RegressionRun
    tables=(RegressionRun,DatasetEntry,RegressionDataset,RegressionCase,FeedbackError,Feedback)
    for cls in tables:
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('QA 피드백·회귀 이력이 있어 다운그레이드를 제한합니다')
    for cls in tables:cls.__table__.drop(op.get_bind())
