"""LNR section 13: reminder schedule."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
# Erratum E-2: second overdue notice moved from 21 to 28 days after the due date
_OFFSETS = (-2, 7, 28, 42)  # 13.1


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("a date is text in the form YYYY-MM-DD")
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("not a calendar date") from None


def _closed(closed):
    if not isinstance(closed, (list, tuple, set, frozenset)):
        raise ValueError("closed days are a list, tuple or set of dates")
    return {_date(day) for day in closed}


def _is_open(day, shut):
    # Open days are Monday to Friday (weekday 0-4) unless closed.
    return day.weekday() < 5 and day not in shut


def reminder_dates(due, closed=()):
    due_day = _date(due)
    shut = _closed(closed)
    out = []
    for offset in _OFFSETS:
        day = due_day + datetime.timedelta(days=offset)
        step = datetime.timedelta(days=-1 if offset < 0 else 1)  # 13.2
        while not _is_open(day, shut):
            day += step
        out.append(day.isoformat())
    return out
