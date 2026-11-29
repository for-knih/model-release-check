"""Immutable AI setting versions and atomic scoped activation/rollback; preserve legacy jobs."""
from alembic import op
import sqlalchemy as sa
revision='0020'
down_revision='0019'
branch_labels=None
depends_on=None
def tables():
    from backend.ai_versions import AIVersion,ActiveSetting,ReleasePolicy,VersionEvaluation,BasisJudgement,ReleaseDecision,VersionIssue,VersionTransition
    return (AIVersion,ActiveSetting,ReleasePolicy,VersionEvaluation,BasisJudgement,ReleaseDecision,VersionIssue,VersionTransition)
def upgrade():
    for cls in tables():cls.__table__.create(op.get_bind())
    with op.batch_alter_table('security_ai_jobs') as batch:
        batch.add_column(sa.Column('version_id',sa.String(),nullable=True))
        batch.add_column(sa.Column('settings_snapshot',sa.JSON(),nullable=True))
        batch.create_foreign_key('fk_ai_job_setting_version','ivd_ai_versions',['version_id'],['id'])
def downgrade():
    for cls in tables():
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('AI 승인·전환 이력 보존: 다운그레이드 제한')
    if op.get_bind().execute(sa.text('SELECT COUNT(*) FROM security_ai_jobs WHERE version_id IS NOT NULL OR settings_snapshot IS NOT NULL')).scalar():raise RuntimeError('작업 설정 고정 이력 보존')
    with op.batch_alter_table('security_ai_jobs') as batch:
        batch.drop_constraint('fk_ai_job_setting_version',type_='foreignkey');batch.drop_column('settings_snapshot');batch.drop_column('version_id')
    for cls in reversed(tables()):cls.__table__.drop(op.get_bind())
