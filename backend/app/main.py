from datetime import datetime
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .database import Base, SessionLocal, engine
from . import models

app = FastAPI(title="EcoSphere AI", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def seed_data(db: Session):
    if db.query(models.Department).first():
        return

    departments = [
        models.Department(name="Engineering", head="Asha Rao", score=84.1),
        models.Department(name="Manufacturing", head="John Lee", score=79.4),
        models.Department(name="HR", head="Nina Shah", score=88.7),
        models.Department(name="Finance", head="Ravi Verma", score=81.0),
    ]
    factors = [
        models.EmissionFactor(source="Diesel", factor=2.68, unit="kg CO₂/L", description="Fuel usage", status="Active"),
        models.EmissionFactor(source="Electricity", factor=0.82, unit="kg CO₂/kWh", description="Electricity consumption", status="Active"),
    ]
    transactions = [
        models.CarbonTransaction(department="Manufacturing", source="Diesel", quantity=30, factor=2.68, emission=80.4, created_by="Admin", created_at=datetime(2026, 7, 12)),
        models.CarbonTransaction(department="Engineering", source="Electricity", quantity=540, factor=0.82, emission=442.8, created_by="Admin", created_at=datetime(2026, 7, 12)),
        models.CarbonTransaction(department="HR", source="Electricity", quantity=120, factor=0.82, emission=98.4, created_by="Admin", created_at=datetime(2026, 7, 12)),
    ]
    csr_activities = [
        models.CsrActivity(title="Beach Cleanup", description="Community cleanup", department="Engineering", points=50, category="Environment", max_participants=40, status="Active"),
        models.CsrActivity(title="Blood Donation", description="Annual blood donation drive", department="HR", points=45, category="Community", max_participants=25, status="Active"),
    ]
    participations = [
        models.EmployeeParticipation(employee_name="Raj", activity_title="Beach Cleanup", department="Engineering", status="Approved", proof_uploaded=True),
        models.EmployeeParticipation(employee_name="Priya", activity_title="Blood Donation", department="HR", status="Pending", proof_uploaded=False),
    ]
    challenges = [
        models.Challenge(title="Cycle to Work", xp=100, status="Active"),
        models.Challenge(title="Zero Plastic Week", xp=120, status="Active"),
    ]
    challenge_participations = [
        models.ChallengeParticipation(employee_name="Sana", challenge_title="Cycle to Work", progress=72, approved=True, xp=100),
        models.ChallengeParticipation(employee_name="Aman", challenge_title="Zero Plastic Week", progress=54, approved=False, xp=0),
    ]
    policies = [
        models.Policy(title="Code of Conduct", category="Governance"),
        models.Policy(title="AI Usage", category="Governance"),
    ]
    acknowledgements = [
        models.PolicyAcknowledgement(employee_name="Riya", policy_title="Code of Conduct"),
        models.PolicyAcknowledgement(employee_name="Karan", policy_title="AI Usage"),
    ]
    audits = [
        models.Audit(name="Q3 Sustainability Audit", department="Manufacturing", score=72.0, findings=3, result="Needs Attention"),
        models.Audit(name="HR Policy Review", department="HR", score=90.0, findings=1, result="Pass"),
    ]
    issues = [
        models.ComplianceIssue(issue="Late audit submission", owner="Operations", severity="High", due_date="2026-07-15", status="Open"),
        models.ComplianceIssue(issue="Missing policy proof", owner="HR", severity="Medium", due_date="2026-07-10", status="Open"),
    ]
    notifications = [
        models.Notification(title="New CSR proof uploaded", detail="Raj uploaded proof for Beach Cleanup", unread=True),
        models.Notification(title="Compliance issue escalated", detail="Operations issue is overdue", unread=True),
    ]
    scores = [
        models.DepartmentScore(department="Engineering", environmental=84, social=90, governance=72, overall=82.2),
        models.DepartmentScore(department="Manufacturing", environmental=74, social=81, governance=69, overall=74.8),
        models.DepartmentScore(department="HR", environmental=88, social=92, governance=78, overall=86.3),
        models.DepartmentScore(department="Finance", environmental=80, social=84, governance=75, overall=79.6),
    ]
    settings = [models.OrganizationSetting(auto_carbon_calculation=True, evidence_required=True, badge_auto_award=True, notification_enabled=True)]

    db.add_all(departments + factors + transactions + csr_activities + participations + challenges + challenge_participations + policies + acknowledgements + audits + issues + notifications + scores + settings)
    db.commit()


with SessionLocal() as db:
    seed_data(db)


@app.get("/api/overview")
def overview(db: Session = Depends(get_db)):
    departments = db.query(models.Department).count()
    factors = db.query(models.EmissionFactor).count()
    csr = db.query(models.CsrActivity).count()
    issues = db.query(models.ComplianceIssue).count()
    challenges = db.query(models.Challenge).filter(models.Challenge.status == "Active").count()
    participations = db.query(models.EmployeeParticipation).filter(models.EmployeeParticipation.status == "Approved").count()
    policies = db.query(models.PolicyAcknowledgement).count()
    rewards = db.query(models.ChallengeParticipation).filter(models.ChallengeParticipation.approved).count()
    organization_score = round(sum(item.overall for item in db.query(models.DepartmentScore).all()) / max(1, db.query(models.DepartmentScore).count()), 1)

    return {
        "overall_esg": organization_score,
        "carbon_emitted": 640.0,
        "csr_activities": csr,
        "compliance_issues": issues,
        "active_challenges": challenges,
        "active_employees": participations + 5,
        "policies_accepted": policies,
        "rewards_redeemed": rewards,
        "departments": departments,
        "emission_factors": factors,
    }


@app.get("/api/environmental")
def environmental(db: Session = Depends(get_db)):
    factors = db.query(models.EmissionFactor).all()
    transactions = db.query(models.CarbonTransaction).all()
    scores = db.query(models.DepartmentScore).all()
    return {
        "factors": [
            {
                "id": factor.id,
                "source": factor.source,
                "factor": factor.factor,
                "unit": factor.unit,
                "description": factor.description,
                "status": factor.status,
            }
            for factor in factors
        ],
        "transactions": [
            {
                "id": transaction.id,
                "department": transaction.department,
                "source": transaction.source,
                "quantity": transaction.quantity,
                "factor": transaction.factor,
                "emission": transaction.emission,
                "created_by": transaction.created_by,
                "created_at": transaction.created_at,
            }
            for transaction in transactions
        ],
        "scores": [
            {
                "department": score.department,
                "environmental": score.environmental,
                "overall": score.overall,
            }
            for score in scores
        ],
        "goal": {"target": 1000, "current": 640, "progress": 64},
    }


@app.get("/api/social")
def social(db: Session = Depends(get_db)):
    activities = db.query(models.CsrActivity).all()
    participations = db.query(models.EmployeeParticipation).all()
    return {
        "activities": [
            {
                "id": activity.id,
                "title": activity.title,
                "description": activity.description,
                "department": activity.department,
                "points": activity.points,
                "category": activity.category,
                "max_participants": activity.max_participants,
                "status": activity.status,
            }
            for activity in activities
        ],
        "participations": [
            {
                "employee_name": item.employee_name,
                "activity_title": item.activity_title,
                "department": item.department,
                "status": item.status,
                "proof_uploaded": item.proof_uploaded,
            }
            for item in participations
        ],
        "training": [
            {"title": "Cyber Security", "completion": 86},
            {"title": "AI Ethics", "completion": 72},
            {"title": "Workplace Safety", "completion": 91},
        ],
        "diversity": {"male": 58, "female": 34, "others": 8},
    }


@app.get("/api/governance")
def governance(db: Session = Depends(get_db)):
    policies = db.query(models.Policy).all()
    acknowledgements = db.query(models.PolicyAcknowledgement).all()
    audits = db.query(models.Audit).all()
    issues = db.query(models.ComplianceIssue).all()
    return {
        "policies": [
            {"id": policy.id, "title": policy.title, "category": policy.category}
            for policy in policies
        ],
        "acknowledgements": [
            {"employee_name": item.employee_name, "policy_title": item.policy_title}
            for item in acknowledgements
        ],
        "audits": [
            {"name": audit.name, "department": audit.department, "score": audit.score, "findings": audit.findings, "result": audit.result}
            for audit in audits
        ],
        "compliance_issues": [
            {
                "issue": issue.issue,
                "owner": issue.owner,
                "severity": issue.severity,
                "due_date": issue.due_date,
                "status": issue.status,
            }
            for issue in issues
        ],
    }


@app.get("/api/gamification")
def gamification(db: Session = Depends(get_db)):
    challenges = db.query(models.Challenge).all()
    participations = db.query(models.ChallengeParticipation).all()
    return {
        "challenges": [
            {"title": challenge.title, "xp": challenge.xp, "status": challenge.status}
            for challenge in challenges
        ],
        "participations": [
            {
                "employee_name": item.employee_name,
                "challenge_title": item.challenge_title,
                "progress": item.progress,
                "approved": item.approved,
                "xp": item.xp,
            }
            for item in participations
        ],
        "xp_rules": {"csr": 50, "challenge": 100, "policy": 20, "audit": 30},
        "badges": [
            {"xp": 100, "name": "Eco Starter"},
            {"xp": 250, "name": "Green Warrior"},
            {"xp": 500, "name": "Earth Guardian"},
            {"xp": 1000, "name": "Planet Hero"},
        ],
        "rewards": [
            {"name": "Coffee Coupon", "cost": 150},
            {"name": "Movie Ticket", "cost": 250},
            {"name": "Amazon Voucher", "cost": 500},
        ],
        "leaderboard": [
            {"name": "Raj", "department": "Engineering", "xp": 890, "badge": "Planet Hero"},
            {"name": "Priya", "department": "HR", "xp": 760, "badge": "Earth Guardian"},
            {"name": "Aman", "department": "Manufacturing", "xp": 620, "badge": "Green Warrior"},
        ],
    }


@app.get("/api/insights")
def insights():
    return {
        "items": [
            "Carbon emission increased by 18% compared to last month.",
            "HR participation dropped 25%.",
            "Three compliance issues are overdue.",
            "Manufacturing exceeded the carbon target.",
        ],
        "recommendations": [
            "Switch to LED lighting to reduce emissions.",
            "Launch a tree plantation drive to improve social score.",
            "Resolve overdue audits to improve governance score.",
        ],
    }


@app.get("/api/notifications")
def notifications(db: Session = Depends(get_db)):
    items = db.query(models.Notification).all()
    return {"items": [{"title": item.title, "detail": item.detail, "unread": item.unread} for item in items]}


@app.get("/api/reports")
def reports():
    return {
        "formats": ["PDF", "CSV", "Excel"],
        "filters": ["Department", "Employee", "Date", "Challenge", "Category"],
        "sections": ["Environmental", "Social", "Governance", "Summary", "Custom"],
    }
