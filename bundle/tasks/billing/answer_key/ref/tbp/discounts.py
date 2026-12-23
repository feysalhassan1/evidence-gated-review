"""TBP-4 section 5: discounts."""
import re
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
_AMOUNT = re.compile(r"-?[0-9]+(\.[0-9]+)?")
_PERCENT = {"DD": Decimal("2.5"), "LOYAL": Decimal("4"), "STAFF": Decimal("15")}
_FIXED = {"EBILL": Decimal("1.50"), "WELCOME": Decimal("10.00")}
_CAP = Decimal("0.20")


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        amount = Decimal(value)
    elif isinstance(value, str) and _AMOUNT.fullmatch(value):
        amount = Decimal(value)
    else:
        raise ValueError("not an amount")
    if amount < 0 or amount != amount.quantize(_CENT):
        raise ValueError("an amount is a whole number of pennies and not negative")
    return amount


def _round(amount):
    return amount.quantize(_CENT, rounding=ROUND_HALF_UP)


def _percentage(codes):
    """5.2 as amended by E-4."""
    if "STAFF" in codes:
        return _PERCENT["STAFF"]
    if "DD" in codes and "LOYAL" in codes:
        return _PERCENT["DD"] + _PERCENT["LOYAL"]
    return max((_PERCENT[code] for code in codes if code in _PERCENT), default=Decimal(0))


def discounted(amount, codes):
    value = _amount(amount)
    if not isinstance(codes, (list, tuple)):
        raise ValueError("codes is a list or tuple")
    seen = set()
    for code in codes:
        if not isinstance(code, str) or (code not in _PERCENT and code not in _FIXED) or code in seen:
            raise ValueError("unknown or repeated code")
        seen.add(code)
    fixed = sum((_FIXED[code] for code in seen if code in _FIXED), Decimal(0))
    discount = _round(value * _percentage(seen) / 100) + fixed
    cap = _round(value * _CAP)
    if discount > cap:
        discount = cap
    return format(_round(value - discount), "f")
