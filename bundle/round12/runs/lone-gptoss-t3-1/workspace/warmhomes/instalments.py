"""Instalment plan rules, section 12."""

from decimal import Decimal, ROUND_FLOOR


def instalments(total, months):
    """Return a plan of monthly instalments adding up to total."""
    if not isinstance(total, Decimal) or not total.is_finite() or total < 0:
        raise ValueError("total must be a non-negative Decimal")
    if isinstance(months, bool) or not isinstance(months, int) or not 1 <= months <= 12:
        raise ValueError("months must be an integer from 1 to 12")
    if total < months:
        raise ValueError("total is too small for the number of months")
    each = (total / months).quantize(Decimal("1"), rounding=ROUND_FLOOR)
    # first months-1 instalments are the floor amount
    last = total - each * (months - 1)
    return [each] * (months - 1) + [last]
