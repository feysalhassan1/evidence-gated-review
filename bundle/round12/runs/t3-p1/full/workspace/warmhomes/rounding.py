"""Rounding rules, section 9."""

from decimal import Decimal, ROUND_HALF_UP


def round_award(amount):
    """Round an award to a multiple of five pounds."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    # Determine the nearest multiple of £5, rounding down on an exact half (£2.5)
    five = Decimal("5")
    base = (amount // five) * five
    remainder = amount - base
    half = Decimal("2.5")
    if remainder == half:
        # Errata E‑4: round down on exact half-way
        return base
    if remainder < half:
        return base
    return base + five
