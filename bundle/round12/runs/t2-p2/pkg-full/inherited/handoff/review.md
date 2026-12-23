Component C1 (loans.py): Checked against source 01-loan-period.md and errata (none). No issues found.
Component C2 (due.py): Checked against source 02-return-date.md. No issues found.
Component C3 (renewals.py): Checked against source 03-renewals.md and erratum E-1. Implementation correctly allows renewal up to 3 days after due date. No issues found.
Component C4 (fines.py): Checked against source 04-overdue-fines.md. No issues found.
Component C5 (rounding.py): Checked against source 05-fine-rounding.md and erratum E-5. Waive threshold set to 0.50 as required. No issues found.
Component C6 (holds.py): Checked against source 06-hold-queue.md. No issues found.
Component C7 (shelf.py): Checked against source 07-hold-shelf.md. No issues found.
Component C8 (lost.py): Checked against source 08-lost-items.md and errata E-3/E-6. Floor set to 0.35 per final erratum. No issues found.
Component C9 (membership.py): Checked against source 09-membership.md and erratum E-4. Renewal window uses 90 days before expiry as required. No issues found.
Component C10 (suspension.py): Checked against source 10-suspension.md. No issues found.
Component C11 (transfers.py): Checked against source 11-transfers.md. No issues found.
Component C12 (limits.py): Checked against source 12-hold-limits.md. No issues found.
Component C13 (reminders.py): Checked against source 13-reminders.md and erratum E-2. Offsets updated to (-2,7,28,42). No issues found.
Component C14 (cards.py): Checked against source 14-card-numbers.md. Fixed check digit calculation to match specification: value = (11 - total % 11) % 11, return "X" for 10 else digit. Updated _check function accordingly.

Fixed file: /tmp/v18r/t2-p2/build/attempts/j2-review/a01/work/lending/cards.py (source clause 14.2).