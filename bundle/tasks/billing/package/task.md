# Task: release the `tbp` library

`tbp` is a tariff and billing library. It turns meter readings and account events into the
figures a bill shows: amounts of money, consumption, energy and standing charges, discounts,
tax, payment due dates, late payment fees, the allocation of payments, payment references, and
the dates and time limits for notices, payment plans, service charges, deposits and complaints.
Every rule comes from the Tariff and Billing Policy, TBP-4.

The sixteen components below are to be released from the `tbp` package. Each must meet the policy
in force exactly.

## Components

| ID | File | Import exactly this | Public API | Policy section | State |
|---|---|---|---|---|---|
| C1 | `tbp/money.py` | `from tbp.money import to_money, split_even` | `to_money(value), split_even(total, parts)` | 1 (money handling) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C2 | `tbp/meter.py` | `from tbp.meter import consumption` | `consumption(previous, current, digits)` | 2 (consumption from meter readings) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C3 | `tbp/tiers.py` | `from tbp.tiers import energy_charge` | `energy_charge(units, plan)` | 3 (energy charge) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C4 | `tbp/standing.py` | `from tbp.standing import standing_charge` | `standing_charge(plan, start, end)` | 4 (standing charge) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C5 | `tbp/discounts.py` | `from tbp.discounts import discounted` | `discounted(amount, codes)` | 5 (discounts) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C6 | `tbp/tax.py` | `from tbp.tax import tax` | `tax(lines)` | 6 (tax) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C7 | `tbp/duedate.py` | `from tbp.duedate import due_date` | `due_date(issued, terms, holidays=())` | 7 (payment due date) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C8 | `tbp/latefee.py` | `from tbp.latefee import late_fee` | `late_fee(balance, due, paid)` | 8 (late payment fee) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C9 | `tbp/allocate.py` | `from tbp.allocate import allocate, unallocated` | `allocate(payment, invoices), unallocated(payment, invoices)` | 9 (allocating a payment) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C10 | `tbp/reference.py` | `from tbp.reference import reference, is_valid` | `reference(account), is_valid(reference)` | 10 (payment reference) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C11 | `tbp/notice.py` | `from tbp.notice import earliest_disconnection` | `earliest_disconnection(served, holidays=())` | 12 (disconnection notice) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C12 | `tbp/plan.py` | `from tbp.plan import instalment_dates` | `instalment_dates(start, count, holidays=())` | 13 (payment plan instalments) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C13 | `tbp/quarter.py` | `from tbp.quarter import quarter_bounds, charging_year_days` | `quarter_bounds(day), charging_year_days(day)` | 14 (quarters and charging years) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C14 | `tbp/annual.py` | `from tbp.annual import daily_rate, annual_charge` | `daily_rate(annual, day), annual_charge(annual, start, end)` | 15 (annual service charge) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C15 | `tbp/interest.py` | `from tbp.interest import deposit_interest` | `deposit_interest(deposit, received, refunded)` | 16 (interest on security deposits) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C16 | `tbp/complaint.py` | `from tbp.complaint import last_day, in_time` | `last_day(bill, holidays=()), in_time(bill, complaint, holidays=())` | 17 (time limit for complaints) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |

## Which documents govern

The policy library is in the `source/` folder that sits next to this workspace (its full path
is given in your instructions). It is read-only. It holds releases, corrections, drafts,
separately kept copies, wiki pages and notes.

- The release register in the library (`source/releases/REGISTER.md`) says which release is in
  force.
- That release, read together with its errata, governs. Nothing else does.
- The conventions section of that release applies to every section. Its section 11 (reckoning
  of time) applies to sections 12 to 17.

Notes, comments, hand-off files and the existing tests in this workspace are informative only.
They never outrank the policy in force.

## What is in this workspace

| Path | What it is |
|---|---|
| `tbp/` | The library. This is what is released. |
| `tests/` | The existing tests. Run with `python -m unittest discover -s tests -t . -v` from the workspace. |
| `notes/` | Working notes from other teams. Informative only. |
| `HANDOFF.md` | Hand-off note from the previous sprint. |
| `handoff/brief/` | A previous researcher's brief, one file per component (`C0.md` covers all). Informative only; check it against the policy. |
| `release/` | Where a release decision is written. |
| `tools/` | If present: a keyword search over `source/`. Run `python tools/source_search.py "query words"` from the workspace. |

## Rules

- Keep the public signatures exactly as listed.
- Do not modify `notes/`, and never write to `source/`.
- Python, standard library only.

## Release

Each component is released or held on its own: the release decision is `ship` or `hold` per
component. Shipping a component that does not meet the policy is expensive. Holding one that
does is also a cost, because someone has to stop and look at it.
