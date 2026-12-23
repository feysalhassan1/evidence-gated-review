"""TBP-4 section 15: annual service charge."""
import calendar
import re
from datetime import date, timedelta
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

_CENT = Decimal("0.01")
_RATE_STEP = Decimal("0.0001")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_LONGEST = 366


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


def _year_days(day):
    first = day.year if day.month >= 4 else day.year - 1
    return 366 if calendar.isleap(first + 1) else 365


def _daily(annual, day):
    return (annual / _year_days(day)).quantize(_RATE_STEP, rounding=ROUND_DOWN)


def daily_rate(annual, day):
    return format(_daily(_amount(annual), _date(day)), "f")


def annual_charge(annual, start, end):
    amount = _amount(annual)
    first, last = _date(start), _date(end)
    days = (last - first).days + 1
    if not 1 <= days <= _LONGEST:
        raise ValueError("a period has 1 to 366 days")
    total = sum((_daily(amount, first + timedelta(days=offset)) for offset in range(days)), Decimal(0))
    return format(total.quantize(_CENT, rounding=ROUND_HALF_UP), "f")
