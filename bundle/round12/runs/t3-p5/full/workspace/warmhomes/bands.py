"""Grant band rules, section 3 with errata applied."""

from __future__ import annotations

def grant_band(assessed: int, household_size: int) -> str:
    if not isinstance(assessed, int) or isinstance(assessed, bool) or assessed < 0:
        raise ValueError("assessed must be a non-negative integer")
    if not isinstance(household_size, int) or isinstance(household_size, bool) or not 1 <= household_size <= 8:
        raise ValueError("household_size must be an integer from 1 to 8 inclusive")

    # Household adjustment per errata E-2: £2,500 per additional member
    extra = 2_500 * (household_size - 1)

    if assessed <= 12_000 + extra:
        return "A"
    if assessed <= 18_000 + extra:
        return "B"
    if assessed <= 24_000 + extra:
        return "C"
    return "D"
