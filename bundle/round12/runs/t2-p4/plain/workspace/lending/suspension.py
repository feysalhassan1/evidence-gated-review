"""LNR section 10: blocked borrowing."""
import re
from decimal import Decimal

_AMOUNT = re.compile(r"[0-9]+(\.[0-9]{1,2})?")
_CLASSES = ("adult", "child", "senior", "staff")
_FINE_LIMIT = Decimal("15.00")
_CHILD_FINE_LIMIT = Decimal("5.00")
_ITEM_LIMIT = 5
_CHILD_ITEM_LIMIT = 3


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        if value < 0:
            raise ValueError("fines owed are not negative")
        return Decimal(value)
    if not isinstance(value, str) or not _AMOUNT.fullmatch(value):
        raise ValueError("not an amount")
    return Decimal(value)


def blocked(owed, overdue_items, member_class):
    value = _amount(owed)
    if isinstance(overdue_items, bool) or not isinstance(overdue_items, int) or overdue_items < 0:
        raise ValueError("the number of overdue items is a whole number, 0 or more")
    if not isinstance(member_class, str) or member_class not in _CLASSES:
        raise ValueError("unknown member class")
    child = member_class == "child"
    if value >= (_CHILD_FINE_LIMIT if child else _FINE_LIMIT):
        return True
    # The LNR specifies that borrowing is blocked when the number of overdue items is
    # **5 or more** for adults and **3 or more** for children (section 10.2). The original
    # implementation used a strict greater‑than comparison, causing a false negative when the
    # count equals the limit. Change to a greater‑than‑or‑equal check to match the rule.
    return overdue_items >= (_CHILD_ITEM_LIMIT if child else _ITEM_LIMIT)
