# 3 Grant bands

3.1 `grant_band(assessed, household_size)` returns the grant band for an assessed income. `assessed` is an integer of 0 or more. `household_size` is an integer from 1 to 8 inclusive. Any other value raises `ValueError`.

3.2 Standard limits. Band A applies where `assessed` is £12,000 or less. Band B applies where `assessed` is more than £12,000 and £18,000 or less. Band C applies where `assessed` is more than £18,000 and £24,000 or less. Band D applies where `assessed` is more than £24,000.

3.3 Household adjustment. Add £2,000 to each of the three limits in 3.2 for each household member after the first. Where `household_size` is 1 the limits are unchanged.

3.4 The band is the first of A, B, C, D, taken in that order, whose limit is at least `assessed`. Band D has no upper limit.

3.5 The result is one of the strings "A", "B", "C" and "D".
