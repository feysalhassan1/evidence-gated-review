## 13. Payment plan instalments

13.1 A payment plan has count monthly instalments. count is an integer from 1 to 24; anything
else is invalid input.

13.2 Instalment k (k = 1, 2, ..., count) is due on the last day of the period of k months
beginning with the start date of the plan (11.3).

13.3 Where that day is not a working day (0.5), the instalment is due on the previous working
day.

Function: instalment_dates(start, count, holidays=()) -> list of dates, in order

Example:
- instalment_dates("2027-01-31", 1) -> ["2027-02-27"]
