"""TBP-4 section 6: tax."""
import re

_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_PER_MILLE = {"domestic": 50, "business": 200, "exempt": 0}
_DE_MINIMIS = 5000


def _pence(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        return value * 100
    if not isinstance(value, str) or not _AMOUNT.fullmatch(value):
        raise ValueError("not an amount")
    sign = -1 if value.startswith("-") else 1
    whole, _, fraction = value.lstrip("-").partition(".")
    if fraction[2:].strip("0"):
        raise ValueError("an amount is a whole number of pennies")
    return sign * (int(whole) * 100 + int((fraction + "00")[:2]))


def _category_tax(pence, per_mille):
    # works on the size and puts the sign back, so half a penny always goes away from zero
    sign = -1 if pence < 0 else 1
    return sign * ((abs(pence) * per_mille + 500) // 1000)


def tax(lines):
    if not isinstance(lines, (list, tuple)):
        raise ValueError("lines is a list or tuple")
    totals = {name: 0 for name in _PER_MILLE}
    for line in lines:
        if not isinstance(line, (list, tuple)) or len(line) != 2:
            raise ValueError("a line is a pair (net, category)")
        net, category = line
        if not isinstance(category, str) or category not in totals:
            raise ValueError("unknown category")
        totals[category] += _pence(net)
    rates = dict(_PER_MILLE)
    if totals["business"] < _DE_MINIMIS:
        rates["business"] = rates["domestic"]
    due = sum(_category_tax(totals[name], rates[name]) for name in totals)
    return f"{'-' if due < 0 else ''}{abs(due) // 100}.{abs(due) % 100:02d}"
