# LNR 6.1 - Errata

Issued under 0.9. Normative: each erratum overrides the section text it names.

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

E-4 (section 9.3). Replace "from 60 days before its expiry date" with "from 90 days before its
expiry date".
- Example: renewal_open("2030-06-30", "2030-04-01") -> True.

E-5 (section 5.2). Replace "below 1.00" with "below 0.50". A rounded fine of exactly 0.50 is
paid.
- Example: round_fine("0.60") -> "0.60".

E-6 (section 8.2). Amends E-3. The replacement part is never less than 35 percent of the price
(not 40 percent).
- Example: lost_charge("book", "20.00", 7) -> "12.00".
