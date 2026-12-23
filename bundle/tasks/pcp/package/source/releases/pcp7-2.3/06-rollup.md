## 6. Fleet roll-up

6.1 The input is one (score, tier) pair per host, where score is the host
compliance score (section 3), a number from 0 to 100.

6.2 Fleet score = the weighted mean of the host scores, with weight 3 for
tier 1, 2 for tier 2 and 1 for tier 3, rounded (0.2).

6.3 Critical-service cap. If any tier 1 host has a score below 50.0, the
fleet score is capped at 79.9, i.e. it becomes min(fleet score, 79.9).
Hosts in tier 2 and tier 3 never trigger the cap.

6.4 With no hosts the fleet score is 100.0.

6.5 A score outside 0 - 100 or an invalid tier is invalid input (0.4).

Function: rollup(hosts) -> float
hosts is an iterable of (score, tier) pairs.

Examples:
- [(90.0, 1), (60.0, 2), (30.0, 3)] -> (270 + 120 + 30) / 6 = 70.0
- [(40.0, 1), (100.0, 1), (100.0, 1), (100.0, 1)] -> mean 85.0, a tier 1
  host is below 50.0 -> 79.9
