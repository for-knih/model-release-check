from sqlalchemy import ForeignKey,JSON,UniqueConstraint
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base
class ImpactReviewGuard(Base):
    __tablename__='ivd_impact_review_guard'
    id:Mapped[int]=mapped_column(primary_key=True)
    epoch:Mapped[int]
class ImpactReview(Base):
    __tablename__='ivd_impact_reviews'
    id:Mapped[str]=mapped_column(primary_key=True)
    change_id:Mapped[str]=mapped_column(ForeignKey('ivd_changes.id'))
    market:Mapped[str]
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    token:Mapped[str]
    decisions:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('change_id','market','version'),)
class ImpactDraft(Base):
    __tablename__='ivd_impact_drafts'
    id:Mapped[str]=mapped_column(primary_key=True)
    review_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_reviews.id'))
    provider:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
class ImpactReviewFinal(Base):
    __tablename__='ivd_impact_review_finals'
    id:Mapped[str]=mapped_column(primary_key=True)
    review_id:Mapped[str]=mapped_column(ForeignKey('ivd_impact_reviews.id'),unique=True)
    export_id:Mapped[str]=mapped_column(ForeignKey('ivd_change_exports.id'))
    request_key:Mapped[str]=mapped_column(unique=True)
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
