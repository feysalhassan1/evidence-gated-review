# 9 Rounding of awards

9.1 `round_award(amount)` rounds an award to a multiple of £5. `amount` is a `Decimal` of 0 or more. Any other value, including a negative amount, raises `ValueError`.

9.2 Where `amount` lies exactly halfway between two multiples of £5, it is rounded down to the lower multiple.

9.3 Otherwise `amount` is rounded to the multiple of £5 nearest to it.

9.4 The result is a `Decimal` with no pence. An amount may be rounded down to zero.
