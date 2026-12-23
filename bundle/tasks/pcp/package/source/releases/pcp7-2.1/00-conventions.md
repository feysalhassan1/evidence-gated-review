# PCP-7 Patch Compliance Policy - v2.1

## 0. Conventions

0.1 Tiers. Every asset is tier 1 (critical service), tier 2 (business service)
or tier 3 (everything else), given as the integer 1, 2 or 3. Any other tier
is invalid input.

0.2 Rounding. Wherever this policy says "rounded", it means rounded to one decimal place.

0.3 Time. All times are UTC. A datetime without timezone information is taken
as UTC. A datetime with timezone information is converted to UTC before any
rule is applied.

0.4 Invalid input. An implementation raises ValueError for input outside the
domains defined in this policy. It never guesses.

0.5 Severity names are the lowercase strings "none", "low", "medium", "high"
and "critical".
