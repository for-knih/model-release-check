from sqlalchemy import ForeignKey,UniqueConstraint,JSON
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class ShippingPolicy(Base):
    __tablename__='ivd_shipping_policies'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('product_id','market','version'),)

class ShippingRequest(Base):
    __tablename__='ivd_shipping_requests'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    market:Mapped[str]
    version:Mapped[int]
    spec:Mapped[dict]=mapped_column(JSON)
    state:Mapped[str]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]

class ShippingVerification(Base):
    __tablename__='ivd_shipping_verifications'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('request_id','version'),)

class ShippingApproval(Base):
    __tablename__='ivd_shipping_approvals'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    verification_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_verifications.id'),unique=True)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class ShipmentAuthorization(Base):
    __tablename__='ivd_shipment_authorizations'
    id:Mapped[str]=mapped_column(primary_key=True)
    shipment_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipments.id'),unique=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    approval_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_approvals.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class ShippingEvent(Base):
    __tablename__='ivd_shipping_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class ShippingCancellation(Base):
    __tablename__='ivd_shipping_cancellations'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    quantity:Mapped[int]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class ShipmentAdjustment(Base):
    __tablename__='ivd_shipment_adjustments'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    shipment_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipments.id'))
    version:Mapped[int]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('shipment_id','version'),)

class ShipmentReturn(Base):
    __tablename__='ivd_shipment_returns'
    id:Mapped[str]=mapped_column(primary_key=True)
    request_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipping_requests.id'))
    receipt_id:Mapped[str]=mapped_column(ForeignKey('ivd_recall_receipts.id'))
    quantity:Mapped[int]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
