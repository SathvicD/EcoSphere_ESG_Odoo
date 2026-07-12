"""
utils.py
--------
Small helper functions used across the other modules:
- date formatting
- score / XP calculations
- level-up logic
"""

from datetime import datetime, date
from typing import Union


def format_date(value: Union[datetime, date, None], fmt: str = "%Y-%m-%d") -> str:
    """Format a datetime/date object into a string. Returns '' if None."""
    if value is None:
        return ""
    return value.strftime(fmt)


def calculate_co2(quantity: float, factor_value: float) -> float:
    """CO2 emitted (kg) = quantity of activity * emission factor."""
    return round(quantity * factor_value, 3)


def calculate_level(total_xp: int) -> int:
    """
    Simple leveling curve: every 100 XP = 1 level, minimum level 1.
    Level 1: 0-99 XP, Level 2: 100-199 XP, etc.
    """
    if total_xp < 0:
        total_xp = 0
    return (total_xp // 100) + 1


def xp_to_next_level(total_xp: int) -> int:
    """How much XP is needed to reach the next level."""
    current_level = calculate_level(total_xp)
    next_level_threshold = current_level * 100
    return max(next_level_threshold - total_xp, 0)


def calculate_esg_score(env_score: float, social_score: float, governance_score: float) -> float:
    """
    Overall ESG score as a simple weighted average.
    Weights can be tuned — equal weighting for the hackathon demo.
    """
    weights = {"environment": 0.34, "social": 0.33, "governance": 0.33}
    score = (
        env_score * weights["environment"]
        + social_score * weights["social"]
        + governance_score * weights["governance"]
    )
    return round(score, 2)


def percentage(part: float, whole: float) -> float:
    """Safe percentage calculation, avoids divide-by-zero."""
    if not whole:
        return 0.0
    return round((part / whole) * 100, 2)
