# TBP-4 Tariff and Billing Policy - v4.2

Working copy kept by the service desk. Consolidated to erratum E-4; later errata are not worked in.

## 0. Conventions

0.1 Money. An amount of money is given as text: an optional minus sign, one or more digits,
and optionally a decimal point followed by one or more digits ("12", "12.5", "-0.75",
"1203.455"). An integer is also accepted (12). An amount is returned as text with exactly two
decimal places and no plus sign ("12.50", "-0.75", "0.00"). Zero is always returned as "0.00",
never as "-0.00". A float is not an amount: it is invalid input (0.6). Unless a clause says
otherwise, an amount given to a function is not negative and is a whole number of pennies
("10.5" and "10.50" are, "10.505" is not); anything else is invalid input.

0.2 Rounding. Wherever this policy says "rounded", it means rounded to two decimal places,
half away from zero: 2.675 -> 2.68, 2.674 -> 2.67, -2.675 -> -2.68. Rounding half to even is
not compliant. Arithmetic is exact: nothing is rounded before the point where a clause says
"rounded".

0.3 Dates. A date is given, and returned, as text in the form YYYY-MM-DD ("2027-02-28"). Text
that is not a real calendar date in exactly that form is invalid input.

0.4 Periods. A period "from A to B" includes both A and B: its length in days is (B - A) + 1.
A period whose end is before its start is invalid input.

0.5 Working days. Monday to Saturday are working days, except public holidays. Sunday is never
a working day. Public holidays are passed to a function as a list, tuple or set of dates (0.3).

0.6 Invalid input. An implementation raises ValueError for input outside the domains this
policy defines, unless the clause says otherwise. It never guesses. True and False are not
numbers.

0.7 Counting days. "N days after D" is the date N calendar days later than D. "N working days
after D" is the Nth working day later than D; D itself is never counted.

0.8 Plans. A tariff plan is "S" (standard), "E" (economy) or "B" (business), as upper-case
text. Any other plan is invalid input.

0.9 Errata. errata.md is part of this release. An erratum overrides the text it amends. Where
two errata conflict, the one with the higher number governs. A withdrawn erratum has no effect.
