"""Assessed income rules, section 2."""


def assessed_income(annual_income: int, savings: int, dependants: int) -> int:
    """Return the assessed income in whole pounds.

    Implements section 2 with errata E‑1 (savings threshold £10,000).
    """
    if not isinstance(annual_income, int) or isinstance(annual_income, bool) or annual_income < 0:
        raise ValueError("annual_income must be a non‑negative integer")
    if not isinstance(savings, int) or isinstance(savings, bool) or savings < 0:
        raise ValueError("savings must be a non‑negative integer")
    if not isinstance(dependants, int) or isinstance(dependants, bool) or not (0 <= dependants <= 7):
        raise ValueError("dependants must be an integer from 0 to 7")

    # Savings tariff per errata E‑1: threshold £10,000
    tariff = 0
    if savings > 10_000:
        tariff = 26 * ((savings - 10_000) // 500)

    result = annual_income + tariff - 2400 * dependants
    return max(result, 0)
