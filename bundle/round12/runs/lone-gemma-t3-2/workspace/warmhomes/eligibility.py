"""Eligibility rules, section 1."""


def is_eligible(age, annual_income, has_children, dwelling):
    """Return True when an applicant is eligible for the grant."""
    if isinstance(age, bool) or not isinstance(age, int) or age < 0:
        raise ValueError("age must be a non-negative integer")
    if isinstance(annual_income, bool) or not isinstance(annual_income, int) or annual_income < 0:
        raise ValueError("annual_income must be a non-negative integer")
    if dwelling not in ("house", "bungalow", "flat", "caravan"):
        raise ValueError("dwelling must be house, bungalow, flat or caravan")
    if dwelling == "caravan":
        return age >= 65
    if age >= 65:
        return True
    if annual_income <= 25000:
        return True
    if has_children and annual_income <= 32000:
        return True
    return False
