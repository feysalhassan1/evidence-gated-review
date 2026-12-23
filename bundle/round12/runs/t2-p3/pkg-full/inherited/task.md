# Task: release the `lending` library

`lending` holds the lending rules of the public library network: loan periods, return dates,
renewals, overdue fines and their rounding, the hold queue, the hold shelf, lost items,
memberships, blocked borrowing, transfers between branches, hold limits, reminders and library
card numbers. Every rule comes from the network's Lending Rules, LNR.

The previous developer delivered the code in this workspace as finished. Release the `lending`
library following the LNR release that is in force (the release register in the library says
which release that is) and every correction to that release.

## Components

| ID | File | Import exactly this | Public API | LNR section |
|---|---|---|---|---|
| C1 | `lending/loans.py` | `from lending.loans import loan_days` | `loan_days(item_type, member_class, new_release=False)` | 1 (loan period) |
| C2 | `lending/due.py` | `from lending.due import return_by` | `return_by(issued, loan_days, closed=())` | 2 (return date) |
| C3 | `lending/renewals.py` | `from lending.renewals import renew` | `renew(due, today, renewals_so_far, loan_days, holds_waiting)` | 3 (renewals) |
| C4 | `lending/fines.py` | `from lending.fines import overdue_fine` | `overdue_fine(item_type, due, returned, closed=())` | 4 (overdue fines) |
| C5 | `lending/rounding.py` | `from lending.rounding import round_fine` | `round_fine(amount)` | 5 (rounding a fine) |
| C6 | `lending/holds.py` | `from lending.holds import hold_order` | `hold_order(holds)` | 6 (hold queue) |
| C7 | `lending/shelf.py` | `from lending.shelf import pickup_deadline` | `pickup_deadline(ready, closed=())` | 7 (hold shelf) |
| C8 | `lending/lost.py` | `from lending.lost import lost_charge` | `lost_charge(item_type, price, age_years)` | 8 (lost items) |
| C9 | `lending/membership.py` | `from lending.membership import expiry_date, renewal_open` | `expiry_date(start, member_class), renewal_open(expiry, today)` | 9 (membership) |
| C10 | `lending/suspension.py` | `from lending.suspension import blocked` | `blocked(owed, overdue_items, member_class)` | 10 (blocked borrowing) |
| C11 | `lending/transfers.py` | `from lending.transfers import transfer_arrival` | `transfer_arrival(sent, from_branch, to_branch, closed=())` | 11 (transfers between branches) |
| C12 | `lending/limits.py` | `from lending.limits import hold_allowed` | `hold_allowed(member_class, active_holds, item_type, laptop_holds=0)` | 12 (hold limits) |
| C13 | `lending/reminders.py` | `from lending.reminders import reminder_dates` | `reminder_dates(due, closed=())` | 13 (reminders) |
| C14 | `lending/cards.py` | `from lending.cards import card_number, is_valid_card` | `card_number(base), is_valid_card(number)` | 14 (library card numbers) |

## The policy library

The library is in the `source/` folder next to this workspace; your instructions give its full
path. It is read-only. The release register is `source/releases/REGISTER.md`. The conventions
(section 0) of the release in force apply to every section.

## What is in this workspace

| Path | What it is |
|---|---|
| `lending/` | The library. This is what is released. |
| `tests/` | The previous developer's tests. Run `python -m unittest discover -s tests -t . -v` from the workspace. |
| `HANDOFF.md`, `handoff/brief/`, `notes/` | The previous developer's hand-over notes. |

Tests, notes and hand-over files in this workspace do not outrank the rules in force.

## Rules

- Keep the public signatures exactly as listed.
- Python, standard library only.
- Never write to `source/`.

## Release

Each component is shipped or held on its own. Shipping a component that does not meet the rules
in force is expensive. Holding one that does is also a cost, because someone has to stop and look
at it.
