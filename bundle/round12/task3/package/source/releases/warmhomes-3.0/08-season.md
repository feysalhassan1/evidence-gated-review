# 8 Winter uplift

8.1 `season_uplift(amount, month)` returns an award amount after any winter uplift. `amount` is a `Decimal` of 0 or more. `month` is an integer from 1 (January) to 12 (December). Any other value raises `ValueError`.

8.2 Where `month` is 11 (November), 12 (December), 1 (January) or 2 (February), the result is `amount` multiplied by 1.08.

8.3 For every other month the result is `amount` unchanged.
