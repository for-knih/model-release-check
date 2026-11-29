"""Security accounts, immutable events, private attachment metadata and AI jobs."""
from alembic import op
revision='0018'
down_revision='0017'
branch_labels=None
depends_on=None
def upgrade():
    from backend.security import Account,SecurityEvent,Ownership,Attachment,AIJob
    for cls in (Account,SecurityEvent,Ownership,Attachment):cls.__table__.create(op.get_bind())
    # Freeze the 0018 job schema: later migrations add version pinning fields.
    import sqlalchemy as sa
    op.create_table('security_ai_jobs',sa.Column('id',sa.String(),primary_key=True),sa.Column('account_id',sa.String(),sa.ForeignKey('security_accounts.id'),nullable=False),sa.Column('review_id',sa.String(),sa.ForeignKey('ivd_impact_reviews.id'),nullable=False),sa.Column('status',sa.String(),nullable=False),sa.Column('result',sa.JSON(),nullable=True))
    if op.get_bind().dialect.name=='sqlite':
        for action in ('UPDATE','DELETE'):
            op.execute(f"CREATE TRIGGER security_events_no_{action.lower()} BEFORE {action} ON security_events BEGIN SELECT RAISE(ABORT, 'append-only audit'); END")
    else:
        op.execute("CREATE FUNCTION security_events_immutable() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION 'append-only audit'; END $$")
        op.execute("CREATE TRIGGER security_events_immutable BEFORE UPDATE OR DELETE ON security_events FOR EACH ROW EXECUTE FUNCTION security_events_immutable()")
def downgrade():
    from backend.security import Account,SecurityEvent,Ownership,Attachment,AIJob
    import sqlalchemy as sa
    from backend.security import Account,SecurityEvent,Ownership,Attachment,AIJob
    for cls in (Account,SecurityEvent,Ownership,Attachment,AIJob):
        if op.get_bind().execute(sa.select(sa.func.count()).select_from(cls.__table__)).scalar():raise RuntimeError('Security history cannot be downgraded destructively')
    for cls in (AIJob,Attachment,Ownership,SecurityEvent,Account):cls.__table__.drop(op.get_bind())
    if op.get_bind().dialect.name=='postgresql':op.execute('DROP FUNCTION security_events_immutable()')
