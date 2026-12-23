"""Rounding rules, section 9."""

from decimal import Decimal, ROUND_HALF_UP


def round_award(amount):
    """Round an award to a multiple of five pounds."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    remainder = amount % Decimal('5')
    lower = amount - remainder
    if remainder == Decimal('2.5'):
        # half-way case rounds down per errata
        return lower
    # otherwise round to nearest multiple of 5
    if remainder < Decimal('2.5'):
        return lower
    else:
        return lower + Decimal('5')
    return steps * Decimal("5")
