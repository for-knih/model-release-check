from sqlalchemy import ForeignKey,UniqueConstraint,JSON,CheckConstraint
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class LotSafety(Base):
    __tablename__='ivd_lot_safety'
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'),primary_key=True)
    epoch:Mapped[int]=mapped_column(default=0)
    generation:Mapped[int]=mapped_column(default=0)
    tracking:Mapped[bool]=mapped_column(default=False)

class QualityHold(Base):
    __tablename__='ivd_quality_holds'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    market:Mapped[str]
    source_kind:Mapped[str]
    source_id:Mapped[str]
    state:Mapped[str]
    reason:Mapped[str]
    requester:Mapped[str]
    evidence_ids:Mapped[list]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    applied:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    release_request:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    release_decision:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    recall_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_recalls.id'),nullable=True)
    created_at:Mapped[str]

class StockPosition(Base):
    __tablename__='ivd_stock_positions'
    id:Mapped[str]=mapped_column(primary_key=True)
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    warehouse:Mapped[str]
    location:Mapped[str]
    quantity:Mapped[int]
    version:Mapped[int]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('lot_id','warehouse','location'),CheckConstraint('quantity>=0'))

class StockMovement(Base):
    __tablename__='ivd_stock_movements'
    id:Mapped[str]=mapped_column(primary_key=True)
    position_id:Mapped[str]=mapped_column(ForeignKey('ivd_stock_positions.id'))
    shipment_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_shipments.id'),nullable=True)
    kind:Mapped[str]
    delta:Mapped[int]
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class QuarantineCount(Base):
    __tablename__='ivd_quarantine_counts'
    id:Mapped[str]=mapped_column(primary_key=True)
    position_id:Mapped[str]=mapped_column(ForeignKey('ivd_stock_positions.id'))
    version:Mapped[int]
    previous_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_quarantine_counts.id'),nullable=True,unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('position_id','version'),)

class HoldEvent(Base):
    __tablename__='ivd_hold_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    hold_id:Mapped[str]=mapped_column(ForeignKey('ivd_quality_holds.id'))
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
