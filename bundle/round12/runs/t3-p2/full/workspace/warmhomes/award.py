"""Award rules, section 6."""

from __future__ import annotations
from decimal import Decimal

_BASE = {
    "A": Decimal("2400"),
    "B": Decimal("1800"),
    "C": Decimal("1200"),
    "D": Decimal("600"),
}

def base_award(band: str) -> Decimal:
    """Return the base award for a band.
    
    Implements 06-award.md.
    """
    if not isinstance(band, str) or band not in _BASE:
        raise ValueError('band must be A, B, C or D')
    return _BASE[band]

def award_for(band: str, household_size: int) -> Decimal:
    """Return the award before the maximum is applied.
    
    Adds £250 per household member after the first (not £300).
    """
    base = base_award(band)
    # Reject bools which would otherwise be accepted as int
    if not isinstance(household_size, int) or isinstance(household_size, bool) or not 1 <= household_size <= 8:
        raise ValueError('household_size must be an integer from 1 to 8')
    return base + Decimal("250") * (household_size - 1)
