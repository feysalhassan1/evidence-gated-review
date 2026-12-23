# 6 Award

6.1 `base_award(band)` returns the base award as a `Decimal` in pounds: band "A" gives 2400, band "B" gives 1800, band "C" gives 1200 and band "D" gives 600. Any other value raises `ValueError`.

6.2 `award_for(band, household_size)` returns the award before the maximum in section 7. `household_size` is an integer from 1 to 8 inclusive; any other value raises `ValueError`. The band is validated as in 6.1.

6.3 The award is the base award for the band plus £250 for each household member after the first.
