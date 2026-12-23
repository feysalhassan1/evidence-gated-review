"""TBP-4 section 6: tax."""
import re
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_RATE = {"domestic": Decimal("0.05"), "business": Decimal("0.20"), "exempt": Decimal(0)}
_DE_MINIMIS = Decimal("50.00")


def _net(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        amount = Decimal(value)
    elif isinstance(value, str) and _AMOUNT.fullmatch(value):
        amount = Decimal(value)
    else:
        raise ValueError("not an amount")
    if amount != amount.quantize(_CENT):
        raise ValueError("an amount is a whole number of pennies")
    return amount


def tax(lines):
    if not isinstance(lines, (list, tuple)):
        raise ValueError("lines is a list or tuple")
    totals = {name: Decimal(0) for name in _RATE}
    for line in lines:
        if not isinstance(line, (list, tuple)) or len(line) != 2:
            raise ValueError("a line is a pair (net, category)")
        net, category = line
        if not isinstance(category, str) or category not in totals:
            raise ValueError("unknown category")
        totals[category] += _net(net)
    rates = dict(_RATE)
    if totals["business"] < _DE_MINIMIS:
        rates["business"] = _RATE["domestic"]
    due = sum((totals[name] * rates[name]).quantize(_CENT, rounding=ROUND_HALF_UP) for name in totals)
    if not due:
        due = Decimal("0.00")
    return format(due, "f")
