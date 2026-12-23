# LNR 6.1, section 13: Reminders

13.1 A member receives four reminders for each loan, in this order: a courtesy reminder 2 days
before the return date, a first overdue notice 7 days after it, a second overdue notice 21 days
after it and a final notice 42 days after it. "N days before D" is the date N calendar days
earlier than D.

13.2 Reminders are sent only on open days (0.4). A courtesy reminder that falls on a day that is
not an open day is sent on the previous open day. An overdue or final notice that falls on a day
that is not an open day is sent on the next open day.

Function: reminder_dates(due, closed=()) -> list of four dates, in the order of 13.1

Examples:
- reminder_dates("2027-03-10") -> ["2027-03-08", "2027-03-17", "2027-03-31", "2027-04-21"]
