"""Priority point rules, section 4."""

from __future__ import annotations

def priority_points(age: int, has_children: bool, has_disability: bool, years_resident: int) -> int:
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        raise ValueError("age must be a non-negative integer")
    if not isinstance(years_resident, int) or isinstance(years_resident, bool) or years_resident < 0:
        raise ValueError("years_resident must be a non-negative integer")
    if not isinstance(has_children, bool):
        raise ValueError("has_children must be a bool")
    if not isinstance(has_disability, bool):
        raise ValueError("has_disability must be a bool")

    # Age points
    if age < 60:
        age_pts = 0
    elif age >= 75:
        age_pts = 15
    else:
        age_pts = age - 59  # 60 ->1, 74->15

    # Children points (10 if true)
    children_pts = 10 if has_children else 0

    # Disability points (8 if true)
    disability_pts = 8 if has_disability else 0

    # Residence points: 2 per year, max 10
    residence_pts = min(2 * years_resident, 10)

    return age_pts + children_pts + disability_pts + residence_pts
