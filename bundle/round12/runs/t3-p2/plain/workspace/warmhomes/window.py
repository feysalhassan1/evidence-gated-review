"""Application window rules, section 10."""

from __future__ import annotations
from datetime import date

def window_bounds(scheme_year: int) -> tuple[date, date]:
    """Return the opening and closing dates of the application window.
    
    Opening: 6 April of the scheme year.
    Closing: 15 October of the scheme year (errata E-5).
    """
    if not isinstance(scheme_year, int) or not 2026 <= scheme_year <= 2035:
        raise ValueError('scheme_year must be an integer from 2026 to 2035')
    opening = date(scheme_year, 4, 6)
    closing = date(scheme_year, 10, 15)
    return opening, closing

def in_window(submitted: date, scheme_year: int) -> bool:
    """Return True when a date falls inside the application window."""
    # Require an exact `datetime.date` instance; a `datetime.datetime` is not
    # acceptable according to the spec and should raise ValueError.
    if type(submitted) is not date:
        raise ValueError('submitted must be a datetime.date')
    opening, closing = window_bounds(scheme_year)
    return opening <= submitted <= closing
