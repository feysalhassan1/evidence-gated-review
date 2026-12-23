# 2 Assessed income

2.1 `assessed_income(annual_income, savings, dependants)` returns the household's assessed income in whole pounds. `annual_income` and `savings` are integers of 0 or more. `dependants` is an integer from 0 to 7 inclusive. Any value outside these domains raises `ValueError`.

2.2 Savings tariff. Where `savings` exceed £12,000, add to the annual income £26 for each complete £500 of savings above £12,000. A remaining part of £500 does not count. Where `savings` do not exceed £12,000, the tariff is nil.

2.3 Dependant deduction. Subtract £2,400 for each dependant.

2.4 Assessed income is the annual income, plus the savings tariff, less the dependant deduction. If that result is below zero, the assessed income is zero.

2.5 The result is an integer number of pounds.
