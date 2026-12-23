"""Eligibility rules, section 1."""

from typing import Literal


def is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool:
    """Return True when an applicant is eligible for the grant.

    Implements section 1 of the rules (including caravan restriction).
    """
    # Validate inputs
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        raise ValueError("age must be a non‑negative integer")
    if not isinstance(annual_income, int) or isinstance(annual_income, bool) or annual_income < 0:
        raise ValueError("annual_income must be a non‑negative integer")
    if dwelling not in {"house", "bungalow", "flat", "caravan"}:
        raise ValueError("dwelling must be one of 'house', 'bungalow', 'flat', 'caravan'")

    # Conditions (a), (b), (c)
    cond_a = age >= 65
    cond_b = annual_income <= 25_000
    cond_c = has_children and annual_income <= 32_000

    if dwelling == "caravan":
        return cond_a
    return cond_a or cond_b or cond_c
