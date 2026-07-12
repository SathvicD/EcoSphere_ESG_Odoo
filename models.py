"""
models.py
---------
ALL database models live here in one file (Employee, Department,
Challenge, etc.) so your MySQL teammate has a single source of truth
for the schema. SQLAlchemy will create these tables automatically on
startup (see main.py -> Base.metadata.create_all).
"""

from sqlalchemy import (
    Column, Integer, String, Float, Text, Boolean,
    DateTime, ForeignKey, Enum
)
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from app.database import Base


# ---------------------------------------------------------------------
# CORE / AUTH
# ---------------------------------------------------------------------

class RoleEnum(str, enum.Enum):
    employee = "employee"
    admin = "admin"


class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255), nullable=True)

    employees = relationship("Employee", back_populates="department")


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.employee)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)

    total_xp = Column(Integer, default=0)
    level = Column(Integer, default=1)

    created_at = Column(DateTime, default=datetime.utcnow)

    department = relationship("Department", back_populates="employees")


# ---------------------------------------------------------------------
# ENVIRONMENT (environment.py)
# ---------------------------------------------------------------------

class EmissionFactor(Base):
    """kg CO2 emitted per unit of a given category (e.g. electricity -> kWh)."""
    __tablename__ = "emission_factors"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String(100), nullable=False)      # electricity, travel, waste...
    unit = Column(String(50), nullable=False)            # kWh, km, kg...
    factor_value = Column(Float, nullable=False)          # kg CO2 per unit
    description = Column(String(255), nullable=True)


class CarbonTransaction(Base):
    """A logged activity that produces (or offsets) carbon emissions."""
    __tablename__ = "carbon_transactions"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    category = Column(String(100), nullable=False)
    quantity = Column(Float, nullable=False)
    unit = Column(String(50), nullable=False)
    emission_factor_id = Column(Integer, ForeignKey("emission_factors.id"), nullable=True)
    co2_emitted = Column(Float, nullable=False, default=0.0)   # quantity * factor_value
    date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)


class ESGGoal(Base):
    """Organization-wide ESG targets (E, S, or G category)."""
    __tablename__ = "esg_goals"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(String(255), nullable=True)
    category = Column(String(1), nullable=False)   # 'E', 'S', or 'G'
    target_value = Column(Float, nullable=False)
    current_value = Column(Float, default=0.0)
    deadline = Column(DateTime, nullable=True)
    status = Column(String(30), default="in_progress")   # in_progress, achieved, missed


# ---------------------------------------------------------------------
# SOCIAL (social.py)
# ---------------------------------------------------------------------

class CSRActivity(Base):
    """Corporate Social Responsibility event / activity."""
    __tablename__ = "csr_activities"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(String(255), nullable=True)
    activity_date = Column(DateTime, nullable=False)
    location = Column(String(150), nullable=True)
    organizer_id = Column(Integer, ForeignKey("employees.id"), nullable=True)
    max_participants = Column(Integer, default=0)
    status = Column(String(30), default="upcoming")   # upcoming, ongoing, completed


class EmployeeParticipation(Base):
    """Join table: which employees participated in which CSR activity."""
    __tablename__ = "employee_participation"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    activity_id = Column(Integer, ForeignKey("csr_activities.id"), nullable=False)
    hours_contributed = Column(Float, default=0.0)
    joined_at = Column(DateTime, default=datetime.utcnow)


# ---------------------------------------------------------------------
# GOVERNANCE (governance.py)
# ---------------------------------------------------------------------

class Policy(Base):
    __tablename__ = "policies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=True)
    version = Column(String(20), default="1.0")
    effective_date = Column(DateTime, default=datetime.utcnow)
    created_by = Column(Integer, ForeignKey("employees.id"), nullable=True)


class ComplianceIssue(Base):
    __tablename__ = "compliance_issues"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(String(20), default="low")        # low, medium, high, critical
    status = Column(String(20), default="open")          # open, in_progress, resolved
    reported_by = Column(Integer, ForeignKey("employees.id"), nullable=True)
    assigned_to = Column(Integer, ForeignKey("employees.id"), nullable=True)
    reported_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)


# ---------------------------------------------------------------------
# CHALLENGES / GAMIFICATION (challenge.py)
# ---------------------------------------------------------------------

class Challenge(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(String(255), nullable=True)
    category = Column(String(1), nullable=False)   # 'E', 'S', or 'G'
    xp_reward = Column(Integer, default=10)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)
    status = Column(String(30), default="active")   # active, expired, upcoming


class ChallengeParticipation(Base):
    __tablename__ = "challenge_participation"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    challenge_id = Column(Integer, ForeignKey("challenges.id"), nullable=False)
    status = Column(String(20), default="joined")   # joined, completed
    xp_earned = Column(Integer, default=0)
    joined_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)


class Badge(Base):
    __tablename__ = "badges"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(255), nullable=True)
    icon_url = Column(String(255), nullable=True)
    xp_threshold = Column(Integer, default=0)   # XP required to auto-earn this badge


class EmployeeBadge(Base):
    __tablename__ = "employee_badges"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    badge_id = Column(Integer, ForeignKey("badges.id"), nullable=False)
    earned_at = Column(DateTime, default=datetime.utcnow)


class Reward(Base):
    __tablename__ = "rewards"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    description = Column(String(255), nullable=True)
    xp_cost = Column(Integer, nullable=False)
    stock = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)


class RewardRedemption(Base):
    __tablename__ = "reward_redemptions"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    reward_id = Column(Integer, ForeignKey("rewards.id"), nullable=False)
    redeemed_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String(20), default="pending")   # pending, delivered
