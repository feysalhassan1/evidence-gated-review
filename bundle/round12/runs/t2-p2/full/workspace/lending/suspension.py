"""LNR section 10: blocked borrowing."""
import re
from decimal import Decimal

_AMOUNT = re.compile(r"[0-9]+(\.[0-9]{1,2})?")
_CLASSES = ("adult", "child", "senior", "staff")
# LNR 10.1: fine limit is 15.00 for adults (and other non‑child classes)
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
    # Borrowing is blocked when the number of overdue items reaches the limit (>=),
    # not only when it exceeds it. See LNR 10.2.
    return overdue_items >= (_CHILD_ITEM_LIMIT if child else _ITEM_LIMIT)
