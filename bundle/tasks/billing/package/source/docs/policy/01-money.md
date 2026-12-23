## 1. Money handling

1.1 to_money(value) returns value as an amount (0.1), rounded (0.2). Unlike other functions it
accepts a negative value and any number of decimal places.

1.2 Text is an amount only in the exact form of 0.1: no spaces, no plus sign, no exponent, no
thousands separator, at least one digit before a decimal point and at least one after it. So
"1e3", "+1", " 1", "1,000", ".5", "5." and "" are invalid input.

1.3 split_even(total, parts) splits an amount into instalments. parts is an integer from 1 to
60; anything else is invalid input. Each instalment is total divided by parts, rounded down to
a whole penny. The pennies left over are added one penny each to the latest instalments, working
backwards from the last.

1.4 The instalments are returned as a list of amounts, earliest first. They always add up to
total exactly.

Functions: to_money(value) -> amount; split_even(total, parts) -> list of amounts

Examples:
- to_money("2.675") -> "2.68"
- to_money(-3) -> "-3.00"
- split_even("100.00", 3) -> ["33.33", "33.33", "33.34"]
