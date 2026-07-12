"""
social.py
---------
- CSR Activities
- Employee Participation
"""

from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import CSRActivity, EmployeeParticipation, Employee
from app.auth import get_current_user

router = APIRouter(prefix="/api/social", tags=["Social"])


# ---------------------------------------------------------------------
# SCHEMAS
# ---------------------------------------------------------------------

class CSRActivityCreate(BaseModel):
    title: str
    description: Optional[str] = None
    activity_date: datetime
    location: Optional[str] = None
    max_participants: Optional[int] = 0


class CSRActivityOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    activity_date: datetime
    location: Optional[str]
    organizer_id: Optional[int]
    max_participants: int
    status: str

    class Config:
        from_attributes = True


class ParticipationCreate(BaseModel):
    hours_contributed: Optional[float] = 0.0


class ParticipationOut(BaseModel):
    id: int
    employee_id: int
    activity_id: int
    hours_contributed: float
    joined_at: datetime

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------
# CSR ACTIVITIES
# ---------------------------------------------------------------------

@router.post("/activities", response_model=CSRActivityOut)
def create_activity(
    payload: CSRActivityCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    activity = CSRActivity(
        organizer_id=current_user.id,
        **payload.dict(),
    )
    db.add(activity)
    db.commit()
    db.refresh(activity)
    return activity


@router.get("/activities", response_model=List[CSRActivityOut])
def list_activities(status: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(CSRActivity)
    if status:
        query = query.filter(CSRActivity.status == status)
    return query.order_by(CSRActivity.activity_date.desc()).all()


@router.get("/activities/{activity_id}", response_model=CSRActivityOut)
def get_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(CSRActivity).filter(CSRActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    return activity


@router.delete("/activities/{activity_id}")
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(CSRActivity).filter(CSRActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    db.delete(activity)
    db.commit()
    return {"message": "Activity deleted"}


# ---------------------------------------------------------------------
# PARTICIPATION
# ---------------------------------------------------------------------

@router.post("/activities/{activity_id}/join", response_model=ParticipationOut)
def join_activity(
    activity_id: int,
    payload: ParticipationCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    activity = db.query(CSRActivity).filter(CSRActivity.id == activity_id).first()
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")

    existing = (
        db.query(EmployeeParticipation)
        .filter(
            EmployeeParticipation.activity_id == activity_id,
            EmployeeParticipation.employee_id == current_user.id,
        )
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Already joined this activity")

    participation = EmployeeParticipation(
        employee_id=current_user.id,
        activity_id=activity_id,
        hours_contributed=payload.hours_contributed or 0.0,
    )
    db.add(participation)
    db.commit()
    db.refresh(participation)
    return participation


@router.get("/activities/{activity_id}/participants", response_model=List[ParticipationOut])
def list_participants(activity_id: int, db: Session = Depends(get_db)):
    return (
        db.query(EmployeeParticipation)
        .filter(EmployeeParticipation.activity_id == activity_id)
        .all()
    )


@router.get("/participation/me", response_model=List[ParticipationOut])
def my_participation(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    return (
        db.query(EmployeeParticipation)
        .filter(EmployeeParticipation.employee_id == current_user.id)
        .all()
    )


@router.get("/total-volunteer-hours")
def total_volunteer_hours(db: Session = Depends(get_db)):
    """Sum of all hours contributed org-wide (for dashboard)."""
    from sqlalchemy import func
    total = db.query(func.sum(EmployeeParticipation.hours_contributed)).scalar() or 0.0
    return {"total_hours": round(total, 2)}
