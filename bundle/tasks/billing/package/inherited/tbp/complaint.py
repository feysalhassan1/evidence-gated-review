"""TBP-4 section 17: time limit for complaints."""
import calendar
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DAY = timedelta(days=1)
_MONTHS = 12


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def _closed(holidays):
    if not isinstance(holidays, (list, tuple, set, frozenset)):
        raise ValueError("holidays is a list, tuple or set of dates")
    return {_date(item) for item in holidays}


def _period_end(start, months):
    """The day `months` months after `start`; the last day of the month if it has no such day."""
    index = start.month - 1 + months
    year, month = start.year + index // 12, index % 12 + 1
    last = calendar.monthrange(year, month)[1]
    return date(year, month, min(start.day, last))


def _limit(bill, closed):
    end = _period_end(bill, _MONTHS)
    while end.weekday() >= 5 or end in closed:  # 17.2: extended to the next working day
        end += _DAY
    return end


def last_day(bill, holidays=()):
    return _limit(_date(bill), _closed(holidays)).isoformat()


def in_time(bill, complaint, holidays=()):
    billed, made = _date(bill), _date(complaint)
    closed = _closed(holidays)
    if made <= billed:
        raise ValueError("a complaint cannot be dated before the bill")
    return made <= _limit(billed, closed)
