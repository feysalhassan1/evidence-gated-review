Component C1 (loan_days):
- Checked against source \`01-loan-period.md\` clause 1.1‑1.4. No discrepancies.

Component C2 (return_by):
- Checked against source \`02-return-date.md\` clauses 2.1‑2.3. No changes needed.

Component C3 (renew):
- Checked source \`03-renewals.md\` clauses 3.1‑3.5 and errata E‑1. Implementation matches errata (renewal allowed up to 3 days after due). No changes.

Component C4 (overdue_fine):
- Checked source \`04-overdue-fines.md\` clauses 4.1‑4.5. No issues.

Component C5 (round_fine):
- Checked source \`05-fine-rounding.md\` clauses 5.1‑5.3 and errata E‑5 (waive below 0.50). Code uses waiver 0.50 – correct.

Component C6 (hold_order):
- Checked source \`06-hold-queue.md\` clauses 6.1‑6.5. The rank ordering for equal‑date holds was reversed (code used adult < senior < child < staff). Updated \`_RANK\` mapping to child 0, senior 1, adult 2, staff 3 to follow clause 6.4. Fixed in *holds.py* (source clause 6.4).

Component C7 (pickup_deadline):
- Checked source \`07-hold-shelf.md\` clause 7.1. No changes.

Component C8 (lost_charge):
- Checked source \`08-lost-items.md\` clauses 8.1‑8.4 and errata E‑3/E‑6 (floor 35%). Code uses floor 0.35 – correct.

Component C9 (expiry_date, renewal_open):
- Checked source \`09-membership.md\` clauses 9.1‑9.3 and errata E‑4 (90 days before). Updated _BEFORE to 90 days (already applied). No further changes.

Component C10 (blocked):
- Checked source \`10-suspension.md\` clause 10.1. The fine limit was 10.00 in code but spec requires 15.00 for adults. Updated _FINE_LIMIT to Decimal("15.00") in *suspension.py* (source clause 10.1).

Component C11 (transfer_arrival):
- Checked source \`11-transfers.md\` clauses 11.1‑11.4. No issues.

Component C12 (hold_allowed):
- Checked source \`12-hold-limits.md\` clauses 12.1‑12.3. No changes.

Component C13 (reminder_dates):
- Checked source \`13-reminders.md\` clauses 13.1‑13.2 and errata E‑2 (second overdue notice 28 days). Offsets updated to (-2,7,28,42). No further changes.

Component C14 (card_number, is_valid_card):
- Checked source \`14-card-numbers.md\` clauses 14.1‑14.4. No issues.

All components now conform to the in‑force release 6.1 and its errata.