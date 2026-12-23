Disagreements between previous code and source (including errata):

1. warmhomes/points.py – children points:
   - Code gave 6 points (line with `children_points = 6`).
   - Source clause 4.3 specifies 10 points.

2. warmhomes/award.py – household extra amount:
   - Code added £300 per extra member (`Decimal("300")`).
   - Source clause 6.3 specifies £250 per extra member.

3. warmhomes/caps.py – maximum award values:
   - Code used £3,000 / £4,000 / £5,000 (lines setting `maximum`).
   - Source errata E-3 (section 7.2) sets £3,200 / £4,400 / £5,600.

4. warmhomes/rounding.py – half‑way rounding direction:
   - Code used `ROUND_HALF_UP` (rounded up on exact half).
   - Source errata E-4 (section 9.2) requires rounding down on exact half.

5. warmhomes/window.py – window dates:
   - Code returned opening 1 April and closing 15 October.
   - Source clause 10.2 requires opening 6 April; errata E-5 (section 10.3) changes closing to 15 October (already used), so opening needed adjustment.

6. warmhomes/income.py – savings tariff threshold:
   - Code applied tariff above £6,000.
   - Source errata E-1 (section 2.2) changes threshold to £10,000.

All other components matched the source.
