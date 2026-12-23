"""Application window rules, section 10 with errata applied (opening 6 April, closing 15 Oct)."""

from __future__ import annotations
from datetime import date

def window_bounds(scheme_year: int) -> tuple[date, date]:
    if not isinstance(scheme_year, int) or not 2026 <= scheme_year <= 2035:
        raise ValueError("scheme_year must be an integer from 2026 to 2035 inclusive")
    opening = date(scheme_year, 4, 6)
    closing = date(scheme_year, 10, 15)
    return opening, closing

def in_window(submitted: date, scheme_year: int) -> bool:
    if not isinstance(submitted, date):
        raise ValueError("submitted must be a datetime.date")
    opening, closing = window_bounds(scheme_year)
    return opening <= submitted <= closing
