"""TBP-4 section 7: payment due date."""
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)
_NET = {"N14": 14, "N30": 30}


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _working(day, closed):
    """0.5: Monday to Saturday, except public holidays."""
    return day.weekday() < 6 and day not in closed


def due_date(issued, terms, holidays=()):
    day = _date(issued)
    if not isinstance(terms, str):
        raise ValueError("unknown terms")
    if not isinstance(holidays, (list, tuple, set, frozenset)):
        raise ValueError("holidays is a collection of dates")
    closed = {_date(item) for item in holidays}
    if terms in _NET:
        due = day + timedelta(days=_NET[terms])
        while not _working(due, closed):
            due += _DAY
    elif terms == "EOM":
        month = day.month + 2
        year = day.year + (month - 1) // 12
        month = (month - 1) % 12 + 1
        due = date(year, month, 1) - _DAY
        while not _working(due, closed):  # E-5: back, not forward
            due -= _DAY
    elif terms == "DD":
        due, left = day, 10
        while left:
            due += _DAY
            if _working(due, closed):
                left -= 1
    else:
        raise ValueError("unknown terms")
    return due.isoformat()
