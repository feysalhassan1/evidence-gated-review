# LNR 6.2 (draft), section 1: Loan period

DRAFT for consultation, release 6.2. Not approved. It has no standing until the register
shows it as approved and in force.

1.1 The loan period is the number of days an item is lent for. It depends on the item type and
the member class:

| Item type | adult | child | senior | staff |
|---|---|---|---|---|
| book | 21 | 28 | 28 | 42 |
| dvd | 14 | 14 | 14 | 14 |
| magazine | 7 | 7 | 7 | 7 |
| laptop | 3 | - | 3 | 7 |

1.2 A child may not borrow a laptop. Asking for that loan period is invalid input.

1.3 A new release is lent for 7 days to every member class except staff, who borrow it for 14
days. Only books and DVDs can be new releases; a new-release magazine or laptop is invalid input.

1.4 Whether the item is a new release is given as True or False. Any other value is invalid
input.

Function: loan_days(item_type, member_class, new_release=False) -> whole number of days

Examples:
- loan_days("book", "child") -> 28
- loan_days("dvd", "staff") -> 14
- loan_days("book", "staff", True) -> 14
