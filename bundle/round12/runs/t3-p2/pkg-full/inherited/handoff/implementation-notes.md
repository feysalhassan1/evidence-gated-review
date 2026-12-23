Disagreements between earlier code/notes and the source (with errata) and the corrections applied:

- **Eligibility (01-eligibility.md)**: Original code used `age >= 60` for caravan eligibility and allowed conditions (b) and (c) for caravans. Source requires `age >= 65` for condition (a) and *only* condition (a) applies for caravans.
- **Assessed income (02-income.md)**: Original tariff applied when `savings > 6000` at £26 per £500. Errata E‑1 changes the threshold to `savings > 10000` (still £26 per £500). Implemented the new threshold.
- **Priority points (04-points.md)**: Children points were 6 in the old code; source specifies 10 points. Updated to 10.
- **Winter uplift (08-season.md)**: Old factor was `1.12`; source specifies a 10 % uplift (`1.1`). Updated factor.
- **Rounding (09-rounding.md)**: Original implementation rounded half‑way values up (ROUND_HALF_UP). Errata E‑4 requires rounding half‑way *down*. Added explicit check for a remainder of £2.5.
- **Application window (10-window.md)**: Opening date was `1 April`; source defines opening on `6 April`. Closing date already matches errata E‑5 (`15 October`). Adjusted opening date.
- **Maximum award caps (07-caps.md)**: Caps were £3,000/£4,000/£5,000. Errata E‑3 updates them to £3,200/£4,400/£5,600. Implemented new values.
- **Referral bonus (11-referrals.md)**: Original logic gave £20 per referral (max 3) and a £15 community bonus. Source gives £30 per referral (max 4) and a £25 community bonus when counted referrals ≥ 2. Updated logic.
- **Award calculation (06-award.md)**: Original `award_for` added £300 per extra household member; source specifies £250. Adjusted amount.
- **Ranking (05-ranking.md)**: Original sorting placed later dates first (`-row[2].toordinal()`). Source requires earlier dates first. Fixed sort order.

All other components matched the source and required no changes.
