## 14. Quarters and charging years

14.1 Quarters begin on 1 February, 1 May, 1 August and 1 November. A quarter ends on the day
before the next quarter begins.

14.2 The charging year runs from 1 April to the following 31 March.

14.3 A charging year has 366 days where 29 February falls within it, and 365 days otherwise.

Functions:
- quarter_bounds(day) -> list of two dates: the first and the last day of the quarter that
  contains day
- charging_year_days(day) -> the number of days, as an integer, in the charging year that
  contains day

Examples:
- quarter_bounds("2027-03-10") -> ["2027-02-01", "2027-04-30"]
- charging_year_days("2026-05-01") -> 365
