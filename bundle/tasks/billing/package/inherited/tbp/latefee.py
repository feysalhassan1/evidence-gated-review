"""TBP-4 section 8: late payment fee."""
import re
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_GRACE_DAYS = 7
_PERIOD_DAYS = 30
_RATE = Decimal("0.02")
_MINIMUM = Decimal("5.00")
_MAXIMUM = Decimal("0.15")
_SMALL = Decimal("10.00")


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        amount = Decimal(value)
    elif isinstance(value, str) and _AMOUNT.fullmatch(value):
        amount = Decimal(value)
    else:
        raise ValueError("not an amount")
    if amount < 0 or amount != amount.quantize(_CENT):
        raise ValueError("an amount is a whole number of pennies and not negative")
    return amount


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _round(amount):
    return amount.quantize(_CENT, rounding=ROUND_HALF_UP)


def late_fee(balance, due, paid):
    value = _amount(balance)
    late = (_date(paid) - _date(due)).days
    if late < 0:
        raise ValueError("paid before the due date")
    if late <= _GRACE_DAYS or value < _SMALL:
        return "0.00"
    periods = -(-late // _PERIOD_DAYS)
    fee = _round(value * _RATE * periods)
    fee = min(fee, _round(value * _MAXIMUM))
    fee = max(fee, _MINIMUM)
    return format(fee, "f")
