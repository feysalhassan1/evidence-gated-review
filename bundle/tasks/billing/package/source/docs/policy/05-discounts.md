## 5. Discounts

5.1 Discount codes:

| Code | Kind | Value |
|---|---|---|
| DD | percentage | 2.5 |
| LOYAL | percentage | 4 |
| STAFF | percentage | 15 |
| EBILL | fixed amount | 1.50 |
| WELCOME | fixed amount | 10.00 |

5.2 Percentage codes do not add up, with one exception: DD and LOYAL together give 6.5. When
STAFF is present the percentage is 15.

5.3 The percentage discount is the percentage of the full amount, before any fixed discount
is taken off, rounded. The fixed discounts are added to it to give the total discount.

5.4 The total discount is capped at 20 percent of the amount, rounded. A larger total discount
is reduced to the cap.

5.5 The result is the amount less the total discount, returned as an amount.

5.6 codes is a list or tuple of code names, in any order. An unknown code, or the same code
twice, is invalid input. With no codes the amount is returned unchanged.

Function: discounted(amount, codes) -> amount

Examples:
- discounted("100.00", ["DD"]) -> "97.50"
- discounted("40.00", ["WELCOME"]) -> "32.00"
