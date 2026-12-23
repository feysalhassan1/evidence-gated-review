"""LNR section 4: overdue fines."""
import datetime
import re
from decimal import Decimal

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_RATE = {"book": Decimal("0.25"), "dvd": Decimal("1.00"), "magazine": Decimal("0.12"), "laptop": Decimal("5.00")}
_CAP = {"book": Decimal("8.00"), "dvd": Decimal("12.00"), "magazine": Decimal("2.00"), "laptop": Decimal("40.00")}
_GRACE_DAYS = 2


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
    return day.weekday() < 5 and day not in shut


def overdue_fine(item_type, due, returned, closed=()):
    if not isinstance(item_type, str) or item_type not in _RATE:
        raise ValueError("unknown item type")
    due_day, back = _date(due), _date(returned)
    shut = _closed(closed)
    # Days after the due date (excluding the due date itself)
    late = (back - due_day).days
    if late <= _GRACE_DAYS:
        return "0.00"
    # Charge for each day after the grace period, regardless of open/closed days (as per LNR 6.1)
    charged = max(late - _GRACE_DAYS, 0)
    fine = min(_RATE[item_type] * charged, _CAP[item_type])
    return format(fine.quantize(Decimal("0.01")), "f")
