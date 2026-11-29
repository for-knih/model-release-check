"""Market reporting decisions, versioned clocks, workbox and manual submission records."""
from alembic import op
import sqlalchemy as sa
revision='0009'
down_revision='0008'
def upgrade():
    S=sa.String;I=sa.Integer;J=sa.JSON;B=sa.Boolean
    def c(n,t=S,null=False,**kw):return sa.Column(n,t(),nullable=null,**kw)
    def fk(n,target,null=False,**kw):return sa.Column(n,S(),sa.ForeignKey(target),nullable=null,**kw)
    op.create_table('ivd_reporting_bases',c('id',primary_key=True),c('code'),c('version',I),c('market'),c('snapshot',J),sa.UniqueConstraint('code','version'))
    op.create_table('ivd_holiday_calendars',c('id',primary_key=True),c('code'),c('version',I),c('market'),c('snapshot',J),sa.UniqueConstraint('code','version'))
    op.create_table('ivd_reporting_rules',c('id',primary_key=True),c('code'),c('version',I),c('market'),fk('basis_id','ivd_reporting_bases.id'),fk('calendar_id','ivd_holiday_calendars.id',True),c('snapshot',J),sa.UniqueConstraint('code','version'))
    op.create_table('ivd_reporting_cases',c('id',primary_key=True),fk('product_id','ivd_products.id'),c('source_kind'),c('source_id'),c('source_snapshot',J),c('market'),c('owner'),c('received_on'),c('awareness_at',null=True),c('decision'),c('evidence_ids',J),c('followup_pending',B),c('epoch',I),c('created_at'),sa.UniqueConstraint('source_kind','source_id','market'))
    op.create_table('ivd_reporting_decisions',c('id',primary_key=True),fk('case_id','ivd_reporting_cases.id'),c('version',I),fk('basis_id','ivd_reporting_bases.id',True),c('snapshot',J),sa.UniqueConstraint('case_id','version'))
    op.create_table('ivd_reporting_deadlines',c('id',primary_key=True),fk('case_id','ivd_reporting_cases.id'),c('version',I),c('phase'),fk('rule_id','ivd_reporting_rules.id',True),c('snapshot',J),sa.UniqueConstraint('case_id','version'))
    op.create_table('ivd_internal_reports',c('id',primary_key=True),fk('case_id','ivd_reporting_cases.id'),c('version',I),c('phase'),fk('previous_report_id','ivd_internal_reports.id',True),fk('decision_id','ivd_reporting_decisions.id',True),fk('deadline_id','ivd_reporting_deadlines.id',True),c('state'),c('snapshot',J),c('internal_review',J,True),c('created_at'),sa.UniqueConstraint('case_id','version'))
    op.create_table('ivd_reporting_submissions',c('id',primary_key=True),fk('case_id','ivd_reporting_cases.id'),fk('report_id','ivd_internal_reports.id',unique=True),c('request_key'),c('request_hash'),c('snapshot',J),sa.UniqueConstraint('case_id','request_key'))
    op.create_table('ivd_reporting_alerts',c('id',primary_key=True),fk('case_id','ivd_reporting_cases.id'),c('signature',unique=True),c('snapshot',J))
    op.create_table('ivd_reporting_events',c('id',I,primary_key=True),fk('case_id','ivd_reporting_cases.id'),c('actor'),c('action'),c('snapshot',J),c('created_at'))
def downgrade():
    for n in ['ivd_reporting_events','ivd_reporting_alerts','ivd_reporting_submissions','ivd_internal_reports','ivd_reporting_deadlines','ivd_reporting_decisions','ivd_reporting_cases','ivd_reporting_rules','ivd_holiday_calendars','ivd_reporting_bases']:op.drop_table(n)
