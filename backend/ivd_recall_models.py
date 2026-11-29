from sqlalchemy import ForeignKey,UniqueConstraint,CheckConstraint,JSON,Text
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class Shipment(Base):
    __tablename__='ivd_shipments'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    market:Mapped[str]
    customer:Mapped[str]
    shipped_on:Mapped[str]
    slip_no:Mapped[str]
    line_no:Mapped[str]
    quantity:Mapped[int]
    revision:Mapped[int]
    __table_args__=(UniqueConstraint('slip_no','line_no'),CheckConstraint('quantity >= 0'))

class ShipmentRevision(Base):
    __tablename__='ivd_shipment_revisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    shipment_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipments.id'))
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('shipment_id','version'),)

class Recall(Base):
    __tablename__='ivd_recalls'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    complaint_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_complaints.id'),nullable=True)
    capa_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_capas.id'),nullable=True)
    lot_ids:Mapped[list]=mapped_column(JSON)
    reason:Mapped[str]=mapped_column(Text)
    contact:Mapped[str]
    owner:Mapped[str]
    status:Mapped[str]
    epoch:Mapped[int]=mapped_column(default=0)
    latest_version:Mapped[int]=mapped_column(default=0)
    closed_review:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]

class RecallRevision(Base):
    __tablename__='ivd_recall_revisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    recall_id:Mapped[str]=mapped_column(ForeignKey('ivd_recalls.id'))
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    reviewer:Mapped[str]
    reason:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('recall_id','version'),)

class RecallAccount(Base):
    __tablename__='ivd_recall_accounts'
    id:Mapped[str]=mapped_column(primary_key=True)
    revision_id:Mapped[str]=mapped_column(ForeignKey('ivd_recall_revisions.id'))
    scope_key:Mapped[str]
    market:Mapped[str]
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    customer:Mapped[str]
    target:Mapped[int]
    physical:Mapped[int]=mapped_column(default=0)
    onsite:Mapped[int]=mapped_column(default=0)
    __table_args__=(UniqueConstraint('revision_id','scope_key'),CheckConstraint('target >= 0 AND physical >= 0 AND onsite >= 0 AND physical + onsite <= target',name='ck_recall_quantity_limit'))

class RecallPartner(Base):
    __tablename__='ivd_recall_partners'
    id:Mapped[str]=mapped_column(primary_key=True)
    recall_id:Mapped[str]=mapped_column(ForeignKey('ivd_recalls.id'))
    partner_key:Mapped[str]
    market:Mapped[str]
    customer:Mapped[str]
    notification:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    response:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    __table_args__=(UniqueConstraint('recall_id','partner_key'),)

class RecallReceipt(Base):
    __tablename__='ivd_recall_receipts'
    id:Mapped[str]=mapped_column(primary_key=True)
    recall_id:Mapped[str]=mapped_column(ForeignKey('ivd_recalls.id'))
    account_id:Mapped[str]=mapped_column(ForeignKey('ivd_recall_accounts.id'))
    scope_key:Mapped[str]
    previous_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_recall_receipts.id'),unique=True,nullable=True)
    idempotency_key:Mapped[str]
    request_hash:Mapped[str]
    physical:Mapped[int]
    onsite:Mapped[int]
    evidence_ids:Mapped[list]=mapped_column(JSON)
    reason:Mapped[str]
    reviewer:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('recall_id','idempotency_key'),CheckConstraint('physical >= 0 AND onsite >= 0'))

class RecallException(Base):
    __tablename__='ivd_recall_exceptions'
    id:Mapped[str]=mapped_column(primary_key=True)
    account_id:Mapped[str]=mapped_column(ForeignKey('ivd_recall_accounts.id'),unique=True)
    quantity:Mapped[int]
    reason:Mapped[str]
    evidence_ids:Mapped[list]=mapped_column(JSON)
    reviewer:Mapped[str]
    decided_at:Mapped[str]

class RecallEvent(Base):
    __tablename__='ivd_recall_events'
    id:Mapped[int]=mapped_column(primary_key=True)
    recall_id:Mapped[str]=mapped_column(ForeignKey('ivd_recalls.id'))
    actor:Mapped[str]
    action:Mapped[str]
    payload:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class RecallExport(Base):
    __tablename__='ivd_recall_exports'
    id:Mapped[str]=mapped_column(primary_key=True)
    recall_id:Mapped[str]=mapped_column(ForeignKey('ivd_recalls.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    markdown:Mapped[str]=mapped_column(Text)
    created_at:Mapped[str]
