"""TBP-4 section 12: disconnection notice."""
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)
_CLEAR_DAYS = 7


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _closed(holidays):
    if not isinstance(holidays, (list, tuple, set, frozenset)):
        raise ValueError("holidays is a list, tuple or set of dates")
    return {_date(item) for item in holidays}


def _working(day, closed):
    return day.weekday() < 6 and day not in closed


def earliest_disconnection(served, holidays=()):
    day = _date(served)
    closed = _closed(holidays)
    while not _working(day, closed):  # 12.2: treated as served on the next working day
        day += _DAY
    counted = 0
    while counted < _CLEAR_DAYS:
        day += _DAY
        if _working(day, closed):
            counted += 1
    day += _DAY  # 11.5: the day of disconnection is not one of the clear days
    while not _working(day, closed) or day.weekday() == 5 or (day + _DAY) in closed:
        day += _DAY
    return day.isoformat()
