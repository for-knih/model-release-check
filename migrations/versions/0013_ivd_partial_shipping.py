"""One request to many slips; preserve authorization rows and add separate quantity ledgers."""
from alembic import op
import sqlalchemy as sa
revision='0013'
down_revision='0012'
branch_labels=None
depends_on=None

def relax():
    inspector=sa.inspect(op.get_bind());uniques=inspector.get_unique_constraints('ivd_shipment_authorizations')
    with op.batch_alter_table('ivd_shipment_authorizations',naming_convention={'uq':'uq_%(table_name)s_%(column_0_name)s'}) as batch:
        for u in uniques:
            if u['column_names'] in [['request_id'],['approval_id']]:batch.drop_constraint(u['name'] or 'uq_ivd_shipment_authorizations_'+u['column_names'][0],type_='unique')
def table(name,fields,uniques=()):
    cols=[sa.Column('id',sa.String(),primary_key=True),sa.Column('request_id',sa.String(),sa.ForeignKey('ivd_shipping_requests.id'),nullable=False)]
    for key,typ,fk in fields:cols.append(sa.Column(key,typ(),*([sa.ForeignKey(fk)] if fk else []),nullable=False))
    cols += [sa.Column('request_key',sa.String(),nullable=False,unique=True),sa.Column('request_hash',sa.String(),nullable=False),sa.Column('snapshot',sa.JSON(),nullable=False),sa.Column('created_at',sa.String(),nullable=False)]
    op.create_table(name,*cols,*[sa.UniqueConstraint(*u) for u in uniques])
def upgrade():
    relax()
    table('ivd_shipping_cancellations',[('quantity',sa.Integer,None)])
    table('ivd_shipment_adjustments',[('shipment_id',sa.String,'ivd_shipments.id'),('version',sa.Integer,None)],[('shipment_id','version')])
    table('ivd_shipment_returns',[('receipt_id',sa.String,'ivd_recall_receipts.id'),('quantity',sa.Integer,None)])
def downgrade():
    conn=op.get_bind()
    for column in ['request_id','approval_id']:
        if conn.execute(sa.text('SELECT 1 FROM ivd_shipment_authorizations GROUP BY '+column+' HAVING count(*)>1')).first():raise RuntimeError('부분 출고가 있는 DB는 0012의 1:1 제약으로 축소할 수 없습니다. 이력을 보존하세요')
    for name in ['ivd_shipment_returns','ivd_shipment_adjustments','ivd_shipping_cancellations']:
        if conn.execute(sa.text('SELECT 1 FROM '+name+' LIMIT 1')).first():raise RuntimeError('신규 취소·정정·반품 이력이 있어 자동 다운그레이드할 수 없습니다. 이력을 보존하세요')
    for name in ['ivd_shipment_returns','ivd_shipment_adjustments','ivd_shipping_cancellations']:op.drop_table(name)
    with op.batch_alter_table('ivd_shipment_authorizations') as batch:
        batch.create_unique_constraint('uq_authorization_request_legacy',['request_id']);batch.create_unique_constraint('uq_authorization_approval_legacy',['approval_id'])
