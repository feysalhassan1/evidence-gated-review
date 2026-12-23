"""LNR section 8: lost items."""
import re
from decimal import ROUND_HALF_UP, Decimal

_AMOUNT = re.compile(r"[0-9]+(\.[0-9]{1,2})?")
_FEE = {"book": Decimal("5.00"), "dvd": Decimal("5.00"), "magazine": Decimal("2.00"), "laptop": Decimal("20.00")}
_PER_YEAR = Decimal("0.10")
# Errata E-3 set floor to 40%; errata E-6 later amends to 35% of price.
_FLOOR = Decimal("0.35")


def _amount(value):
    if isinstance(value, bool):
        raise ValueError("not an amount")
    if isinstance(value, int):
        if value < 0:
            raise ValueError("a price is not negative")
        return Decimal(value)
    if not isinstance(value, str) or not _AMOUNT.fullmatch(value):
        raise ValueError("not an amount")
    return Decimal(value)


def lost_charge(item_type, price, age_years):
    if not isinstance(item_type, str) or item_type not in _FEE:
        raise ValueError("unknown item type")
    value = _amount(price)
    if isinstance(age_years, bool) or not isinstance(age_years, int) or age_years < 0:
        raise ValueError("the age is a whole number of years, 0 or more")
    if item_type == "laptop":
        part = value
    else:
        share = max(1 - _PER_YEAR * age_years, _FLOOR)
        part = (value * share).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return format((part + _FEE[item_type]).quantize(Decimal("0.01")), "f")
