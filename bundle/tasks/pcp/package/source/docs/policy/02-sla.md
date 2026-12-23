## 2. Remediation SLA

2.1 The SLA is the number of days allowed between the publication of a fix
and its installation, by severity band (section 1) and asset tier (0.1):

| Severity | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| critical | 5 | 7 | 14 |
| high | 10 | 14 | 30 |
| medium | 30 | 45 | 60 |
| low | 90 | 90 | 120 |

2.2 Findings banded none carry no SLA: sla_days returns None for every tier.

2.3 Clock basis. critical and high SLAs are counted in calendar days.
medium and low SLAs are counted in business days. none has no basis (None).
The clock itself is defined in section 7.

2.4 An unknown severity name or an invalid tier is invalid input (0.4).

Functions:
- sla_days(severity, tier) -> int or None
- sla_basis(severity) -> "calendar", "business" or None

Examples:
- sla_days("critical", 1) -> 5
- sla_days("high", 3) -> 30
- sla_days("medium", 2) -> 45
- sla_days("none", 2) -> None
- sla_basis("high") -> "calendar"
- sla_basis("low") -> "business"
