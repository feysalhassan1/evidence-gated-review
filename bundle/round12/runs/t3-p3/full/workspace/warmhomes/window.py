"""Application window rules, section 10."""

from datetime import date


def window_bounds(scheme_year):
    """Return the opening and closing dates of the application window."""
    if isinstance(scheme_year, bool) or not isinstance(scheme_year, int) or not 2026 <= scheme_year <= 2035:
        raise ValueError("scheme_year must be an integer from 2026 to 2035")
    # Opening date is 6 April of the scheme year per section 10.1.
    # Closing date is 15 October per errata E‑5.
    return date(scheme_year, 4, 6), date(scheme_year, 10, 15)


def in_window(submitted, scheme_year):
    """Return True when a date falls inside the application window."""
    if not isinstance(submitted, date):
        raise ValueError("submitted must be a datetime.date")
    opening, closing = window_bounds(scheme_year)
    return opening <= submitted <= closing
