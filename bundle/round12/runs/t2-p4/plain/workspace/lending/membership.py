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
    """Return the anniversary date *years* after *start*.

    The LNR (section 9.2) specifies that for a start date of 29 February, the anniversary in a
    non‑leap year is 1 March, not 28 February. The original implementation fell back to 28 February
    which made ``expiry_date('2024-02-29', 'adult')`` return ``2027-02-27`` (one day too early).
    This patch follows the rule by returning 1 March when the target year is not a leap year.
    """
    target_year = start.year + years
    if start.month == 2 and start.day == 29:
        # Handle the special case described in 9.2.
        try:
            return datetime.date(target_year, 2, 29)
        except ValueError:
            # Non‑leap year – the anniversary is 1 March.
            return datetime.date(target_year, 3, 1)
    # Normal case – use ``replace`` which raises ValueError only for invalid dates (e.g., 31 Apr).
    return start.replace(year=target_year)


def expiry_date(start, member_class):
    day = _date(start)
    if not isinstance(member_class, str) or member_class not in _YEARS:
        raise ValueError("unknown member class")
    return (_anniversary(day, _YEARS[member_class]) - datetime.timedelta(days=1)).isoformat()


def renewal_open(expiry, today):
    end, day = _date(expiry), _date(today)
    return end - _BEFORE <= day <= end + _AFTER
