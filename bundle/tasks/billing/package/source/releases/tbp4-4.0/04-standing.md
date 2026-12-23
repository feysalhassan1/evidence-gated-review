## 4. Standing charge

4.1 The standing charge is a daily amount that depends on the plan.

| Plan | Daily amount |
|---|---|
| S | 0.2740 |
| E | 0.3110 |
| B | 0.9050 |

4.2 For a billing period from start to end (0.4), each day of the period is charged at the
daily amount.

4.3 The charge is the exact total over the days of the period, rounded, returned as an amount.

4.4 A billing period of more than 92 days is invalid input. 92 days is accepted.

Function: standing_charge(plan, start, end) -> amount

Examples:
- standing_charge("S", "2027-01-01", "2027-01-31") -> "8.49"
- standing_charge("B", "2027-02-01", "2027-02-28") -> "25.34"
