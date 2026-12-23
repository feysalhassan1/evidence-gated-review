## 8. Late payment fee

8.1 No fee is due where payment is made on or before the due date, or within the grace period:
up to and including 7 days after the due date (0.7).

8.2 Otherwise the fee is 2 percent of the balance for each period of 30 days, or part of such
a period, counted from the due date. Payment 8 to 30 days after the due date is one period, 31
to 60 days two periods, and so on.

8.3 The fee is rounded. A fee that is due is at least 5.00. It is at most 15 percent of the
balance, rounded. Where the minimum and the maximum conflict, the maximum governs.

8.4 No fee is due on a balance below 10.00. A balance of exactly 10.00 can incur a fee.

Function: late_fee(balance, due, paid) -> amount

Examples:
- late_fee("500.00", "2027-03-01", "2027-03-08") -> "0.00"
- late_fee("500.00", "2027-03-01", "2027-03-09") -> "10.00"
- late_fee("500.00", "2027-03-01", "2027-04-01") -> "20.00"
