## 17. Time limit for complaints

17.1 A complaint about a bill is in time if it is made within 12 months
from the date of the bill: the last day is the same day and month one year later. A complaint made on the last day of that period is
in time.

17.2 Where the last day of the period is a Sunday or a public holiday, the period is extended
to the next working day.

17.3 A complaint dated before the bill is invalid input.

Functions:
- last_day(bill, holidays=()) -> date: the last day on which a complaint is in time
- in_time(bill, complaint, holidays=()) -> True or False

Examples:
- last_day("2028-02-29") -> "2029-02-28"
- in_time("2028-02-29", "2029-03-01") -> False
