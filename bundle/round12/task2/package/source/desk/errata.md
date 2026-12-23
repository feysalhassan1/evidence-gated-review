# LNR 6.1 - Errata (service desk copy)

Kept by the central service desk for the counters. Brought up to date on 2026-09-14.

E-1 (section 3.3). Late renewal. Replace "An overdue loan cannot be renewed." with "A loan can
also be renewed up to and including 3 days after its return date; later than that it cannot be
renewed."
- Example: renew("2027-03-10", "2027-03-13", 0, 21, 0) -> "2027-04-03".

E-2 (section 13.1). Replace "a second overdue notice 21 days after it" with "a second overdue
notice 28 days after it".
- The example of section 13 becomes: reminder_dates("2027-03-10") -> ["2027-03-08",
  "2027-03-17", "2027-04-07", "2027-04-21"].

E-3 (section 8.2). Replace "never less than 30 percent of the price" with "never less than 40
percent of the price".
