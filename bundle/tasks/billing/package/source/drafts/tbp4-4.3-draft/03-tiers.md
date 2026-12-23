## 3. Energy charge

DRAFT for consultation, release 4.3. Not approved.

3.1 units is the consumption in whole units: a non-negative integer.

3.2 Each unit is charged at the rate of the block it falls in. Rates are per unit.

| Plan | Block 1 | Block 2 | Block 3 |
|---|---|---|---|
| S | units 1 to 100: 0.2100 | units 101 to 500: 0.1600 | units 501 and above: 0.1250 |
| E | units 1 to 250: 0.1100 | units 251 to 1000: 0.1350 | units 1001 and above: 0.1900 |
| B | units 1 to 2000: 0.1425 | units 2001 to 10000: 0.1300 | units 10001 and above: 0.1175 |

3.3 The blocks are marginal. Reaching a higher block changes the rate only for the units in
that block; the units in the lower blocks keep their own rates.

3.4 The charge is the exact total over all units, rounded, returned as an amount.

Function: energy_charge(units, plan) -> amount

Examples:
- energy_charge(100, "S") -> "21.00"
- energy_charge(101, "S") -> "21.16"
- energy_charge(600, "S") -> "97.50"
