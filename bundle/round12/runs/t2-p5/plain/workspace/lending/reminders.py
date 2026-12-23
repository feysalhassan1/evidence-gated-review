"""LNR section 13: reminder schedule."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_OFFSETS = (-2, 7, 28, 42)  # 13.1 amended by E-2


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
    return day.weekday() < 6 and day not in shut


def reminder_dates(due, closed=()):
    due_day = _date(due)
    shut = _closed(closed)
    out = []
    for offset in _OFFSETS:
        day = due_day + datetime.timedelta(days=offset)
        if offset < 0:
            # courtesy reminder: previous open day
            step = datetime.timedelta(days=-1)
            while not _is_open(day, shut):
                day += step
        elif offset == 7:
            # first overdue: next open day
            step = datetime.timedelta(days=1)
            while not _is_open(day, shut):
                day += step
        # other offsets (second overdue, final) are taken as calculated
        out.append(day.isoformat())
    return out
