"""Instalment plan rules, section 12 with corrected final instalment calculation."""

from __future__ import annotations
from decimal import Decimal, ROUND_FLOOR

def instalments(total: Decimal, months: int) -> list[Decimal]:
    if not isinstance(total, Decimal) or not total.is_finite() or total < 0:
        raise ValueError("total must be a non-negative Decimal")
    if not isinstance(months, int) or isinstance(months, bool) or not 1 <= months <= 12:
        raise ValueError("months must be an integer from 1 to 12 inclusive")
    if total < months:
        raise ValueError("total is too small for the number of months")
    # First months-1 instalments: floor to whole pound
    each = (total / months).quantize(Decimal("1"), rounding=ROUND_FLOOR)
    if months == 1:
        return [total]
    earlier = each * (months - 1)
    last = total - earlier
    return [each] * (months - 1) + [last]
