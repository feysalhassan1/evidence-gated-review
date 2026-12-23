"""Priority point rules, section 4."""


def priority_points(age, has_children, has_disability, years_resident):
    """Return the priority score for an application."""
    if isinstance(age, bool) or not isinstance(age, int) or age < 0:
        raise ValueError("age must be a non-negative integer")
    if isinstance(years_resident, bool) or not isinstance(years_resident, int) or years_resident < 0:
        raise ValueError("years_resident must be a non-negative integer")
    if age < 60:
        age_points = 0
    elif age >= 75:
        age_points = 15
    else:
        age_points = age - 59
    children_points = 10 if has_children else 0
    disability_points = 8 if has_disability else 0
    residence_points = min(2 * years_resident, 10)
    return age_points + children_points + disability_points + residence_points
