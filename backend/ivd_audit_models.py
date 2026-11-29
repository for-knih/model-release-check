from sqlalchemy import ForeignKey, UniqueConstraint, JSON
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base

class AuditCase(Base):
    __tablename__='ivd_audit_cases'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    scope:Mapped[dict]=mapped_column(JSON)
    owner:Mapped[str]
    created_at:Mapped[str]
    epoch:Mapped[int]=mapped_column(default=0)

class AuditEntry(Base):
    __tablename__='ivd_audit_entries'
    id:Mapped[str]=mapped_column(primary_key=True)
    audit_id:Mapped[str]=mapped_column(ForeignKey('ivd_audit_cases.id'))
    kind:Mapped[str]
    data:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class AuditPackage(Base):
    __tablename__='ivd_audit_packages'
    id:Mapped[str]=mapped_column(primary_key=True)
    audit_id:Mapped[str]=mapped_column(ForeignKey('ivd_audit_cases.id'))
    version:Mapped[int]
    request_key:Mapped[str]
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('audit_id','version'),UniqueConstraint('audit_id','request_key'))
