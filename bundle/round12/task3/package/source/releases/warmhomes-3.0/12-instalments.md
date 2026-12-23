# 12 Instalments

12.1 `instalments(total, months)` returns a list of `Decimal` amounts, one per month, that add up to `total`. `total` is a `Decimal` of 0 or more. `months` is an integer from 1 to 12 inclusive. Any other value raises `ValueError`.

12.2 Where `total` is less than `months` (in pounds), the plan is invalid and `ValueError` is raised.

12.3 Each of the first `months` minus 1 instalments is `total` divided by `months`, rounded down to the nearest whole pound. Where `months` is 1 there are no such instalments.

12.4 The final instalment is `total` less the sum of the earlier instalments. It may have pence and may be larger than the earlier instalments.
