"""Maximum award rules, section 7."""

from __future__ import annotations
from decimal import Decimal

def cap_award(amount: Decimal, household_size: int) -> Decimal:
    """Return the award after the household maximum is applied.
    Implements errata E-3.
    """
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError('amount must be a non-negative Decimal')
    # Reject booleans; they are subclasses of int but are not valid household sizes.
    if type(household_size) is not int or not 1 <= household_size <= 8:
        raise ValueError('household_size must be an integer from 1 to 8')
    if household_size <= 2:
        maximum = Decimal("3200")
    elif household_size <= 4:
        maximum = Decimal("4400")
    else:
        maximum = Decimal("5600")
    return amount if amount < maximum else maximum
