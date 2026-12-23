"""Eligibility module implementing is_eligible per 01-eligibility.md."""

from __future__ import annotations

def is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool:
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        raise ValueError("age must be a non‑negative integer")
    if not isinstance(annual_income, int) or isinstance(annual_income, bool) or annual_income < 0:
        raise ValueError("annual_income must be a non‑negative integer")
    if not isinstance(has_children, bool):
        raise ValueError("has_children must be a bool")
    if dwelling not in {"house", "bungalow", "flat", "caravan"}:
        raise ValueError("dwelling must be one of 'house', 'bungalow', 'flat', 'caravan'")

    # Condition (a): age >= 65
    if age >= 65:
        return True

    # Caravan restriction: only condition (a) applies
    if dwelling == "caravan":
        return False

    # Condition (b): income <= 25,000
    if annual_income <= 25_000:
        return True

    # Condition (c): has_children and income <= 32,000
    if has_children and annual_income <= 32_000:
        return True

    return False
