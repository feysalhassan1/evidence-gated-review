## 6. Tax

6.1 An invoice is a list or tuple of lines. A line is a pair (net, category). net is an amount
and may be negative (a credit line). category is "domestic", "business" or "exempt"; any other
category is invalid input.

6.2 Rates: domestic 5 percent, business 20 percent, exempt 0 percent.

6.3 Tax is calculated for each category on the total of the net amounts of that category, and
rounded once for each category. It is not calculated or rounded line by line. The tax due is
the sum of the category taxes.

6.4 De minimis. Where the business net total of the invoice is below 50.00, the business
category is taxed at the domestic rate. A negative total is below 50.00. A business net total
of exactly 50.00 is taxed at the business rate.

6.5 An invoice with no lines has a tax due of "0.00".

Function: tax(lines) -> amount

Examples:
- tax([("10.10", "domestic"), ("10.10", "domestic"), ("10.10", "domestic")]) -> "1.52"
- tax([("50.00", "business")]) -> "10.00"
