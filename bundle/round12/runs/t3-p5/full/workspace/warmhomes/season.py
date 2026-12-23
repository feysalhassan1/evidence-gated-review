"""Winter uplift rules, section 8."""

from __future__ import annotations
from decimal import Decimal

def season_uplift(amount: Decimal, month: int) -> Decimal:
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    if not isinstance(month, int) or isinstance(month, bool) or not 1 <= month <= 12:
        raise ValueError("month must be an integer from 1 to 12 inclusive")
    if month in (11, 12, 1, 2):
        return amount * Decimal("1.1")
    return amount
