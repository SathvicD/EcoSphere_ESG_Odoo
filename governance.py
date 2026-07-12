"""
governance.py
-------------
- Policies
- Compliance Issues
"""

from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Policy, ComplianceIssue, Employee
from app.auth import get_current_user

router = APIRouter(prefix="/api/governance", tags=["Governance"])


# ---------------------------------------------------------------------
# SCHEMAS
# ---------------------------------------------------------------------

class PolicyCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    version: Optional[str] = "1.0"
    effective_date: Optional[datetime] = None


class PolicyOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    category: Optional[str]
    version: str
    effective_date: datetime
    created_by: Optional[int]

    class Config:
        from_attributes = True


class ComplianceIssueCreate(BaseModel):
    title: str
    description: Optional[str] = None
    severity: Optional[str] = "low"       # low, medium, high, critical
    assigned_to: Optional[int] = None


class ComplianceIssueUpdate(BaseModel):
    status: Optional[str] = None          # open, in_progress, resolved
    assigned_to: Optional[int] = None
    severity: Optional[str] = None


class ComplianceIssueOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    severity: str
    status: str
    reported_by: Optional[int]
    assigned_to: Optional[int]
    reported_at: datetime
    resolved_at: Optional[datetime]

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------
# POLICIES
# ---------------------------------------------------------------------

@router.post("/policies", response_model=PolicyOut)
def create_policy(
    payload: PolicyCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    policy = Policy(
        created_by=current_user.id,
        effective_date=payload.effective_date or datetime.utcnow(),
        title=payload.title,
        description=payload.description,
        category=payload.category,
        version=payload.version,
    )
    db.add(policy)
    db.commit()
    db.refresh(policy)
    return policy


@router.get("/policies", response_model=List[PolicyOut])
def list_policies(category: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Policy)
    if category:
        query = query.filter(Policy.category == category)
    return query.order_by(Policy.effective_date.desc()).all()


@router.delete("/policies/{policy_id}")
def delete_policy(policy_id: int, db: Session = Depends(get_db)):
    policy = db.query(Policy).filter(Policy.id == policy_id).first()
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    db.delete(policy)
    db.commit()
    return {"message": "Policy deleted"}


# ---------------------------------------------------------------------
# COMPLIANCE ISSUES
# ---------------------------------------------------------------------

@router.post("/compliance-issues", response_model=ComplianceIssueOut)
def create_compliance_issue(
    payload: ComplianceIssueCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    issue = ComplianceIssue(
        reported_by=current_user.id,
        title=payload.title,
        description=payload.description,
        severity=payload.severity or "low",
        assigned_to=payload.assigned_to,
    )
    db.add(issue)
    db.commit()
    db.refresh(issue)
    return issue


@router.get("/compliance-issues", response_model=List[ComplianceIssueOut])
def list_compliance_issues(
    status: Optional[str] = None,
    severity: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(ComplianceIssue)
    if status:
        query = query.filter(ComplianceIssue.status == status)
    if severity:
        query = query.filter(ComplianceIssue.severity == severity)
    return query.order_by(ComplianceIssue.reported_at.desc()).all()


@router.patch("/compliance-issues/{issue_id}", response_model=ComplianceIssueOut)
def update_compliance_issue(issue_id: int, payload: ComplianceIssueUpdate, db: Session = Depends(get_db)):
    issue = db.query(ComplianceIssue).filter(ComplianceIssue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Compliance issue not found")

    if payload.status is not None:
        issue.status = payload.status
        if payload.status == "resolved":
            issue.resolved_at = datetime.utcnow()
    if payload.assigned_to is not None:
        issue.assigned_to = payload.assigned_to
    if payload.severity is not None:
        issue.severity = payload.severity

    db.commit()
    db.refresh(issue)
    return issue


@router.delete("/compliance-issues/{issue_id}")
def delete_compliance_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(ComplianceIssue).filter(ComplianceIssue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Compliance issue not found")
    db.delete(issue)
    db.commit()
    return {"message": "Compliance issue deleted"}
