"""LNR section 11: inter-branch transfers."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_ONE_DAY = datetime.timedelta(days=1)
_ZONE = {"CEN": "A", "HIL": "A", "NOR": "B", "RIV": "B", "EAS": "C", "PAR": "C"}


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


def _van_day(day, shut):
    return day.weekday() < 5 and day not in shut


def transfer_arrival(sent, from_branch, to_branch, closed=()):
    day = _date(sent)
    for branch in (from_branch, to_branch):
        if not isinstance(branch, str) or branch not in _ZONE:
            raise ValueError("unknown branch")
    shut = _closed(closed)
    if from_branch == to_branch:
        return day.isoformat()
    zones = {_ZONE[from_branch], _ZONE[to_branch]}
    if len(zones) == 1:
        legs = 1
    elif zones == {"B", "C"}:
        legs = 3
    else:
        legs = 2
    counted = 0
    while counted < legs:
        day += _ONE_DAY
        if _van_day(day, shut):
            counted += 1
    return day.isoformat()
