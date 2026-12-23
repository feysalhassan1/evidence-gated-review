## 15. Annual service charge

15.1 The annual service charge is an amount for a whole charging year (14.2).

15.2 The daily rate for a day is the annual charge divided by the number of days in the
charging year that contains that day (14.3),
cut off after four decimal places (it is cut off, not rounded). It is returned as text with
exactly four decimal places ("0.6849").

15.3 The charge for a period from start to end (0.4) is the sum of the daily rates of the days
in the period, rounded. A period of more than 366 days is invalid input.

Functions:
- daily_rate(annual, day) -> rate
- annual_charge(annual, start, end) -> amount

Examples:
- daily_rate("250.00", "2026-05-01") -> "0.6849"
- annual_charge("250.00", "2026-05-01", "2026-05-31") -> "21.23"
