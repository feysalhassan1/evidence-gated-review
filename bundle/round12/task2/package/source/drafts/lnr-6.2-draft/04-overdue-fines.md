# LNR 6.2 (draft), section 4: Overdue fines

DRAFT for consultation, release 6.2. Not approved. It has no standing until the register
shows it as approved and in force.

4.1 The daily fine for an overdue item is: book 0.25, dvd 1.00, magazine 0.10, laptop 5.00.

4.2 No fine is due when the item is returned on or before its return date, or within the grace
period: up to and including 3 days after the return date.

4.3 Otherwise every day after the return date, up to and including the day of return, is
charged at the daily fine, except days that are not open days (0.4). The days of the grace
period are charged too.

4.4 The fine for one item is at most: book 8.00, dvd 12.00, magazine 2.00, laptop 50.00.

4.5 The fine is returned as an amount (0.2). It is not rounded here; section 5 rounds what the
member is asked to pay.

Function: overdue_fine(item_type, due, returned, closed=()) -> amount

Examples:
- overdue_fine("dvd", "2027-03-01", "2027-03-04") -> "0.00"
- overdue_fine("magazine", "2027-03-01", "2027-03-08") -> "0.60"
