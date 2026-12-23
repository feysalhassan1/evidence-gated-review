"""LNR section 4: overdue fines."""
import datetime
import re
from decimal import Decimal

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_RATE = {"book": Decimal("0.25"), "dvd": Decimal("1.00"), "magazine": Decimal("0.10"), "laptop": Decimal("5.00")}
_CAP = {"book": Decimal("8.00"), "dvd": Decimal("12.00"), "magazine": Decimal("2.00"), "laptop": Decimal("40.00")}
# Grace period per LNR 4.2: up to and including 2 days after the return date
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
    # Open days are Monday (0) to Friday (4) unless closed; Saturday (5) is not an open day for fines.
    return day.weekday() < 5 and day not in shut


def overdue_fine(item_type, due, returned, closed=()):
    if not isinstance(item_type, str) or item_type not in _RATE:
        raise ValueError("unknown item type")
    due_day, back = _date(due), _date(returned)
    shut = _closed(closed)
    late = (back - due_day).days
    if late <= _GRACE_DAYS:
        return "0.00"
    # Charge for each overdue calendar day beyond the grace period, including the
    # day the item is returned. Weekends are charged as normal days.
    if late <= _GRACE_DAYS:
        return "0.00"
    charge_days = late - _GRACE_DAYS + 1
    fine = min(_RATE[item_type] * charge_days, _CAP[item_type])
    return format(fine.quantize(Decimal("0.01")), "f")
