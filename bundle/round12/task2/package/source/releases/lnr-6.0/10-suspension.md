# LNR 6.0, section 10: Blocked borrowing

10.1 A member's borrowing is blocked when the fines owed are more than 20.00. For a child the
limit is more than 5.00.

10.2 Borrowing is also blocked when 5 or more of the member's items are overdue. For a child the
limit is 3 or more.

10.3 The fines owed are an amount (0.2). The number of overdue items is a count (0.7).

Function: blocked(owed, overdue_items, member_class) -> True or False

Examples:
- blocked("14.99", 0, "adult") -> False
- blocked("5.01", 0, "child") -> True
