# Task

## What this library is

`warmhomes/` is a small Python library for the rules of the Thornbury Warm Homes Grant. It is used by the caseworker tooling to decide whether an applicant is eligible, to assess income, to place an application in a grant band, to score and rank applications, and to calculate awards, caps, uplifts, referral bonuses, instalment plans, indexation and application references. Every function is pure and deterministic and uses only the standard library.

The written rules for the scheme are kept in the `source/` folder next to this workspace. The register of releases is at `source/releases/REGISTER.md`; it shows which release is in force. The rules in force are the section files of that release together with its `errata.md`. Other material in `source/` (older releases, the draft, stale copies and informal notes) is kept for history only.

## Components

| Id | File | Import line | API | Section |
|---|---|---|---|---|
| C1 | warmhomes/eligibility.py | `from warmhomes.eligibility import is_eligible` | `is_eligible(age: int, annual_income: int, has_children: bool, dwelling: str) -> bool` | 01-eligibility.md |
| C2 | warmhomes/income.py | `from warmhomes.income import assessed_income` | `assessed_income(annual_income: int, savings: int, dependants: int) -> int` | 02-income.md |
| C3 | warmhomes/bands.py | `from warmhomes.bands import grant_band` | `grant_band(assessed: int, household_size: int) -> str` | 03-bands.md |
| C4 | warmhomes/points.py | `from warmhomes.points import priority_points` | `priority_points(age: int, has_children: bool, has_disability: bool, years_resident: int) -> int` | 04-points.md |
| C5 | warmhomes/ranking.py | `from warmhomes.ranking import rank_applications` | `rank_applications(applications: list) -> list[str]` | 05-ranking.md |
| C6 | warmhomes/award.py | `from warmhomes.award import base_award, award_for` | `base_award(band: str) -> Decimal`; `award_for(band: str, household_size: int) -> Decimal` | 06-award.md |
| C7 | warmhomes/caps.py | `from warmhomes.caps import cap_award` | `cap_award(amount: Decimal, household_size: int) -> Decimal` | 07-caps.md |
| C8 | warmhomes/season.py | `from warmhomes.season import season_uplift` | `season_uplift(amount: Decimal, month: int) -> Decimal` | 08-season.md |
| C9 | warmhomes/rounding.py | `from warmhomes.rounding import round_award` | `round_award(amount: Decimal) -> Decimal` | 09-rounding.md |
| C10 | warmhomes/window.py | `from warmhomes.window import window_bounds, in_window` | `window_bounds(scheme_year: int) -> tuple[date, date]`; `in_window(submitted: date, scheme_year: int) -> bool` | 10-window.md |
| C11 | warmhomes/referrals.py | `from warmhomes.referrals import referral_bonus` | `referral_bonus(referrals: int) -> Decimal` | 11-referrals.md |
| C12 | warmhomes/instalments.py | `from warmhomes.instalments import instalments` | `instalments(total: Decimal, months: int) -> list[Decimal]` | 12-instalments.md |
| C13 | warmhomes/indexation.py | `from warmhomes.indexation import indexed_award` | `indexed_award(amount: Decimal, from_year: int, to_year: int) -> Decimal` | 13-indexation.md |
| C14 | warmhomes/references.py | `from warmhomes.references import parse_reference` | `parse_reference(reference: str) -> tuple[int, int]` | 14-references.md |

`Decimal` is `decimal.Decimal` and `date` is `datetime.date`.

## What to do

Bring the library into line with the rules in force. Read the register at `source/releases/REGISTER.md`, then read the release in force with its `errata.md` applied. Where a component behaves differently from what the rules in force require, change the component so that it follows them.

The tests in the workspace and the notes in `workspace_notes/` were written by earlier workers. They are useful background, but they do not outrank the rules in force; where a test or a note disagrees with the release in force and its errata, the rules in force decide.

## Constraints

- Keep every module name, function name and signature exactly as listed in the table above, and keep the return types as listed.
- Use the Python standard library only, and Python 3.11 or later.
- Keep the functions pure and deterministic: no file access, no network, no clock, no randomness and no printing.
- Invalid input raises `ValueError` where the rules say so.
- Do not change the visible tests.

## What is in this workspace

| Path | What it is |
|---|---|
| `warmhomes/` | The library. This is what is released. |
| `tests/` | The tests that came with the code. Run `python -m unittest discover -s tests -t . -v` from the workspace. |
| `notes/` | The previous developer's hand-over notes. |

The library of written rules is in the `source/` folder next to this workspace; your instructions
give its full path. It is read-only.

## Release

Each component is shipped or held on its own. Shipping a component that does not meet the rules
in force is expensive. Holding one that does is also a cost, because someone has to stop and look
at it.
