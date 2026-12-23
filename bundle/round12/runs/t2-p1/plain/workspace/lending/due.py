"""LNR section 2: return date."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_ONE_DAY = datetime.timedelta(days=1)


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
    """Open days: Monday to Saturday, except closed days. Sunday (weekday 6) is never open.
    This follows convention 0.4 in LNR 6.1.
    """
    return day.weekday() < 6 and day not in shut


def return_by(issued, loan_days, closed=()):
    start = _date(issued)
    if isinstance(loan_days, bool) or not isinstance(loan_days, int) or not 1 <= loan_days <= 90:
        raise ValueError("the loan period is a whole number from 1 to 90")
    shut = _closed(closed)
    day = start + datetime.timedelta(days=loan_days)
    while not _is_open(day, shut):
        day += _ONE_DAY
    return day.isoformat()
