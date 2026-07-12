"""
dashboard.py
------------
- Overall ESG Score
- Leaderboard
- Dashboard summary

This module reads across environment / social / governance / challenge
tables to produce aggregate views for the frontend's main dashboard.
"""

from typing import List

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import (
    CarbonTransaction, ESGGoal, EmployeeParticipation, CSRActivity,
    ComplianceIssue, Policy, Employee, Challenge, ChallengeParticipation
)
from app.utils import calculate_esg_score, percentage

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


# ---------------------------------------------------------------------
# SCHEMAS
# ---------------------------------------------------------------------

class LeaderboardEntry(BaseModel):
    employee_id: int
    name: str
    total_xp: int
    level: int

    class Config:
        from_attributes = True


class ESGScoreOut(BaseModel):
    environment_score: float
    social_score: float
    governance_score: float
    overall_score: float


class DashboardSummaryOut(BaseModel):
    esg_score: ESGScoreOut
    total_co2_kg: float
    total_esg_goals: int
    goals_achieved: int
    total_csr_activities: int
    total_volunteer_hours: float
    open_compliance_issues: int
    total_policies: int
    active_challenges: int
    total_employees: int


# ---------------------------------------------------------------------
# LEADERBOARD
# ---------------------------------------------------------------------

@router.get("/leaderboard", response_model=List[LeaderboardEntry])
def leaderboard(limit: int = 10, db: Session = Depends(get_db)):
    employees = (
        db.query(Employee)
        .order_by(Employee.total_xp.desc())
        .limit(limit)
        .all()
    )
    return [
        LeaderboardEntry(
            employee_id=e.id, name=e.name, total_xp=e.total_xp, level=e.level
        )
        for e in employees
    ]


# ---------------------------------------------------------------------
# ESG SCORE
# ---------------------------------------------------------------------

@router.get("/esg-score", response_model=ESGScoreOut)
def esg_score(db: Session = Depends(get_db)):
    """
    Simple hackathon-friendly scoring model (0-100 each):

    Environment: how close ESG goals tagged 'E' are to completion
    Social:      volunteer participation relative to a target of 500 hours
    Governance:  ratio of resolved compliance issues to total issues
    """
    # Environment: average % completion of 'E' goals
    env_goals = db.query(ESGGoal).filter(ESGGoal.category == "E").all()
    if env_goals:
        env_score = sum(percentage(g.current_value, g.target_value) for g in env_goals) / len(env_goals)
    else:
        env_score = 0.0

    # Social: total volunteer hours vs a target (tune as needed)
    total_hours = db.query(func.sum(EmployeeParticipation.hours_contributed)).scalar() or 0.0
    social_score = min(percentage(total_hours, 500), 100.0)

    # Governance: resolved / total compliance issues
    total_issues = db.query(ComplianceIssue).count()
    resolved_issues = db.query(ComplianceIssue).filter(ComplianceIssue.status == "resolved").count()
    governance_score = percentage(resolved_issues, total_issues) if total_issues else 100.0

    overall = calculate_esg_score(env_score, social_score, governance_score)

    return ESGScoreOut(
        environment_score=round(env_score, 2),
        social_score=round(social_score, 2),
        governance_score=round(governance_score, 2),
        overall_score=overall,
    )


# ---------------------------------------------------------------------
# SUMMARY
# ---------------------------------------------------------------------

@router.get("/summary", response_model=DashboardSummaryOut)
def dashboard_summary(db: Session = Depends(get_db)):
    scores = esg_score(db)

    total_co2 = db.query(func.sum(CarbonTransaction.co2_emitted)).scalar() or 0.0
    total_goals = db.query(ESGGoal).count()
    goals_achieved = db.query(ESGGoal).filter(ESGGoal.status == "achieved").count()
    total_activities = db.query(CSRActivity).count()
    total_hours = db.query(func.sum(EmployeeParticipation.hours_contributed)).scalar() or 0.0
    open_issues = db.query(ComplianceIssue).filter(ComplianceIssue.status != "resolved").count()
    total_policies = db.query(Policy).count()
    active_challenges = db.query(Challenge).filter(Challenge.status == "active").count()
    total_employees = db.query(Employee).count()

    return DashboardSummaryOut(
        esg_score=scores,
        total_co2_kg=round(total_co2, 2),
        total_esg_goals=total_goals,
        goals_achieved=goals_achieved,
        total_csr_activities=total_activities,
        total_volunteer_hours=round(total_hours, 2),
        open_compliance_issues=open_issues,
        total_policies=total_policies,
        active_challenges=active_challenges,
        total_employees=total_employees,
    )
