"""LNR section 9: membership expiry and renewal window."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_YEARS = {"adult": 3, "staff": 3, "senior": 5, "child": 2}
_BEFORE = datetime.timedelta(days=90)  # 9.3 as amended by E-4
_AFTER = datetime.timedelta(days=30)


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("a date is text in the form YYYY-MM-DD")
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("not a calendar date") from None


def _anniversary(start, years):
    try:
        return start.replace(year=start.year + years)
    except ValueError:  # 29 February in a year that is not a leap year (9.2)
        # According to the rule, the anniversary is 1 March in such cases
        return datetime.date(start.year + years, 3, 1)


def expiry_date(start, member_class):
    day = _date(start)
    if not isinstance(member_class, str) or member_class not in _YEARS:
        raise ValueError("unknown member class")
    return (_anniversary(day, _YEARS[member_class]) - datetime.timedelta(days=1)).isoformat()


def renewal_open(expiry, today):
    end, day = _date(expiry), _date(today)
    return end - _BEFORE <= day <= end + _AFTER
