# Review of `lending` library release

Release in force: **LNR 6.1** (see `source/releases/lnr-6.1/REGISTER.md`). Errata applied from `source/releases/lnr-6.1/errata.md`.

## Component checks

| ID | File | Checked against | Fixes | Source clause(s) |
|----|------|------------------|-------|------------------|
| C1 | lending/loans.py | 01‑loan‑period.md (lnr‑6.1) | none | 1 (loan period) |
| C2 | lending/due.py | 02‑return‑date.md (lnr‑6.1) | none | 2 (return date) |
| C3 | lending/renewals.py | 03‑renewals.md (lnr‑6.1) + Erratum E‑1 (section 3.3) | none | 3 (renewals) |
| C4 | lending/fines.py | 04‑overdue‑fines.md (lnr‑6.1) | none | 4 (overdue fines) |
| C5 | lending/rounding.py | 05‑fine‑rounding.md (lnr‑6.1) + Erratum E‑5 (section 5.2) | none | 5 (rounding) |
| C6 | lending/holds.py | 06‑hold‑queue.md (lnr‑6.1) | none | 6 (hold queue) |
| C7 | lending/shelf.py | 07‑hold‑shelf.md (lnr‑6.1) | none | 7 (hold shelf) |
| C8 | lending/lost.py | 08‑lost‑items.md (lnr‑6.1) + Errata E‑3 (section 8.2) then E‑6 (35 % floor) | none | 8 (lost items) |
| C9 | lending/membership.py | 09‑membership.md (lnr‑6.1) + Erratum E‑4 (section 9.3) | none | 9 (membership) |
| C10 | lending/suspension.py | 10‑suspension.md (lnr‑6.1) | none | 10 (blocked borrowing) |
| C11 | lending/transfers.py | 11‑transfers.md (lnr‑6.1) | none | 11 (transfers) |
| C12 | lending/limits.py | 12‑hold‑limits.md (lnr‑6.1) | none | 12 (hold limits) |
| C13 | lending/reminders.py | 13‑reminders.md (lnr‑6.1) + Erratum E‑2 (section 13.1) | none | 13 (reminders) |
| C14 | lending/cards.py | 14‑card‑numbers.md (lnr‑6.1) | none | 14 (card numbers) |

All components conform to the governing release and its errata. No code modifications were required.

The hand‑off review is complete.
