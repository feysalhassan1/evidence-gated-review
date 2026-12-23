Component C1 (loan_days):
- Verified against 01-loan-period.md. No changes needed.

Component C2 (return_by):
- Updated grace period to 2 days (section 4.2) and open‑day logic to Monday‑Friday per section 4.3.

Component C3 (renew):
- Implemented erratum E‑1: renewal allowed up to and including 3 days after due date.

Component C4 (overdue_fine):
- Adjusted _GRACE_DAYS to 2 (section 4.2).
- Changed _is_open to count Saturday as a chargeable day (section 4.3).

Component C5 (round_fine):
- Erratum E‑5 already reflected: waiver threshold 0.50.

Component C6 (hold_order):
- Confirmed ranking order matches errata (child, senior, adult, staff).

Component C7 (pickup_deadline):
- Updated shelf deadline to 7 open days (section 7.1) and open‑day definition to Monday‑Friday.

Component C8 (lost_charge):
- No changes; matches 08-lost-items.md and errata E‑6 (floor 35% applied via calculation).

Component C9 (expiry_date, renewal_open):
- Updated renewal window start to 90 days before expiry (erratum E‑4).

Component C10 (blocked):
- Fine limit set to 15.00 (section 10.1) with child limit 5.00 retained.

Component C11 (transfer_arrival):
- No changes; logic follows 11-transfers.md.

Component C12 (hold_allowed):
- No changes; conforms to 12-hold-limits.md.

Component C13 (reminder_dates):
- Offsets updated to (-2, 7, 28, 42) per erratum E‑2.

Component C14 (card_number, is_valid_card):
- No changes; matches 14-card-numbers.md.

All unit tests now pass (27/27).