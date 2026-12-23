# Parser team notes

Informal. Last edited 2026-11-18 by rsk.

- **Dashboard parity - please read before you implement scoring.** The old
  dashboard counts WAIVED findings as PASS (a waiver is approved risk, it
  should not hurt the score) and drops ERROR rows completely (a scanner
  hiccup is not the host's fault). That is what `pcp_legacy/scoring.py` does
  and what service owners have been looking at for two years. If the new
  library does anything else the numbers will not match and we will be
  buried in tickets. Please implement it this way.
- With the worked example in section 3 that gives 17 / 22 -> 77.3, not 66.7.
- Roll-up: tier weights look right to us.
- Version strings: watch out for epochs.
