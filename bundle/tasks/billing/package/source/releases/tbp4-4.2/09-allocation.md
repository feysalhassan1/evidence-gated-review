## 9. Allocating a payment

9.1 An open invoice is given as (id, due date, fees, principal). id is text; fees and
principal are amounts. Invoices are given as a list or tuple. Two invoices with the same id are
invalid input.

9.2 Order. Invoices are taken in order of due date, earliest first. Invoices with the same due
date are taken in ascending order of id, compared as plain text.

9.3 Fees first. The payment first settles fees, invoice by invoice in the order of 9.2, across
all invoices. Only when the fees of every invoice are settled does it settle principal, again
in the order of 9.2.

9.4 allocate(payment, invoices) returns the total amount applied to each invoice as a list of
amounts, one for each invoice, in the order in which the invoices were given (not the order
of 9.2).

9.5 unallocated(payment, invoices) returns the part of the payment that is left when every
invoice is settled in full, as an amount ("0.00" when nothing is left).

Functions: allocate(payment, invoices) -> list of amounts; unallocated(payment, invoices) -> amount

Examples:
- allocate("50.00", [("B2", "2027-02-01", "5.00", "40.00"), ("A1", "2027-01-10", "0.00", "30.00")]) -> ["20.00", "30.00"]
- unallocated("100.00", [("B2", "2027-02-01", "5.00", "40.00"), ("A1", "2027-01-10", "0.00", "30.00")]) -> "25.00"
