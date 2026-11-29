from sqlalchemy import ForeignKey,JSON,CheckConstraint
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class Disposition(Base):
    __tablename__='ivd_dispositions'
    id:Mapped[str]=mapped_column(primary_key=True)
    position_id:Mapped[str]=mapped_column(ForeignKey('ivd_stock_positions.id'))
    hold_id:Mapped[str]=mapped_column(ForeignKey('ivd_quality_holds.id'))
    capa_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_capas.id'),nullable=True)
    kind:Mapped[str]
    quantity:Mapped[int]
    state:Mapped[str]
    spec:Mapped[dict]=mapped_column(JSON)
    approval:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(CheckConstraint('quantity>0'),)

class DispositionExecution(Base):
    __tablename__='ivd_disposition_executions'
    id:Mapped[str]=mapped_column(primary_key=True)
    disposition_id:Mapped[str]=mapped_column(ForeignKey('ivd_dispositions.id'))
    previous_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_disposition_executions.id'),nullable=True,unique=True)
    quantity:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(CheckConstraint('quantity>=0'),)

class DispositionEvent(Base):
    __tablename__='ivd_disposition_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    disposition_id:Mapped[str]=mapped_column(ForeignKey('ivd_dispositions.id'))
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
