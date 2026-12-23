"""TBP-4 section 14: quarters and charging years."""
import calendar
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)
_QUARTER_STARTS = (2, 5, 8, 11)


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def quarter_bounds(day):
    when = _date(day)
    if when.month == 1:
        start = date(when.year - 1, 11, 1)
    else:
        start = date(when.year, max(month for month in _QUARTER_STARTS if month <= when.month), 1)
    index = start.month - 1 + 3
    end = date(start.year + index // 12, index % 12 + 1, 1) - _DAY
    return [start.isoformat(), end.isoformat()]


def charging_year_days(day):
    when = _date(day)
    first = when.year if when.month >= 4 else when.year - 1
    return 366 if calendar.isleap(first + 1) else 365
