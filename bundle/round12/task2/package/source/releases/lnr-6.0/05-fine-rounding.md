# LNR 6.0, section 5: Rounding a fine

5.1 A fine to be paid is rounded to the nearest multiple of 0.05. An amount exactly halfway
between two multiples goes up to the higher one.

5.2 A rounded fine below 1.00 is waived: the amount to pay is 0.00.

5.3 Unlike 0.2, the amount given may have up to three decimal places ("0.475"). It is not
negative.

Function: round_fine(amount) -> amount

Examples:
- round_fine("1.03") -> "1.05"
- round_fine("1.025") -> "1.05"
- round_fine("12.375") -> "12.40"
