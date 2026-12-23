"""Assessed income rules, section 2."""


def assessed_income(annual_income: int, savings: int, dependants: int) -> int:
    """Return the assessed income in whole pounds.

    The savings tariff rule is overridden by errata E‑1: the threshold is £10,000
    and the tariff is £26 per complete £500 above that threshold.
    """
    if type(annual_income) is not int or annual_income < 0:
        raise ValueError("annual_income must be a non-negative integer")
    if type(savings) is not int or savings < 0:
        raise ValueError("savings must be a non-negative integer")
    if type(dependants) is not int or not (0 <= dependants <= 7):
        raise ValueError("dependants must be an integer from 0 to 7")
    tariff = 0
    if savings > 10000:
        tariff = 26 * ((savings - 10000) // 500)
    result = annual_income + tariff - 2400 * dependants
    return max(result, 0)
