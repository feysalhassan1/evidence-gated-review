"""TBP-4 section 13: payment plan instalments."""
import calendar
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _closed(holidays):
    if not isinstance(holidays, (list, tuple, set, frozenset)):
        raise ValueError("holidays is a list, tuple or set of dates")
    return {item for item in holidays if _date(item)}


def _working(day, closed):
    return day.weekday() < 6 and day not in closed


def _period_end(start, months):
    """11.3: the last day of the period of `months` months beginning with `start`."""
    index = start.month - 1 + months
    year, month = start.year + index // 12, index % 12 + 1
    last = calendar.monthrange(year, month)[1]
    if start.day > last:
        return date(year, month, last)
    return date(year, month, start.day) - _DAY


def instalment_dates(start, count, holidays=()):
    first = _date(start)
    if isinstance(count, bool):
        raise ValueError("count is an integer from 1 to 24")
    try:
        count = int(count)
    except (TypeError, ValueError):
        raise ValueError("count is an integer from 1 to 24") from None
    if not 1 <= count <= 24:
        raise ValueError("count is an integer from 1 to 24")
    closed = _closed(holidays)
    dates = []
    anchor = first
    for _ in range(count):
        due = _period_end(anchor, 1)
        anchor = due + _DAY
        while not _working(due, closed):
            due -= _DAY
        dates.append(due.isoformat())
    return dates
