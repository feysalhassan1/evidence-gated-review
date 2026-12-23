"""Winter uplift rules, section 8."""

from __future__ import annotations
from decimal import Decimal

def season_uplift(amount: Decimal, month: int) -> Decimal:
    """Return the award amount after any winter uplift.
    
    Months 11,12,1,2 receive a 10% uplift (factor 1.1).
    """
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError('amount must be a non-negative Decimal')
    # Reject booleans; they are subclasses of int but are not valid month values.
    if type(month) is not int or not 1 <= month <= 12:
        raise ValueError('month must be an integer from 1 to 12')
    if month in (11, 12, 1, 2):
        return amount * Decimal('1.1')
    return amount
