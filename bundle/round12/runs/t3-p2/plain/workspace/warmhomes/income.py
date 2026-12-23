"""Assessed income rules, section 2."""

from __future__ import annotations

def assessed_income(annual_income: int, savings: int, dependants: int) -> int:
    """Return the assessed income in whole pounds.

    Implements 02-income.md with errata E-1 (savings threshold £10,000).
    """
    # Reject booleans; they are subclasses of int but are not valid inputs.
    if type(annual_income) is not int or annual_income < 0:
        raise ValueError('annual_income must be a non-negative int')
    if type(savings) is not int or savings < 0:
        raise ValueError('savings must be a non-negative int')
    if type(dependants) is not int or not 0 <= dependants <= 7:
        raise ValueError('dependants must be an integer from 0 to 7')

    tariff = 0
    # Errata: threshold £10,000, rate £26 per complete £500 above.
    if savings > 10_000:
        tariff = 26 * ((savings - 10_000) // 500)
    # Dependant deduction £2,400 each.
    result = annual_income + tariff - 2400 * dependants
    return max(result, 0)
