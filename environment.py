"""
environment.py
---------------
- Carbon transactions
- Emission factors
- ESG goals

Follows the simple pattern: React -> this router -> database.py -> MySQL
No repository/service layer needed for the hackathon.
"""

from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models import CarbonTransaction, EmissionFactor, ESGGoal, Employee
from app.auth import get_current_user
from app.utils import calculate_co2, format_date

router = APIRouter(prefix="/api/environment", tags=["Environment"])


# ---------------------------------------------------------------------
# SCHEMAS
# ---------------------------------------------------------------------

class EmissionFactorCreate(BaseModel):
    category: str
    unit: str
    factor_value: float
    description: Optional[str] = None


class EmissionFactorOut(EmissionFactorCreate):
    id: int

    class Config:
        from_attributes = True


class CarbonTransactionCreate(BaseModel):
    category: str
    quantity: float
    unit: str
    emission_factor_id: Optional[int] = None
    date: Optional[datetime] = None


class CarbonTransactionOut(BaseModel):
    id: int
    employee_id: int
    category: str
    quantity: float
    unit: str
    co2_emitted: float
    date: datetime

    class Config:
        from_attributes = True


class ESGGoalCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: str          # 'E', 'S', or 'G'
    target_value: float
    current_value: Optional[float] = 0.0
    deadline: Optional[datetime] = None


class ESGGoalUpdate(BaseModel):
    current_value: Optional[float] = None
    status: Optional[str] = None


class ESGGoalOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    category: str
    target_value: float
    current_value: float
    deadline: Optional[datetime]
    status: str

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------
# EMISSION FACTORS
# ---------------------------------------------------------------------

@router.post("/emission-factors", response_model=EmissionFactorOut)
def create_emission_factor(payload: EmissionFactorCreate, db: Session = Depends(get_db)):
    factor = EmissionFactor(**payload.dict())
    db.add(factor)
    db.commit()
    db.refresh(factor)
    return factor


@router.get("/emission-factors", response_model=List[EmissionFactorOut])
def list_emission_factors(db: Session = Depends(get_db)):
    return db.query(EmissionFactor).all()


# ---------------------------------------------------------------------
# CARBON TRANSACTIONS
# ---------------------------------------------------------------------

@router.post("/transactions", response_model=CarbonTransactionOut)
def create_transaction(
    payload: CarbonTransactionCreate,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    co2 = 0.0
    if payload.emission_factor_id:
        factor = db.query(EmissionFactor).filter(EmissionFactor.id == payload.emission_factor_id).first()
        if not factor:
            raise HTTPException(status_code=404, detail="Emission factor not found")
        co2 = calculate_co2(payload.quantity, factor.factor_value)

    transaction = CarbonTransaction(
        employee_id=current_user.id,
        category=payload.category,
        quantity=payload.quantity,
        unit=payload.unit,
        emission_factor_id=payload.emission_factor_id,
        co2_emitted=co2,
        date=payload.date or datetime.utcnow(),
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.get("/transactions", response_model=List[CarbonTransactionOut])
def list_transactions(
    employee_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    query = db.query(CarbonTransaction)
    if employee_id:
        query = query.filter(CarbonTransaction.employee_id == employee_id)
    return query.order_by(CarbonTransaction.date.desc()).all()


@router.get("/transactions/me", response_model=List[CarbonTransactionOut])
def my_transactions(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    return (
        db.query(CarbonTransaction)
        .filter(CarbonTransaction.employee_id == current_user.id)
        .order_by(CarbonTransaction.date.desc())
        .all()
    )


@router.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db)):
    transaction = db.query(CarbonTransaction).filter(CarbonTransaction.id == transaction_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    db.delete(transaction)
    db.commit()
    return {"message": "Transaction deleted"}


@router.get("/total-emissions")
def total_emissions(db: Session = Depends(get_db)):
    """Total CO2 emitted across the whole organization (for dashboard)."""
    total = db.query(func.sum(CarbonTransaction.co2_emitted)).scalar() or 0.0
    return {"total_co2_kg": round(total, 2)}


# ---------------------------------------------------------------------
# ESG GOALS
# ---------------------------------------------------------------------

@router.post("/goals", response_model=ESGGoalOut)
def create_goal(payload: ESGGoalCreate, db: Session = Depends(get_db)):
    goal = ESGGoal(**payload.dict())
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


@router.get("/goals", response_model=List[ESGGoalOut])
def list_goals(db: Session = Depends(get_db)):
    return db.query(ESGGoal).all()


@router.patch("/goals/{goal_id}", response_model=ESGGoalOut)
def update_goal(goal_id: int, payload: ESGGoalUpdate, db: Session = Depends(get_db)):
    goal = db.query(ESGGoal).filter(ESGGoal.id == goal_id).first()
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")

    if payload.current_value is not None:
        goal.current_value = payload.current_value
    if payload.status is not None:
        goal.status = payload.status

    db.commit()
    db.refresh(goal)
    return goal


@router.delete("/goals/{goal_id}")
def delete_goal(goal_id: int, db: Session = Depends(get_db)):
    goal = db.query(ESGGoal).filter(ESGGoal.id == goal_id).first()
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    db.delete(goal)
    db.commit()
    return {"message": "Goal deleted"}
