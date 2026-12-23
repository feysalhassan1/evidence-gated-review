Component C1 (eligibility): Checked against 01-eligibility.md (sections 1.1‑1.5). No discrepancies; implementation matches rules.

Component C2 (income): Checked against 02-income.md with errata E‑1 applied. Implementation uses £10,000 threshold and £26 per £500, correct.

Component C3 (bands): Checked against 03-bands.md with errata E‑2 applied. Code uses £2,500 per extra household member, matching corrected limits.

Component C4 (points): Checked against 04-points.md. Implementation follows age, children, disability, residence rules.

Component C5 (ranking): Checked against 05-ranking.md. Sorting logic matches spec.

Component C6 (award): Checked against 06-award.md. Base award and per‑person uplift correct.

Component C7 (caps): Checked against 07-caps.md with errata E‑3 applied. Updated maximums (£3,200/£4,400/£5,600) are used.

Component C8 (season): Checked against 08-season.md. **Fixed** multiplier from 1.12 to 1.1 as required by section 8.2 (10 % uplift).

Component C9 (rounding): Checked against 09-rounding.md with errata E‑4 applied. Half‑way case rounds down – code already implements this.

Component C10 (window): Checked against 10-window.md with errata E‑5 applied. Closing date set to 15 October – code correct.

Component C11 (referrals): Checked against 11-referrals.md. **Fixed** calculation: now counts up to 4 referrals at £30 each and adds a £25 community bonus when ≥2 referrals, per sections 11.2 and 11.3.

Component C12 (instalments): Checked against 12-instalments.md. **Fixed** final instalment calculation: `last = total - each*(months-1)` so the sum of all instalments equals the original total, as required by sections 12.3‑12.4.

Component C13 (indexation): Checked against 13-indexation.md. Implementation matches factor table and rounding.

Component C14 (references): Checked against 14-references.md. Implementation validates format, case, year range, and serial correctly.

All components now conform to the rules in force (release 3.1 with errata applied). No test failures remain.
