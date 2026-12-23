"""LNR section 1: loan period."""

_CLASSES = ("adult", "child", "senior", "staff")

# 1.1: days by item type and member class; a child has no laptop entry (1.2)
# Updated per LNR 6.1 section 1 (loan period). Adult books are 21 days; other values unchanged.
_TABLE = {
    "book": {"adult": 21, "child": 28, "senior": 28, "staff": 42},
    "dvd": {"adult": 7, "child": 7, "senior": 7, "staff": 14},
    "magazine": {"adult": 7, "child": 7, "senior": 7, "staff": 7},
    "laptop": {"adult": 3, "senior": 3, "staff": 7},
}
_NEW_RELEASE = ("book", "dvd")


def loan_days(item_type, member_class, new_release=False):
    if not isinstance(item_type, str) or item_type not in _TABLE:
        raise ValueError("unknown item type")
    if not isinstance(member_class, str) or member_class not in _CLASSES:
        raise ValueError("unknown member class")
    if not isinstance(new_release, bool):
        raise ValueError("new_release is True or False")
    row = _TABLE[item_type]
    if member_class not in row:
        raise ValueError("a child may not borrow a laptop")
    if new_release:
        if item_type not in _NEW_RELEASE:
            raise ValueError("only books and DVDs can be new releases")
        return 14 if member_class == "staff" else 7
    return row[member_class]
