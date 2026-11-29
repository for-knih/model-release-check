"""Versioned internal trend rules, review signals and immutable period reports."""
from alembic import op
import sqlalchemy as sa
revision='0008'
down_revision='0007'
def upgrade():
    S=sa.String;I=sa.Integer;J=sa.JSON;T=sa.Text
    def c(n,t=S,null=False,**kw):return sa.Column(n,t(),nullable=null,**kw)
    def fk(n,target):return sa.Column(n,S(),sa.ForeignKey(target),nullable=False)
    op.create_table('ivd_trend_rules',c('id',primary_key=True),c('code'),c('version',I),c('definition',J),sa.UniqueConstraint('code','version'))
    op.create_table('ivd_quality_signals',c('id',primary_key=True),fk('rule_id','ivd_trend_rules.id'),fk('product_id','ivd_products.id'),c('market'),c('signature',unique=True),c('snapshot',J),c('status'),c('review',J,True),c('created_at'))
    op.create_table('ivd_signal_reviews',c('id',I,primary_key=True),fk('signal_id','ivd_quality_signals.id'),c('decision',J),c('created_at'))
    op.create_table('ivd_trend_reports',c('id',primary_key=True),c('family_key'),c('version',I),c('snapshot',J),c('markdown',T),c('created_at'),sa.UniqueConstraint('family_key','version'))
def downgrade():
    for t in ['ivd_trend_reports','ivd_signal_reviews','ivd_quality_signals','ivd_trend_rules']:op.drop_table(t)
