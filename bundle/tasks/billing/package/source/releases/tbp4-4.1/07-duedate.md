## 7. Payment due date

7.1 The due date follows from the date of issue and the payment terms.

| Terms | Unadjusted due date |
|---|---|
| N14 | 14 days after the date of issue (0.7) |
| N30 | 30 days after the date of issue (0.7) |
| EOM | the last day of the month that follows the month of issue |
| DD | 10 working days after the date of issue (0.7) |

Any other terms are invalid input.

7.2 Where the unadjusted due date under N14, N30 or EOM is not a working day (0.5), the due
date moves to the next working day. A due date under DD is a working day by definition.

7.3 holidays is the list, tuple or set of public holidays (0.5). It may be omitted; then there
are none.

Function: due_date(issued, terms, holidays=()) -> date

Examples:
- due_date("2027-03-01", "N14") -> "2027-03-15"
- due_date("2027-01-03", "N14") -> "2027-01-18"
