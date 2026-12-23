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

    # Section 12.3: each of the first months‑1 instalments is the floor of the
    # exact division (rounded down to whole pounds). The final instalment makes
    # the sum equal to the total and may contain pence.
    each = (total / months).quantize(Decimal("1"), rounding=ROUND_FLOOR)
    last = total - each * (months - 1)
    # When months is 1 the list comprehension yields an empty list and the
    # single instalment is the total itself, matching the specification.
    return [each] * (months - 1) + [last]
