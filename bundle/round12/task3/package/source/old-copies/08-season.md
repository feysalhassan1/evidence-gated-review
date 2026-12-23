# 8 Winter uplift

8.1 `season_uplift(amount, month)` returns an award amount after the winter uplift. `amount` is a `Decimal` of 0 or more and `month` is an integer from 1 to 12.

8.2 In November, December, January and February the result is `amount` multiplied by 1.12.

8.3 In every other month the amount is unchanged.
