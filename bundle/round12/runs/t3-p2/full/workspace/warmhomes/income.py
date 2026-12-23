"""Assessed income rules, section 2."""

from __future__ import annotations

def assessed_income(annual_income: int, savings: int, dependants: int) -> int:
    """Return the assessed income in whole pounds.

    Implements 02-income.md with errata E-1 (savings threshold £10,000).
    """
    # Reject bools which are subclasses of int
    if not isinstance(annual_income, int) or isinstance(annual_income, bool) or annual_income < 0:
        raise ValueError('annual_income must be a non-negative int')
    if not isinstance(savings, int) or isinstance(savings, bool) or savings < 0:
        raise ValueError('savings must be a non-negative int')
    if not isinstance(dependants, int) or isinstance(dependants, bool) or not 0 <= dependants <= 7:
        raise ValueError('dependants must be an integer from 0 to 7')

    tariff = 0
    # Errata: threshold £10,000, rate £26 per complete £500 above.
    if savings > 10_000:
        tariff = 26 * ((savings - 10_000) // 500)
    # Dependant deduction £2,400 each.
    result = annual_income + tariff - 2400 * dependants
    return max(result, 0)
