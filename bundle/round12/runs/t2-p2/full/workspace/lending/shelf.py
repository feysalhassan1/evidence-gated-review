"""LNR section 7: hold shelf."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_ONE_DAY = datetime.timedelta(days=1)
# The hold shelf deadline is the 7th open day after the item is ready (section 7.1)
_SHELF_OPEN_DAYS = 7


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


def pickup_deadline(ready, closed=()):
    day = _date(ready)
    shut = _closed(closed)
    # The ready day itself counts as the first open day if it is open.
    counted = 1 if _is_open(day, shut) else 0
    while counted < _SHELF_OPEN_DAYS:
        day += _ONE_DAY
        if _is_open(day, shut):
            counted += 1
    return day.isoformat()
