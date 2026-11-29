from sqlalchemy import ForeignKey,UniqueConstraint,JSON
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class DistributionPlan(Base):
    __tablename__='ivd_document_distribution_plans'
    id:Mapped[str]=mapped_column(primary_key=True)
    family_id:Mapped[str]
    version:Mapped[int]
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    document_type:Mapped[str]
    document_id:Mapped[str]=mapped_column(ForeignKey('ivd_documents.id'))
    package_id:Mapped[str]=mapped_column(ForeignKey('ivd_packages.id'))
    change_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_changes.id'),nullable=True)
    definition:Mapped[dict]=mapped_column(JSON)
    state:Mapped[str]
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('family_id','version'),)

class DistributionConfirmation(Base):
    __tablename__='ivd_document_distribution_confirmations'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_document_distribution_plans.id'))
    department:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('plan_id','department'),)

class LotDocumentApplication(Base):
    __tablename__='ivd_lot_document_applications'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_document_distribution_plans.id'))
    lot_id:Mapped[str]=mapped_column(ForeignKey('ivd_lots.id'))
    document_type:Mapped[str]
    version:Mapped[int]
    previous_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_lot_document_applications.id'),nullable=True,unique=True)
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('lot_id','document_type','version'),)

class DocumentDistributionEvent(Base):
    __tablename__='ivd_document_distribution_events'
    id:Mapped[str]=mapped_column(primary_key=True)
    plan_id:Mapped[str]=mapped_column(ForeignKey('ivd_document_distribution_plans.id'))
    application_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_lot_document_applications.id'),nullable=True)
    kind:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
