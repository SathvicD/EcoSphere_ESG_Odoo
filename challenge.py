"""
challenge.py
------------
- Challenges
- XP
- Rewards
- Badges
"""

from datetime import datetime
from typing import Optional, List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import (
    Challenge, ChallengeParticipation, Badge, EmployeeBadge,
    Reward, RewardRedemption, Employee
)
from app.auth import get_current_user
from app.utils import calculate_level

router = APIRouter(prefix="/api/challenges", tags=["Challenges"])


# ---------------------------------------------------------------------
# SCHEMAS
# ---------------------------------------------------------------------

class ChallengeCreate(BaseModel):
    title: str
    description: Optional[str] = None
    category: str          # 'E', 'S', or 'G'
    xp_reward: Optional[int] = 10
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ChallengeOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    category: str
    xp_reward: int
    start_date: datetime
    end_date: Optional[datetime]
    status: str

    class Config:
        from_attributes = True


class ChallengeParticipationOut(BaseModel):
    id: int
    employee_id: int
    challenge_id: int
    status: str
    xp_earned: int
    joined_at: datetime
    completed_at: Optional[datetime]

    class Config:
        from_attributes = True


class BadgeCreate(BaseModel):
    name: str
    description: Optional[str] = None
    icon_url: Optional[str] = None
    xp_threshold: Optional[int] = 0


class BadgeOut(BaseModel):
    id: int
    name: str
    description: Optional[str]
    icon_url: Optional[str]
    xp_threshold: int

    class Config:
        from_attributes = True


class RewardCreate(BaseModel):
    title: str
    description: Optional[str] = None
    xp_cost: int
    stock: Optional[int] = 0


class RewardOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    xp_cost: int
    stock: int
    is_active: bool

    class Config:
        from_attributes = True


class RewardRedemptionOut(BaseModel):
    id: int
    employee_id: int
    reward_id: int
    redeemed_at: datetime
    status: str

    class Config:
        from_attributes = True


# ---------------------------------------------------------------------
# CHALLENGES
# ---------------------------------------------------------------------

@router.post("/", response_model=ChallengeOut)
def create_challenge(payload: ChallengeCreate, db: Session = Depends(get_db)):
    challenge = Challenge(
        title=payload.title,
        description=payload.description,
        category=payload.category,
        xp_reward=payload.xp_reward or 10,
        start_date=payload.start_date or datetime.utcnow(),
        end_date=payload.end_date,
    )
    db.add(challenge)
    db.commit()
    db.refresh(challenge)
    return challenge


@router.get("/", response_model=List[ChallengeOut])
def list_challenges(status: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Challenge)
    if status:
        query = query.filter(Challenge.status == status)
    return query.order_by(Challenge.start_date.desc()).all()


@router.delete("/{challenge_id}")
def delete_challenge(challenge_id: int, db: Session = Depends(get_db)):
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")
    db.delete(challenge)
    db.commit()
    return {"message": "Challenge deleted"}


