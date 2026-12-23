"""LNR section 4: overdue fines."""
import datetime
import re
from decimal import Decimal

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_RATE = {"book": Decimal("0.25"), "dvd": Decimal("1.00"), "magazine": Decimal("0.10"), "laptop": Decimal("5.00")}
_CAP = {"book": Decimal("8.00"), "dvd": Decimal("12.00"), "magazine": Decimal("2.00"), "laptop": Decimal("40.00")}
# Grace period is up to and including 2 days after the return date (section 4.2)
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
    # Open days for fine calculation are Monday‑Saturday; Saturday is a return‑only day
    # but still counts for charging (section 4.3).
    return day.weekday() < 6 and day not in shut


def overdue_fine(item_type, due, returned, closed=()):
    if not isinstance(item_type, str) or item_type not in _RATE:
        raise ValueError("unknown item type")
    due_day, back = _date(due), _date(returned)
    shut = _closed(closed)
    late = (back - due_day).days
    if late <= _GRACE_DAYS:
        return "0.00"
    charged = sum(1 for n in range(1, late + 1) if _is_open(due_day + datetime.timedelta(days=n), shut))
    fine = min(_RATE[item_type] * charged, _CAP[item_type])
    return format(fine.quantize(Decimal("0.01")), "f")
