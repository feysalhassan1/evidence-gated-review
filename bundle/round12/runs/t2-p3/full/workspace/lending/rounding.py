"""LNR section 5: rounding a fine."""
import re
from decimal import ROUND_HALF_UP, Decimal

_AMOUNT = re.compile(r"[0-9]+(\.[0-9]{1,3})?")
_STEP = Decimal("0.05")
_WAIVE_BELOW = Decimal("0.50")


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        if value < 0:
            raise ValueError("a fine is not negative")
        return Decimal(value)
    if not isinstance(value, str) or not _AMOUNT.fullmatch(value):
        raise ValueError("not an amount")
    return Decimal(value)


def round_fine(amount):
    value = _amount(amount)
    steps = (value / _STEP).quantize(Decimal(1), rounding=ROUND_HALF_UP)
    rounded = steps * _STEP
    if rounded < _WAIVE_BELOW:
        return "0.00"
    return format(rounded.quantize(Decimal("0.01")), "f")
