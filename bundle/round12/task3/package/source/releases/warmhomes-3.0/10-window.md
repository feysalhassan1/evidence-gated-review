# 10 Application window

10.1 `window_bounds(scheme_year)` returns the pair `(opening, closing)` of dates of the application window for a scheme year, both `datetime.date`. `scheme_year` is an integer from 2026 to 2035 inclusive; any other value raises `ValueError`. Scheme year Y runs from 1 April Y to 31 March Y+1, as in 0.5.

10.2 The window opens on 6 April of the scheme year.

10.3 The window closes on 30 September of the scheme year.

10.4 `in_window(submitted, scheme_year)` returns true when `submitted` is a `datetime.date` that falls on or after the opening date and on or before the closing date, and false otherwise. A `submitted` value that is not a `datetime.date` raises `ValueError`. `scheme_year` is validated as in 10.1.

10.5 Both the opening date and the closing date are inside the window.
