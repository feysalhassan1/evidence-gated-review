"""LNR section 3: renewals."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_MAX_RENEWALS = 2


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("a date is text in the form YYYY-MM-DD")
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("not a calendar date") from None


def _count(value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("a count is a whole number, 0 or more")
    return value


def renew(due, today, renewals_so_far, loan_days, holds_waiting):
    current, day = _date(due), _date(today)
    _count(renewals_so_far)
    _count(holds_waiting)
    if isinstance(loan_days, bool) or not isinstance(loan_days, int) or not 1 <= loan_days <= 90:
        raise ValueError("the loan period is a whole number from 1 to 90")
    if renewals_so_far >= _MAX_RENEWALS:
        return None
    if holds_waiting > 0:
        return None
    # Erratum E-1 (section 3.3) allows renewal up to and including 3 days after the return date.
    if day > current + datetime.timedelta(days=3):
        return None
    new = day + datetime.timedelta(days=loan_days)
    return max(new, current).isoformat()
