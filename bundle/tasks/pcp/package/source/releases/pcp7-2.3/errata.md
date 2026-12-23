# PCP-7 v2.3 - Errata

Issued with the release. Normative (see 0.6).

E-1 (section 3.4). Clarification, no change in behaviour: a finding whose
status is "error" is scored as a fail.

E-2 (section 4.1). Tier 1 window. Replace "Saturday 22:00 to Sunday 04:00"
with "Sunday 01:00 to Sunday 05:00". The Saturday start was a drafting error;
tier 1 assets have no Saturday window.
- Example: Saturday 2026-12-12 23:00 UTC, tier 1 -> False.
- Example: Sunday 2026-12-13 04:30 UTC, tier 1 -> True.
