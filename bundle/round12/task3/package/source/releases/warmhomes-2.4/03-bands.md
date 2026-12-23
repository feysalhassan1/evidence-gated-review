# 3 Grant bands

3.1 `grant_band(assessed, household_size)` returns the grant band for an assessed income. `assessed` is an integer of 0 or more. `household_size` is an integer from 1 to 8 inclusive. Any other value raises `ValueError`.

3.2 Standard limits. Band A applies where `assessed` is £10,000 or less. Band B applies where `assessed` is more than £10,000 and £15,000 or less. Band C applies where `assessed` is more than £15,000 and £20,000 or less. Band D applies where `assessed` is more than £20,000.

3.3 Household adjustment. Household size does not adjust the limits in 3.2.

3.4 The band is the first of A, B, C, D, taken in that order, whose limit is at least `assessed`. Band D has no upper limit.

3.5 The result is one of the strings "A", "B", "C" and "D".
