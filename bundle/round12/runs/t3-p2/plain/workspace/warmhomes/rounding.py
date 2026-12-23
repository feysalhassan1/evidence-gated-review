"""Rounding rules, section 9."""

from __future__ import annotations
from decimal import Decimal, ROUND_HALF_UP

def round_award(amount: Decimal) -> Decimal:
    """Round an award to a multiple of £5.
    
    Implements errata E-4: a halfway value (remainder exactly £2.5) rounds down.
    """
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError('amount must be a non-negative Decimal')
    remainder = amount % Decimal('5')
    if remainder == Decimal('2.5'):
        # Round down to lower multiple
        return amount - remainder
    # Otherwise round to nearest multiple, half up
    steps = (amount / Decimal('5')).quantize(Decimal('1'), rounding=ROUND_HALF_UP)
    return steps * Decimal('5')
