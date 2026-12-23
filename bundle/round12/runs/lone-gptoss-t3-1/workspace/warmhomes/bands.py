"""Grant band rules, section 3."""


def grant_band(assessed, household_size):
    """Return the grant band letter for an assessed income."""
    if isinstance(assessed, bool) or not isinstance(assessed, int) or assessed < 0:
        raise ValueError("assessed must be a non-negative integer")
    if isinstance(household_size, bool) or not isinstance(household_size, int) or not 1 <= household_size <= 8:
        raise ValueError("household_size must be an integer from 1 to 8")
    extra = 2500 * (household_size - 1)
    if assessed <= 12000 + extra:
        return "A"
    if assessed <= 18000 + extra:
        return "B"
    if assessed <= 24000 + extra:
        return "C"
    return "D"
