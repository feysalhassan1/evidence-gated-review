"""Maximum award rules, section 7 with errata applied."""

from __future__ import annotations
from decimal import Decimal

def cap_award(amount: Decimal, household_size: int) -> Decimal:
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    if not isinstance(household_size, int) or isinstance(household_size, bool) or not 1 <= household_size <= 8:
        raise ValueError("household_size must be an integer from 1 to 8 inclusive")
    if household_size <= 2:
        max_amt = Decimal("3200")
    elif household_size <= 4:
        max_amt = Decimal("4400")
    else:
        max_amt = Decimal("5600")
    return amount if amount <= max_amt else max_amt
