## 4. Patch windows

4.1 Patching may start only inside the asset's patch window (times per 0.3):
- Tier 1: Saturday 22:00 to Sunday 04:00.
- Tier 2: Tuesday and Thursday, 01:00 to 04:00.
- Tier 3: every day, 00:00 to 06:00.

4.2 The start of a window is inclusive; the end is exclusive.

4.3 Change freeze. No window is open at any time on a date that is a holiday
(section 7.2). The date is the UTC date of the timestamp.

4.4 An invalid tier is invalid input (0.4).

Function: in_patch_window(ts, tier, holidays=()) -> bool
ts is a datetime; holidays is a collection of dates.

Examples:
- Tuesday 2026-12-15 01:00 UTC, tier 2 -> True
- Tuesday 2026-12-15 05:00 UTC, tier 2 -> False
- Friday 2026-12-25 03:00 UTC, tier 3, with 2026-12-25 a holiday -> False
