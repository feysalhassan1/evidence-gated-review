"""TBP-4 section 1: money handling."""
import re
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")


def _parse(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        return Decimal(value)
    if isinstance(value, str) and _AMOUNT.fullmatch(value):
        return Decimal(value)
    raise ValueError("not an amount")


def _text(amount):
    rounded = amount.quantize(_CENT, rounding=ROUND_HALF_UP)
    if not rounded:
        rounded = Decimal("0.00")
    return format(rounded, "f")


def to_money(value):
    """1.1: the value as an amount, rounded."""
    return _text(_parse(value))


def split_even(total, parts):
    """1.3 as amended by E-1: equal instalments, left-over pennies to the latest ones."""
    amount = _parse(total)
    if amount < 0 or amount != amount.quantize(_CENT):
        raise ValueError("total must be a whole number of pennies and not negative")
    if isinstance(parts, bool) or not isinstance(parts, int) or not 1 <= parts <= 60:
        raise ValueError("parts must be an integer from 1 to 60")
    base, left = divmod(int(amount * 100), parts)
    shares = [base] * (parts - left) + [base + 1] * left
    return [_text(Decimal(share) / 100) for share in shares]
