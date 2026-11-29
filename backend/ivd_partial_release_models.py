from sqlalchemy import ForeignKey,JSON,UniqueConstraint,CheckConstraint
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class StorageUnit(Base):
    __tablename__='ivd_storage_units'
    id:Mapped[str]=mapped_column(primary_key=True)
    position_id:Mapped[str]=mapped_column(ForeignKey('ivd_stock_positions.id'))
    code:Mapped[str]
    initial_quantity:Mapped[int]
    quantity:Mapped[int]
    quarantined:Mapped[int]
    available:Mapped[int]
    identified:Mapped[bool]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('position_id','code'),CheckConstraint('quantity=quarantined+available'),CheckConstraint('quarantined>=0 AND available>=0 AND initial_quantity>0'))

class UnitCorrection(Base):
    __tablename__='ivd_unit_corrections'
    id:Mapped[str]=mapped_column(primary_key=True)
    unit_id:Mapped[str]=mapped_column(ForeignKey('ivd_storage_units.id'))
    execution_id:Mapped[str]=mapped_column(ForeignKey('ivd_disposition_executions.id'))
    version:Mapped[int]
    previous_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_unit_corrections.id'),nullable=True,unique=True)
    quantity:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('unit_id','version'),CheckConstraint('quantity>0'))

class PartialRelease(Base):
    __tablename__='ivd_partial_releases'
    id:Mapped[str]=mapped_column(primary_key=True)
    unit_id:Mapped[str]=mapped_column(ForeignKey('ivd_storage_units.id'))
    correction_id:Mapped[str]=mapped_column(ForeignKey('ivd_unit_corrections.id'))
    quantity:Mapped[int]
    state:Mapped[str]
    spec:Mapped[dict]=mapped_column(JSON)
    approval:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(CheckConstraint('quantity>0'),)

class ReleasedShipment(Base):
    __tablename__='ivd_released_shipments'
    id:Mapped[str]=mapped_column(primary_key=True)
    shipment_id:Mapped[str]=mapped_column(ForeignKey('ivd_shipments.id'),unique=True)
    release_id:Mapped[str]=mapped_column(ForeignKey('ivd_partial_releases.id'))
    unit_id:Mapped[str]=mapped_column(ForeignKey('ivd_storage_units.id'))
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class UnitEvent(Base):
    __tablename__='ivd_unit_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    unit_id:Mapped[str]=mapped_column(ForeignKey('ivd_storage_units.id'))
    release_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_partial_releases.id'),nullable=True)
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
