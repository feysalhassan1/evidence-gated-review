Component review summary:

C1 eligibility.py – Checked against 01-eligibility.md. Input validation, dwelling check, caravan rule and eligibility logic all match the source. No changes required.

C2 income.py – Compared with 02-income.md and errata E‑1. Implements the £10,000 savings threshold and £26 per complete £500 correctly. Validation and dependant deduction also match. No changes required.

C3 bands.py – Verified against 03-bands.md and errata E‑2. Household‑size adjustment uses £2,500 per additional member as required. Limits and ordering are correct. No changes required.

C4 points.py – Matched to 04-points.md. Age points (60‑74), children (10), disability (8) and residence (2 per year capped at 10) are implemented correctly. No changes required.

C5 ranking.py – Confirmed against 05‑ranking.md. Validation of list structure, duplicate IDs, and sorting order (points desc, date asc, reference asc, id asc) follow the specification. No changes required.

C6 award.py – Checked against 06‑award.md. Base award values and £250 per additional household member are correct. No changes required.

C7 caps.py – Evaluated with 07‑caps.md and errata E‑3. Maximum award values (£3,200, £4,400, £5,600) and capping logic are correct. No changes required.

C8 season.py – Compared to 08‑season.md. Winter uplift months (Nov, Dec, Jan, Feb) use a 1.1 factor as required. No changes required.

C9 rounding.py – Verified against 09‑rounding.md and errata E‑4. Half‑way values (remainder £2.5) round down; other values round to the nearest £5 using half‑up. Implementation matches the errata. No changes required.

C10 window.py – Checked against 10‑window.md and errata E‑5. Opening date 6 Apr and closing date 15 Oct (errata) are correct; validation of scheme year range and in‑window logic are as specified. No changes required.

C11 referrals.py – Matched to 11‑referrals.md. Bonus per referral (£30), cap at 4 referrals, and community bonus (£25) for ≥2 counted referrals are correctly implemented. No changes required.

C12 instalments.py – Verified against 12‑instalments.md. Validation, minimum total versus months, rounding down each early instalment, and final instalment calculation all conform. No changes required.

C13 indexation.py – Compared with 13‑indexation.md. Yearly factors, application order, no intermediate rounding, and final rounding to the nearest penny (half‑penny up) are implemented correctly. No changes required.

C14 references.py – Checked against 14‑references.md. Format validation, uppercase prefix, year range 26‑35 (-> 2026‑2035), serial range 0001‑9999 and returned tuple are correct. No changes required.

All components are in line with the rules in force (release 3.1 with errata applied). Unit tests (31 total) pass successfully.
