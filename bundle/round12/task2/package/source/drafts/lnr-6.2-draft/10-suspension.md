# LNR 6.2 (draft), section 10: Blocked borrowing

DRAFT for consultation, release 6.2. Not approved. It has no standing until the register
shows it as approved and in force.

10.1 A member's borrowing is blocked when the fines owed are 10.00 or more. For a child the limit
is 5.00 or more.

10.2 Borrowing is also blocked when 5 or more of the member's items are overdue. For a child the
limit is 3 or more.

10.3 The fines owed are an amount (0.2). The number of overdue items is a count (0.7).

Function: blocked(owed, overdue_items, member_class) -> True or False

Examples:
- blocked("9.99", 0, "adult") -> False
- blocked("5.00", 0, "child") -> True
