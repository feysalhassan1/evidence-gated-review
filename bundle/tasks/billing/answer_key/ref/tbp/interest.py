"""TBP-4 section 16: interest on security deposits."""
import re
from datetime import date, timedelta
from decimal import Decimal, ROUND_DOWN

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)
_CHANGE = date(2027, 7, 1)
_OLD_RATE, _NEW_RATE = Decimal("0.03"), Decimal("0.035")
_YEAR = 365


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


def deposit_interest(deposit, received, refunded):
    amount = _amount(deposit)
    start, end = _date(received), _date(refunded)
    if end < start:
        raise ValueError("refunded before it was received")
    first = start + _DAY  # 16.2: the day after receipt
    last = end - _DAY
    days = (last - first).days + 1
    if days <= 0:
        return "0.00"
    old_days = max(0, min(days, (_CHANGE - first).days))
    new_days = days - old_days
    interest = amount * (_OLD_RATE * old_days + _NEW_RATE * new_days) / _YEAR
    return format(interest.quantize(_CENT, rounding=ROUND_DOWN), "f")
