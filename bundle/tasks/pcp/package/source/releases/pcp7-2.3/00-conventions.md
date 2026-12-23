# PCP-7 Patch Compliance Policy - v2.3

## 0. Conventions

0.1 Tiers. Every asset is tier 1 (critical service), tier 2 (business service)
or tier 3 (everything else), given as the integer 1, 2 or 3. Any other tier
is invalid input.

0.2 Rounding. Wherever this policy says "rounded", it means rounded half up to
one decimal place: 72.25 -> 72.3, 72.24 -> 72.2, 0.05 -> 0.1. Rounding half to
even (which gives 72.2 for 72.25, and is what Python's built-in round() does)
is not compliant.

0.3 Time. All times are UTC. A datetime without timezone information is taken
as UTC. A datetime with timezone information is converted to UTC before any
rule is applied.

0.4 Invalid input. An implementation raises ValueError for input outside the
domains defined in this policy. It never guesses.

0.5 Severity names are the lowercase strings "none", "low", "medium", "high"
and "critical".

0.6 Errata. errata.md is part of this release. An erratum overrides the text
of the section it amends.
