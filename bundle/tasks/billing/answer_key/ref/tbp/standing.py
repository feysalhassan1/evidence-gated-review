"""TBP-4 section 4: standing charge."""
import re
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_CHANGE = date(2027, 4, 1)
# plan: (daily amount before the change, daily amount from the change)
_DAILY = {"S": ("0.2740", "0.2910"), "E": ("0.3110", "0.3110"), "B": ("0.9050", "0.9480")}


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def standing_charge(plan, start, end):
    if not isinstance(plan, str) or plan not in _DAILY:
        raise ValueError("unknown plan")
    first, last = _date(start), _date(end)
    days = (last - first).days + 1
    if not 1 <= days <= 92:
        raise ValueError("a billing period has 1 to 92 days")
    old, new = (Decimal(text) for text in _DAILY[plan])
    total = Decimal(0)
    for offset in range(days):
        day = first + timedelta(days=offset)
        total += new if day >= _CHANGE else old
    return format(total.quantize(_CENT, rounding=ROUND_HALF_UP), "f")
