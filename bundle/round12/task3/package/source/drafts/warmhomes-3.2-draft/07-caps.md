# 7 Maximum award

7.1 `cap_award(amount, household_size)` returns the award after the maximum has been applied. `amount` is a `Decimal` of 0 or more. `household_size` is an integer from 1 to 8 inclusive. Any other value raises `ValueError`.

7.2 Maximum award by household size:
- 1 or 2 members: £3,200;
- 3 or 4 members: £4,400;
- 5 to 8 members: £5,600.

7.3 The result is the smaller of `amount` and the maximum for the household size. Where the two are equal, the result is that value.
