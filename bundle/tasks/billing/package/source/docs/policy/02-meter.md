## 2. Consumption from meter readings

2.1 A reading is a non-negative integer. A meter has between 4 and 8 dial digits, given as an
integer. A reading with more digits than the meter has is invalid input.

2.2 Where the current reading is not lower than the previous reading, the consumption is
current - previous.

2.3 Where the current reading is lower than the previous reading, the dial has passed zero
once: the consumption is current + 10^digits - previous.

2.4 A consumption of more than 40 percent of the dial range (0.4 x 10^digits) is implausible
and is invalid input. Exactly 40 percent is accepted.

Function: consumption(previous, current, digits) -> integer

Examples:
- consumption(1200, 1450, 5) -> 250
- consumption(9990, 15, 4) -> 25
