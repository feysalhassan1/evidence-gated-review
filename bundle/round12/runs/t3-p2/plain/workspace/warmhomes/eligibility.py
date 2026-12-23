"""Eligibility rules, section 1."""

from __future__ import annotations

def is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool:
    """Return True when an applicant is eligible for the grant.

    Parameters match the rules in 01-eligibility.md.
    """
    # Validate inputs
    # Reject booleans, which are subclasses of int, because the spec requires
    # "integer of 0 or more" and treats non‑int values as errors.
    if type(age) is not int or age < 0:
        raise ValueError('age must be a non-negative int')
    if type(annual_income) is not int or annual_income < 0:
        raise ValueError('annual_income must be a non-negative int')
    if not isinstance(has_children, bool):
        raise ValueError('has_children must be bool')
    if dwelling not in {"house", "bungalow", "flat", "caravan"}:
        raise ValueError('dwelling must be one of "house", "bungalow", "flat", "caravan"')

    # Eligibility conditions
    cond_a = age >= 65
    cond_b = annual_income <= 25000
    cond_c = has_children and annual_income <= 32000

    if dwelling == "caravan":
        return cond_a
    return cond_a or cond_b or cond_c
