# 13 Indexation

13.1 `indexed_award(amount, from_year, to_year)` returns `amount` after annual uplifts. `amount` is a `Decimal` of 0 or more. `from_year` and `to_year` are integers from 2026 to 2030 inclusive, and `to_year` is not less than `from_year`. Any other value raises `ValueError`.

13.2 For each scheme year after `from_year` up to and including `to_year`, multiply by the factor for that year:
- 2027: 1.05;
- 2028: 1.04;
- 2029: 1.03;
- 2030: 1.03.

13.3 Apply the factors in ascending year order. No intermediate rounding is done.

13.4 After the last factor, round the result to the nearest penny (two decimal places). A half penny is rounded up.
