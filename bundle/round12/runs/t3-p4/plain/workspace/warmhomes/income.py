"""Assessed income rules, section 2."""


def assessed_income(annual_income, savings, dependants):
    """Return the assessed income in whole pounds."""
    if isinstance(annual_income, bool) or not isinstance(annual_income, int) or annual_income < 0:
        raise ValueError("annual_income must be a non-negative integer")
    if isinstance(savings, bool) or not isinstance(savings, int) or savings < 0:
        raise ValueError("savings must be a non-negative integer")
    if isinstance(dependants, bool) or not isinstance(dependants, int) or not 0 <= dependants <= 7:
        raise ValueError("dependants must be an integer from 0 to 7")
    tariff = 0
    if savings > 10000:
        tariff = 26 * ((savings - 10000) // 500)
    result = annual_income + tariff - 2400 * dependants
    if result < 0:
        return 0
    return result
