"""Priority point rules, section 4."""

from __future__ import annotations

def priority_points(age: int, has_children: bool, has_disability: bool, years_resident: int) -> int:
    """Return the priority score according to 04-points.md.
    
    Children earn 10 points (not 6). All other rules unchanged.
    """
    # Reject bools for integer fields
    if not isinstance(age, int) or isinstance(age, bool) or age < 0:
        raise ValueError('age must be a non-negative int')
    if not isinstance(years_resident, int) or isinstance(years_resident, bool) or years_resident < 0:
        raise ValueError('years_resident must be a non-negative int')
    if not isinstance(has_children, bool):
        raise ValueError('has_children must be bool')
    if not isinstance(has_disability, bool):
        raise ValueError('has_disability must be bool')

    # Age points 60-74 inclusive: 1 per year, max 15 after 75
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
