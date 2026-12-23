"""Assessed income rules, section 2 with errata applied."""

from __future__ import annotations

def assessed_income(annual_income: int, savings: int, dependants: int) -> int:
    # Validate inputs
    if type(annual_income) is not int or annual_income < 0:
        raise ValueError("annual_income must be a non-negative integer")
    if type(savings) is not int or savings < 0:
        raise ValueError("savings must be a non-negative integer")
    if type(dependants) is not int or not 0 <= dependants <= 7:
        raise ValueError("dependants must be an integer from 0 to 7 inclusive")

    # Savings tariff (errata E-1): threshold 10,000, £26 per complete £500 above
    tariff = 0
    if savings > 10_000:
        tariff = 26 * ((savings - 10_000) // 500)

    # Dependant deduction
    deduction = 2_400 * dependants

    assessed = annual_income + tariff - deduction
    return max(assessed, 0)
