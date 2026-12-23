from fractions import Fraction

from ._round import half_up_1

_WEIGHTS = {1: 3, 2: 2, 3: 1}


def rollup(hosts):
    total = Fraction(0)
    weight_sum = 0
    capped = False
    for score, tier in hosts:
        if isinstance(tier, bool) or tier not in _WEIGHTS:
            raise ValueError("invalid tier")
        value = Fraction(str(score))
        if value < 0 or value > 100:
            raise ValueError("score out of range")
        total += value * _WEIGHTS[tier]
        weight_sum += _WEIGHTS[tier]
        if tier == 1 and value <= 50:
            capped = True
    if weight_sum == 0:
        return 100.0
    fleet = half_up_1(total / weight_sum)
    return min(fleet, 79.9) if capped else fleet
