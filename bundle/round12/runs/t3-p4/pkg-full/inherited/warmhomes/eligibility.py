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
        # only condition (a) applies for caravans
        return age >= 65
    # condition (a)
    if age >= 65:
        return True
    # condition (b)
    if annual_income <= 25000:
        return True
    # condition (c)
    if has_children and annual_income <= 32000:
        return True
    return False
