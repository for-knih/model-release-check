from sqlalchemy import ForeignKey,UniqueConstraint,JSON,Text
from sqlalchemy.orm import Mapped,mapped_column
from .db import Base

class ReportingBasis(Base):
    __tablename__='ivd_reporting_bases'
    id:Mapped[str]=mapped_column(primary_key=True)
    code:Mapped[str]
    version:Mapped[int]
    market:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('code','version'),)

class HolidayCalendar(Base):
    __tablename__='ivd_holiday_calendars'
    id:Mapped[str]=mapped_column(primary_key=True)
    code:Mapped[str]
    version:Mapped[int]
    market:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('code','version'),)

class ReportingRule(Base):
    __tablename__='ivd_reporting_rules'
    id:Mapped[str]=mapped_column(primary_key=True)
    code:Mapped[str]
    version:Mapped[int]
    market:Mapped[str]
    basis_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_bases.id'))
    calendar_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_holiday_calendars.id'),nullable=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('code','version'),)

class ReportingCase(Base):
    __tablename__='ivd_reporting_cases'
    id:Mapped[str]=mapped_column(primary_key=True)
    product_id:Mapped[str]=mapped_column(ForeignKey('ivd_products.id'))
    source_kind:Mapped[str]
    source_id:Mapped[str]
    source_snapshot:Mapped[dict]=mapped_column(JSON)
    market:Mapped[str]
    owner:Mapped[str]
    received_on:Mapped[str]
    awareness_at:Mapped[str|None]=mapped_column(nullable=True)
    decision:Mapped[str]
    evidence_ids:Mapped[list]=mapped_column(JSON)
    followup_pending:Mapped[bool]=mapped_column(default=False)
    epoch:Mapped[int]=mapped_column(default=0)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('source_kind','source_id','market'),)

class ReportingDecision(Base):
    __tablename__='ivd_reporting_decisions'
    id:Mapped[str]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    version:Mapped[int]
    basis_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_bases.id'),nullable=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('case_id','version'),)

class ReportingDeadline(Base):
    __tablename__='ivd_reporting_deadlines'
    id:Mapped[str]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    version:Mapped[int]
    phase:Mapped[str]
    rule_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_rules.id'),nullable=True)
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('case_id','version'),)

class InternalReport(Base):
    __tablename__='ivd_internal_reports'
    id:Mapped[str]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    version:Mapped[int]
    phase:Mapped[str]
    previous_report_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_internal_reports.id'),nullable=True)
    decision_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_decisions.id'),nullable=True)
    deadline_id:Mapped[str|None]=mapped_column(ForeignKey('ivd_reporting_deadlines.id'),nullable=True)
    state:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    internal_review:Mapped[dict|None]=mapped_column(JSON,nullable=True)
    created_at:Mapped[str]
    __table_args__=(UniqueConstraint('case_id','version'),)

class ReportingSubmission(Base):
    __tablename__='ivd_reporting_submissions'
    id:Mapped[str]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    report_id:Mapped[str]=mapped_column(ForeignKey('ivd_internal_reports.id'),unique=True)
    request_key:Mapped[str]
    request_hash:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    __table_args__=(UniqueConstraint('case_id','request_key'),)

class ReportingAlert(Base):
    __tablename__='ivd_reporting_alerts'
    id:Mapped[str]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    signature:Mapped[str]=mapped_column(unique=True)
    snapshot:Mapped[dict]=mapped_column(JSON)

class ReportingEvent(Base):
    __tablename__='ivd_reporting_events'
    id:Mapped[int]=mapped_column(primary_key=True)
    case_id:Mapped[str]=mapped_column(ForeignKey('ivd_reporting_cases.id'))
    actor:Mapped[str]
    action:Mapped[str]
    snapshot:Mapped[dict]=mapped_column(JSON)
    created_at:Mapped[str]
