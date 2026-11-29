from sqlalchemy import ForeignKey,UniqueConstraint,JSON,Text
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class TrendRule(Base):
    __tablename__='ivd_trend_rules'
    id:Mapped[str]=mapped_column(primary_key=True)
    code:Mapped[str]
    version:Mapped[int]
    definition:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('code','version'),)

class QualitySignal(Base):
    __tablename__='ivd_quality_signals'
    id:Mapped[str]=mapped_column(primary_key=True)
    rule_id:Mapped[str]=mapped_column(ForeignKey('ivd_trend_rules.id'))
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    market:Mapped[str]
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    status:Mapped[str]
    review:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]

class SignalReview(Base):
    __tablename__='ivd_signal_reviews'
    id:Mapped[int]=mapped_column(primary_key=True)
    signal_id:Mapped[str]=mapped_column(ForeignKey('ivd_quality_signals.id'))
    decision:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]

class TrendReport(Base):
    __tablename__='ivd_trend_reports'
    id:Mapped[str]=mapped_column(primary_key=True)
    family_key:Mapped[str]
    version:Mapped[int]
    snapshot:Mapped[dict]=mapped_column(JSON)
    markdown:Mapped[str]=mapped_column(Text)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('family_key','version'),)
