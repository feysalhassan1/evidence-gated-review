"""Rounding rules, section 9 with errata applied (halfway rounds down)."""

from __future__ import annotations
from decimal import Decimal, ROUND_HALF_UP

def round_award(amount: Decimal) -> Decimal:
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    # Determine remainder modulo 5
    five = Decimal("5")
    remainder = amount % five
    half = Decimal("2.5")
    if remainder == half:
        # Halfway case rounds down per errata
        rounded = amount - half
    elif remainder < half:
        rounded = amount - remainder
    else:
        rounded = amount + (five - remainder)
    # Ensure result has no fractional pence (multiple of 5)
    return rounded.quantize(Decimal('1'), rounding=ROUND_HALF_UP) * Decimal('1')
