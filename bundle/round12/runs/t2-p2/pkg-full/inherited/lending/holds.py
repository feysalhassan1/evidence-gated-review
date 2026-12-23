"""LNR section 6: hold queue order."""
import datetime
import re

_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
# Member class ranking per LNR 6.4: child < senior < adult < staff
_RANK = {"child": 0, "senior": 1, "adult": 2, "staff": 3}  # 6.4


def _date(text):
    if not isinstance(text, str) or not _DATE.fullmatch(text):
        raise ValueError("a date is text in the form YYYY-MM-DD")
    try:
        return datetime.date.fromisoformat(text)
    except ValueError:
        raise ValueError("not a calendar date") from None


def hold_order(holds):
    if not isinstance(holds, (list, tuple)):
        raise ValueError("holds are a list or tuple")
    keys, seen = [], set()
    for hold in holds:
        if not isinstance(hold, (list, tuple)) or len(hold) != 4:
            raise ValueError("a hold is (hold_id, placed, member_class, accessibility)")
        hold_id, placed, member_class, accessibility = hold
        if not isinstance(hold_id, str) or not hold_id or hold_id in seen:
            raise ValueError("hold ids are non-empty text and unique")
        seen.add(hold_id)
        day = _date(placed)
        if not isinstance(member_class, str) or member_class not in _RANK:
            raise ValueError("unknown member class")
        if not isinstance(accessibility, bool):
            raise ValueError("accessibility is True or False")
        keys.append((0 if accessibility else 1, day, _RANK[member_class], hold_id))
    return [key[3] for key in sorted(keys)]