@router.post("/{challenge_id}/join", response_model=ChallengeParticipationOut)
def join_challenge(
    challenge_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")

    existing = (
        db.query(ChallengeParticipation)
        .filter(
            ChallengeParticipation.challenge_id == challenge_id,
            ChallengeParticipation.employee_id == current_user.id,
        )
        .first()
    )
    if existing:
        raise HTTPException(status_code=400, detail="Already joined this challenge")

    participation = ChallengeParticipation(
        employee_id=current_user.id,
        challenge_id=challenge_id,
    )
    db.add(participation)
    db.commit()
    db.refresh(participation)
    return participation


@router.post("/{challenge_id}/complete", response_model=ChallengeParticipationOut)
def complete_challenge(
    challenge_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    """Marks a challenge as completed for the current user and awards XP."""
    challenge = db.query(Challenge).filter(Challenge.id == challenge_id).first()
    if not challenge:
        raise HTTPException(status_code=404, detail="Challenge not found")

    participation = (
        db.query(ChallengeParticipation)
        .filter(
            ChallengeParticipation.challenge_id == challenge_id,
            ChallengeParticipation.employee_id == current_user.id,
        )
        .first()
    )
    if not participation:
        raise HTTPException(status_code=400, detail="Join the challenge before completing it")
    if participation.status == "completed":
        raise HTTPException(status_code=400, detail="Challenge already completed")

    participation.status = "completed"
    participation.xp_earned = challenge.xp_reward
    participation.completed_at = datetime.utcnow()

    # Award XP + recalculate level
    current_user.total_xp += challenge.xp_reward
    current_user.level = calculate_level(current_user.total_xp)

    db.commit()
    db.refresh(participation)

    _check_and_award_badges(db, current_user)

    return participation


@router.get("/my-progress", response_model=List[ChallengeParticipationOut])
def my_challenge_progress(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    return (
        db.query(ChallengeParticipation)
        .filter(ChallengeParticipation.employee_id == current_user.id)
        .all()
    )


# ---------------------------------------------------------------------
# BADGES
# ---------------------------------------------------------------------

def _check_and_award_badges(db: Session, employee: Employee):
    """Auto-award any badge whose xp_threshold the employee now qualifies for."""
    eligible_badges = db.query(Badge).filter(Badge.xp_threshold <= employee.total_xp).all()
    for badge in eligible_badges:
        already_has = (
            db.query(EmployeeBadge)
            .filter(EmployeeBadge.employee_id == employee.id, EmployeeBadge.badge_id == badge.id)
            .first()
        )
        if not already_has:
            db.add(EmployeeBadge(employee_id=employee.id, badge_id=badge.id))
    db.commit()


@router.post("/badges", response_model=BadgeOut)
def create_badge(payload: BadgeCreate, db: Session = Depends(get_db)):
    badge = Badge(**payload.dict())
    db.add(badge)
    db.commit()
    db.refresh(badge)
    return badge


@router.get("/badges", response_model=List[BadgeOut])
def list_badges(db: Session = Depends(get_db)):
    return db.query(Badge).all()


@router.get("/badges/me", response_model=List[BadgeOut])
def my_badges(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    return (
        db.query(Badge)
        .join(EmployeeBadge, EmployeeBadge.badge_id == Badge.id)
        .filter(EmployeeBadge.employee_id == current_user.id)
        .all()
    )


# ---------------------------------------------------------------------
# REWARDS
# ---------------------------------------------------------------------

@router.post("/rewards", response_model=RewardOut)
def create_reward(payload: RewardCreate, db: Session = Depends(get_db)):
    reward = Reward(**payload.dict())
    db.add(reward)
    db.commit()
    db.refresh(reward)
    return reward


@router.get("/rewards", response_model=List[RewardOut])
def list_rewards(db: Session = Depends(get_db)):
    return db.query(Reward).filter(Reward.is_active == True).all()  # noqa: E712


@router.post("/rewards/{reward_id}/redeem", response_model=RewardRedemptionOut)
def redeem_reward(
    reward_id: int,
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    reward = db.query(Reward).filter(Reward.id == reward_id).first()
    if not reward or not reward.is_active:
        raise HTTPException(status_code=404, detail="Reward not found or inactive")
    if reward.stock <= 0:
        raise HTTPException(status_code=400, detail="Reward out of stock")
    if current_user.total_xp < reward.xp_cost:
        raise HTTPException(status_code=400, detail="Not enough XP to redeem this reward")

    current_user.total_xp -= reward.xp_cost
    reward.stock -= 1

    redemption = RewardRedemption(employee_id=current_user.id, reward_id=reward_id)
    db.add(redemption)
    db.commit()
    db.refresh(redemption)
    return redemption


@router.get("/rewards/redemptions/me", response_model=List[RewardRedemptionOut])
def my_redemptions(
    db: Session = Depends(get_db),
    current_user: Employee = Depends(get_current_user),
):
    return (
        db.query(RewardRedemption)
        .filter(RewardRedemption.employee_id == current_user.id)
        .all()
    )
