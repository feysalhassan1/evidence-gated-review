import math
from fractions import Fraction

from ._round import half_up_1

_BANDS = ["none", "low", "medium", "high", "critical"]


def severity_band(cvss, exploited=False):
    if isinstance(cvss, bool) or not isinstance(cvss, (int, float)):
        raise ValueError("cvss must be a number")
    if math.isnan(cvss) or cvss < 0 or cvss > 10:
        raise ValueError("cvss out of range")
    score = half_up_1(Fraction(str(cvss)))
    if score == 0:
        band = 0
    elif score <= 3.9:
        band = 1
    elif score <= 6.9:
        band = 2
    elif score <= 8.9:
        band = 3
    else:
        band = 4
    if exploited and 0 < band < 4:
        band += 1
    return _BANDS[band]
