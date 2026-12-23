"""Award rules, section 6."""

from decimal import Decimal

_BASE = {
    "A": Decimal("2400"),
    "B": Decimal("1800"),
    "C": Decimal("1200"),
    "D": Decimal("600"),
}


def base_award(band):
    """Return the base award for a band."""
    if not isinstance(band, str) or band not in _BASE:
        raise ValueError("band must be A, B, C or D")
    return _BASE[band]


def award_for(band, household_size):
    """Return the award before the maximum is applied."""
    base = base_award(band)
    if isinstance(household_size, bool) or not isinstance(household_size, int) or not 1 <= household_size <= 8:
        raise ValueError("household_size must be an integer from 1 to 8")
    return base + Decimal("300") * (household_size - 1)
