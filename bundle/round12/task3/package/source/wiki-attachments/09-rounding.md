# 9 Rounding of awards

9.1 `round_award(amount)` rounds an award to a multiple of £10.

9.2 An amount exactly halfway between two multiples of £10 is rounded up to the higher multiple.

9.3 Otherwise the award is rounded to the nearest multiple of £10.

9.4 The result is a `Decimal` with no pence.
