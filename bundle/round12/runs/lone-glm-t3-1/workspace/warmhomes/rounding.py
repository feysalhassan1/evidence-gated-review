"""Rounding rules, section 9."""

from decimal import Decimal, ROUND_HALF_DOWN


def round_award(amount):
    """Round an award to a multiple of five pounds."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    steps = (amount / Decimal("5")).quantize(Decimal("1"), rounding=ROUND_HALF_DOWN)
    return steps * Decimal("5")
