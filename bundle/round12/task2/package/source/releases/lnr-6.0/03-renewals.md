# LNR 6.0, section 3: Renewals

3.1 A loan can be renewed at most three times. A renewal asked for when the loan has already been
renewed three times is refused.

3.2 A loan cannot be renewed while one or more holds are waiting for the item.

3.3 A loan can be renewed on any day up to and including its return date. An overdue loan
cannot be renewed.

3.4 On renewal the new return date is the loan period in days after the day of renewal. If that
is earlier than the current return date, the current return date is kept. The new return date is
not moved for closed days or Sundays.

3.5 The number of renewals so far and the number of holds waiting are counts (0.7). The loan
period is a whole number from 1 to 90.

Function: renew(due, today, renewals_so_far, loan_days, holds_waiting) -> the new return date,
or None when the renewal is refused

Examples:
- renew("2027-03-10", "2027-03-05", 0, 21, 0) -> "2027-03-26"
- renew("2027-03-10", "2027-03-05", 3, 21, 0) -> None
