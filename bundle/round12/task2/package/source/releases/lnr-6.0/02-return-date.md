# LNR 6.0, section 2: Return date

2.1 The return date of a loan is the loan period in days after the day of issue (0.5).

2.2 If that day is not an open day (0.4), the return date is the next open day.

2.3 The loan period is a whole number from 1 to 90. Any other value is invalid input.

Function: return_by(issued, loan_days, closed=()) -> date

Examples:
- return_by("2027-03-01", 21) -> "2027-03-22"
- return_by("2027-03-01", 6) -> "2027-03-08"
