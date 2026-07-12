from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from .database import Base


class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    head = Column(String, nullable=False)
    score = Column(Float, default=0.0)


class EmissionFactor(Base):
    __tablename__ = "emission_factors"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, nullable=False)
    factor = Column(Float, nullable=False)
    unit = Column(String, nullable=False)
    description = Column(String, default="")
    status = Column(String, default="Active")


class CarbonTransaction(Base):
    __tablename__ = "carbon_transactions"
    id = Column(Integer, primary_key=True, index=True)
    department = Column(String, nullable=False)
    source = Column(String, nullable=False)
    quantity = Column(Float, nullable=False)
    factor = Column(Float, nullable=False)
    emission = Column(Float, nullable=False)
    created_by = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class CsrActivity(Base):
    __tablename__ = "csr_activities"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, default="")
    department = Column(String, nullable=False)
    points = Column(Integer, default=0)
    category = Column(String, default="Community")
    max_participants = Column(Integer, default=30)
    status = Column(String, default="Active")


class EmployeeParticipation(Base):
    __tablename__ = "employee_participation"
    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    activity_title = Column(String, nullable=False)
    department = Column(String, nullable=False)
    status = Column(String, default="Pending")
    proof_uploaded = Column(Boolean, default=False)


class Challenge(Base):
    __tablename__ = "challenges"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    xp = Column(Integer, default=100)
    status = Column(String, default="Active")


class ChallengeParticipation(Base):
    __tablename__ = "challenge_participation"
    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    challenge_title = Column(String, nullable=False)
    progress = Column(Integer, default=0)
    approved = Column(Boolean, default=False)
    xp = Column(Integer, default=0)


class Policy(Base):
    __tablename__ = "policies"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    category = Column(String, default="Governance")


class PolicyAcknowledgement(Base):
    __tablename__ = "policy_acknowledgements"
    id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String, nullable=False)
    policy_title = Column(String, nullable=False)
    accepted_at = Column(DateTime, default=datetime.utcnow)


class Audit(Base):
    __tablename__ = "audits"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    department = Column(String, nullable=False)
    score = Column(Float, default=0.0)
    findings = Column(Integer, default=0)
    result = Column(String, default="Pass")


class ComplianceIssue(Base):
    __tablename__ = "compliance_issues"
    id = Column(Integer, primary_key=True, index=True)
    issue = Column(String, nullable=False)
    owner = Column(String, nullable=False)
    severity = Column(String, default="Medium")
    due_date = Column(String, nullable=False)
    status = Column(String, default="Open")


class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    detail = Column(String, default="")
    unread = Column(Boolean, default=True)


class DepartmentScore(Base):
    __tablename__ = "department_scores"
    id = Column(Integer, primary_key=True, index=True)
    department = Column(String, nullable=False)
    environmental = Column(Float, default=0.0)
    social = Column(Float, default=0.0)
    governance = Column(Float, default=0.0)
    overall = Column(Float, default=0.0)


class OrganizationSetting(Base):
    __tablename__ = "organization_settings"
    id = Column(Integer, primary_key=True, index=True)
    auto_carbon_calculation = Column(Boolean, default=True)
    evidence_required = Column(Boolean, default=True)
    badge_auto_award = Column(Boolean, default=True)
    notification_enabled = Column(Boolean, default=True)
