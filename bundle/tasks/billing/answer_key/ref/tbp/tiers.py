"""TBP-4 section 3: energy charge."""
from decimal import Decimal, ROUND_HALF_UP

_CENT = Decimal("0.01")
# (last unit of the block, rate per unit); None = no upper limit
_BLOCKS = {
    "S": ((100, "0.2000"), (500, "0.1500"), (None, "0.1200")),
    "E": ((250, "0.1100"), (800, "0.1375"), (1000, "0.1525"), (None, "0.1900")),
    "B": ((2000, "0.1425"), (10000, "0.1300"), (None, "0.1175")),
}


def energy_charge(units, plan):
    if isinstance(units, bool) or not isinstance(units, int) or units < 0:
        raise ValueError("units is a non-negative integer")
    if not isinstance(plan, str) or plan not in _BLOCKS:
        raise ValueError("unknown plan")
    total, lower = Decimal(0), 0
    for upper, rate in _BLOCKS[plan]:
        top = units if upper is None else min(units, upper)
        if top > lower:
            total += (top - lower) * Decimal(rate)
        if upper is None or units <= upper:
            break
        lower = upper
    return format(total.quantize(_CENT, rounding=ROUND_HALF_UP), "f")
