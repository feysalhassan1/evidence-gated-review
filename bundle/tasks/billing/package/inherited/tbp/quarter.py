"""TBP-4 section 14: quarters and charging years."""
import calendar
import re
from datetime import date, timedelta

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("not a date")
    return date.fromisoformat(text)


def quarter_bounds(day):
    when = _date(day)
    months = when.year * 12 + when.month - 1  # months counted from year 0
    months -= (when.month - 2) % 3  # back to the month in which the quarter began
    start = date(months // 12, months % 12 + 1, 1)
    months += 3
    end = date(months // 12, months % 12 + 1, 1) - timedelta(days=1)
    return [start.isoformat(), end.isoformat()]


def charging_year_days(day):
    when = _date(day)
    closing = when.year + (when.month >= 4)  # the calendar year in which the charging year ends
    return 365 + calendar.isleap(closing)
