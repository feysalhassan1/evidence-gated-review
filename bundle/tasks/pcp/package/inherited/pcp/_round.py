import math
from fractions import Fraction


def half_up_1(value):
    """Round a Fraction half up to one decimal place; return float."""
    return math.floor(value * 10 + Fraction(1, 2)) / 10
