## 16. Interest on security deposits

16.1 A security deposit earns simple interest while the company holds it.

16.2 Interest runs from the day after the deposit is received up to and including the day
before it is refunded. Neither the day of receipt nor the day of the refund earns interest.

16.3 The rate is 3 percent a year.

16.4 A year is taken as 365 days, or as 366 days in a leap year. One day's interest is the deposit
multiplied by the rate and divided by that number of days.

16.5 The interest is the sum of the interest of the days that earn it, rounded.

16.6 A refund dated before the receipt is invalid input. Where no day earns interest, the
interest is "0.00".

Function: deposit_interest(deposit, received, refunded) -> amount

Examples:
- deposit_interest("50.00", "2027-03-01", "2027-03-07") -> "0.02"
- deposit_interest("500.00", "2027-03-01", "2027-03-01") -> "0.00"
