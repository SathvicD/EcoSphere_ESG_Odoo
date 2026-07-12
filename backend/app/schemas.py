from typing import List, Optional
from pydantic import BaseModel


class OverviewResponse(BaseModel):
    overall_esg: float
    carbon_emitted: float
    csr_activities: int
    compliance_issues: int
    active_challenges: int
    active_employees: int
    policies_accepted: int
    rewards_redeemed: int


class DepartmentScoreOut(BaseModel):
    department: str
    environmental: float
    social: float
    governance: float
    overall: float
