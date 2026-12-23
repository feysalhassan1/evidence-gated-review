"""Indexation rules, section 13."""

from decimal import Decimal, ROUND_HALF_UP

_FACTORS = {
    2027: Decimal("1.04"),
    2028: Decimal("1.03"),
    2029: Decimal("1.02"),
    2030: Decimal("1.02"),
}


def indexed_award(amount, from_year, to_year):
    """Return an award after annual uplifts between two scheme years."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    for year in (from_year, to_year):
        if isinstance(year, bool) or not isinstance(year, int):
            raise ValueError("years must be integers")
    if not 2026 <= from_year <= 2030 or not 2026 <= to_year <= 2030 or to_year < from_year:
        raise ValueError("years must run from 2026 to 2030 with to_year not before from_year")
    value = amount
    for year in range(from_year + 1, to_year + 1):
        value = value * _FACTORS[year]
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
