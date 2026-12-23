"""LNR section 12: hold limits."""

_LIMIT = {"adult": 15, "child": 5, "senior": 15, "staff": 25}
_ITEMS = ("book", "dvd", "magazine", "laptop")


def _count(value):
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("a count is a whole number, 0 or more")
    return value


def hold_allowed(member_class, active_holds, item_type, laptop_holds=0):
    if not isinstance(member_class, str) or member_class not in _LIMIT:
        raise ValueError("unknown member class")
    _count(active_holds)
    _count(laptop_holds)
    if laptop_holds > active_holds:
        raise ValueError("laptop holds are counted among the active holds")
    if not isinstance(item_type, str) or item_type not in _ITEMS:
        raise ValueError("unknown item type")
    if active_holds >= _LIMIT[member_class]:
        return False
    if item_type == "laptop":
        if member_class == "child":
            return False
        return laptop_holds == 0
    return True
