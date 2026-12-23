"""Rounding rules, section 9."""

from decimal import Decimal


def round_award(amount):
    """Round an award to a multiple of five pounds."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    remainder = (amount % Decimal("5")).normalize()
    half = Decimal("2.5")
    if remainder == half:
        # Errata E‑4: round down on exact half‑way
        rounded = amount - remainder
    elif remainder < half:
        rounded = amount - remainder
    else:
        rounded = amount + (Decimal("5") - remainder)
    return rounded.quantize(Decimal("1"))
