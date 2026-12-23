"""Eligibility rules for Thornbury Warm Homes Grant.

Provided function:
    is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool
"""


def is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool:
    """Return True when an applicant is eligible for the grant.

    Validation follows section 1 of the rules. Any invalid input raises ValueError.
    """
    # Validate numeric inputs
    if not isinstance(age, int) or age < 0:
        raise ValueError("age must be a non-negative integer")
    if not isinstance(annual_income, int) or annual_income < 0:
        raise ValueError("annual_income must be a non-negative integer")
    # Validate dwelling
    if dwelling not in {"house", "bungalow", "flat", "caravan"}:
        raise ValueError("dwelling must be one of 'house', 'bungalow', 'flat', 'caravan'")
    # Eligibility conditions
    if age >= 65:
        return True
    if dwelling == "caravan":
        # Only age condition applies for caravans
        return False
    if annual_income <= 25000:
        return True
    if has_children and annual_income <= 32000:
        return True
    return False
