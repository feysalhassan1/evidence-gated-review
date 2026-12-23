## 12. Disconnection notice

12.1 Supply is disconnected for non-payment only after a notice has been served and
seven clear working days (11.5) have passed between the day the notice is served and the day
of disconnection.

12.2 A notice served on a day that is not a working day is treated as served on the next
working day.

12.3 The earliest day of disconnection is the first day allowed by 12.1 that is also allowed
by 12.4.

12.4 Disconnection is not carried out on a day that is not a working day, or on a Saturday.

Function: earliest_disconnection(served, holidays=()) -> date

Examples:
- earliest_disconnection("2027-01-08") -> "2027-01-18"
- earliest_disconnection("2027-01-08", ["2027-01-18"]) -> "2027-01-19"
