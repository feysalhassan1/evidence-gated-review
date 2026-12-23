"""Winter uplift rules, section 8."""

from decimal import Decimal


def season_uplift(amount, month):
    """Return the award amount after any winter uplift."""
    if not isinstance(amount, Decimal) or not amount.is_finite() or amount < 0:
        raise ValueError("amount must be a non-negative Decimal")
    if isinstance(month, bool) or not isinstance(month, int) or not 1 <= month <= 12:
        raise ValueError("month must be an integer from 1 to 12")
    if month in (11, 12, 1, 2):
        return amount * Decimal("1.12")
    return amount
