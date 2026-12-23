"""Rounding rules, section 9."""

from decimal import Decimal, ROUND_HALF_UP


def round_award(amount):
    """Round an award to a multiple of five pounds."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    # Compute remainder modulo 5
    remainder = amount % Decimal("5")
    # Determine rounding direction per errata: half-way (2.5) rounds down
    if remainder <= Decimal("2.5"):
        # half-way (2.5) rounds down per errata
        rounded = amount - remainder
    else:
        # remainder greater than half rounds up to next multiple of 5
        rounded = amount + (Decimal("5") - remainder)
    return rounded
