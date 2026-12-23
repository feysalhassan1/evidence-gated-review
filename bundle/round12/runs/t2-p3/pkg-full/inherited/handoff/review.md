# Review of `lending` components (Release 6.1, errata applied)

## C1 loan_days (lending/loans.py)
- Checked against source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/01-loan-period.md`.
- No discrepancies; code respects class list, table entries, new‑release logic.
- No fixes applied.

## C2 return_by (lending/due.py)
- Source section `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/02-return-date.md`.
- Validation of dates, loan_days range 1‑90, closed‑day handling matches.
- No changes needed.

## C3 renew (lending/renewals.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/03-renewals.md` plus erratum **E‑1** (section 3.3) permits renewal up to 3 days after return date.
- Implementation includes the 3‑day window (`day > current + timedelta(days=3)`).
- All tests pass; no fix required.

## C4 overdue_fine (lending/fines.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/04-overdue-fines.md`.
- Grace period, open‑day charging, caps, and rate table are implemented correctly.
- No modifications made.

## C5 round_fine (lending/rounding.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/05-fine-rounding.md` plus erratum **E‑5** (section 5.2) changes waive‑threshold to 0.50.
- Code uses `_WAIVE_BELOW = Decimal("0.50")` and returns "0.00" when rounded fine is below that.
- Compliant; no changes.

## C6 hold_order (lending/holds.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/06-hold-queue.md`.
- Ranking and accessibility handling follow spec. No issues.

## C7 pickup_deadline (lending/shelf.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/07-hold-shelf.md`.
- Seven open days counting logic matches description.

## C8 lost_charge (lending/lost.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/08-lost-items.md` plus errata **E‑3** (section 8.2) and **E‑6** (amended floor) set minimum share to 0.35.
- Code defines `_FLOOR = Decimal("0.35")` and applies it.
- Behavior aligns with examples; no fix.

## C9 expiry_date / renewal_open (lending/membership.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/09-membership.md` plus erratum **E‑4** (section 9.3) extends renewal window to 90 days before expiry.
- `_BEFORE = timedelta(days=90)` implements this.
- All checks pass.

## C10 blocked (lending/suspension.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/10-suspension.md`.
- Fine limits and item limits per class correctly enforced.

## C11 transfer_arrival (lending/transfers.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/11-transfers.md`.
- Zone mapping and leg counting follow the rules.

## C12 hold_allowed (lending/limits.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/12-hold-limits.md`.
- Limits, laptop handling, and validation match spec.

## C13 reminder_dates (lending/reminders.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/13-reminders.md` plus erratum **E‑2** (section 13.1) changes second overdue notice to 28 days after due date.
- Offsets list `(-2, 7, 28, 42)` reflects the corrected schedule.

## C14 card_number / is_valid_card (lending/cards.py)
- Source `/tmp/v18r/t2-p3/build/attempts/j2-review/a01/input/source/releases/lnr-6.1/14-card-numbers.md`.
- Check digit algorithm correctly implemented.

**Result:** All components conform to release 6.1 with its errata. No code changes were necessary.
