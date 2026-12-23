"""Instalment plan rules, section 12."""

from __future__ import annotations
from decimal import Decimal, ROUND_FLOOR

def instalments(total: Decimal, months: int) -> list[Decimal]:
    """Return a list of monthly instalments that sum to ``total``.
    
    Implements 12-instalments.md.
    """
    if not isinstance(total, Decimal) or not total.is_finite() or total < 0:
        raise ValueError('total must be a non-negative Decimal')
    # Reject booleans; they are subclasses of int but are not valid month values.
    if type(months) is not int or not 1 <= months <= 12:
        raise ValueError('months must be an integer from 1 to 12')
    # Validate that total in whole pounds is at least months.
    if total < months:
        raise ValueError('total is too small for the number of months')
    each = (total / months).quantize(Decimal('1'), rounding=ROUND_FLOOR)
    last = total - each * (months - 1)
    return [each] * (months - 1) + [last]
