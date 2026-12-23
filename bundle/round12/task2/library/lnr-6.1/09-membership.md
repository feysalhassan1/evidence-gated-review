# LNR 6.1, section 9: Membership

9.1 A membership runs from its start date for: adult 3 years, staff 3 years, senior 5 years,
child 2 years.

9.2 The membership expires on the day before the anniversary of the start date that many years
later. The anniversary of 29 February in a year that is not a leap year is 1 March.

9.3 A membership can be renewed from 60 days before its expiry date up to and including 30 days
after it. "N days before D" is the date N calendar days earlier than D.

Functions: expiry_date(start, member_class) -> date; renewal_open(expiry, today) -> True or False

Examples:
- expiry_date("2027-03-15", "adult") -> "2030-03-14"
- renewal_open("2030-06-30", "2030-07-30") -> True
