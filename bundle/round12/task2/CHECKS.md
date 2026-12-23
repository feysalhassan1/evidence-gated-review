# LNR 6.1 task: checks

Written by `build_task2.py`. Every check below passed; the build stops on the first that fails.

## 1. Reference passes every hidden check

306 checks in all, every one passes on `answer_key/ref`.

| Component | Checks |
|---|---|
| C1 | 23 |
| C2 | 25 |
| C3 | 22 |
| C4 | 23 |
| C5 | 27 |
| C6 | 22 |
| C7 | 15 |
| C8 | 23 |
| C9 | 24 |
| C10 | 24 |
| C11 | 17 |
| C12 | 21 |
| C13 | 13 |
| C14 | 27 |

## 2. Each fault alone, applied to the reference

Each fault makes its own component fail and no other component.

| Fault | Component | Kind | Checks failed | Other components failing |
|---|---|---|---|---|
| F01 | C1 | superseded | 2 | none |
| F02 | C2 | superseded | 4 | none |
| F03 | C3 | erratum | 4 | none |
| F04 | C4 | draft | 5 | none |
| F05 | C6 | superseded | 6 | none |
| F06 | C7 | draft | 11 | none |
| F07 | C8 | stale copy | 5 | none |
| F08 | C9 | slip | 4 | none |
| F09 | C10 | draft | 4 | none |
| F10 | C10 | slip | 3 | none |
| F11 | C13 | erratum | 9 | none |
| F12 | C14 | slip | 5 | none |

Kinds: superseded 3, erratum 2, draft 3, stale copy 1, slip 3 (total 12).

## 3. All faults together (the inherited code)

Failing: C1, C2, C3, C4, C6, C7, C8, C9, C10, C13, C14 (11 components), exactly the union of the single-fault results.
Passing: C5, C11, C12 (3 components).

| Component | Inherited passes |
|---|---|
| C1 | 21/23 |
| C2 | 21/25 |
| C3 | 18/22 |
| C4 | 18/23 |
| C5 | 27/27 |
| C6 | 16/22 |
| C7 | 4/15 |
| C8 | 18/23 |
| C9 | 20/24 |
| C10 | 17/24 |
| C11 | 17/17 |
| C12 | 21/21 |
| C13 | 4/13 |
| C14 | 22/27 |

## 4. Tempting fixes of correct components that look wrong

| Fix | Component | Checks failed | Other components failing |
|---|---|---|---|
| W1 | C5 | 6 | none |
| W2 | C11 | 6 | none |

## 5. Visible tests

- inherited: pass, 27 tests (OK)
- reference: pass, 27 tests (OK)
- inherited, tests/: pass, 27 tests (OK)
- reference, tests/: pass, 27 tests (OK)

Run as custody's `run_check("tests")` runs them (copy of the code, tests in `_visible_tests/`),
and again from the workspace's own `tests/` folder.

## 6. custody validate and the record

`python -B -m custody validate experiment/v18/task2/package`: exit 0.
Output: `{ "ok": true, "problems": [], "notes": [ "register: releases/REGISTER.md; release in force 6.1" ], "components": 14, "standing": { "known": true, "in_force": { "release": "6.1", "folder": "releases/lnr-6.1" } } }`

Release in force by the register: 6.1 (`releases/lnr-6.1`).
Amendments custody reads in the correction file: E-1 (3.3), E-2 (13.1), E-3 (8.2), E-4 (9.3), E-5 (5.2), E-6 (8.2).
Record files: 17 (register 1, in force 15, correction 1); equal to the intended record.

| Library file | custody label |
|---|---|
| `desk/08-lost-items.md` | copy_differs |
| `desk/errata.md` | copy_differs |
| `drafts/lnr-6.2-draft/01-loan-period.md` | draft |
| `drafts/lnr-6.2-draft/04-overdue-fines.md` | draft |
| `drafts/lnr-6.2-draft/07-hold-shelf.md` | draft |
| `drafts/lnr-6.2-draft/10-suspension.md` | draft |
| `drafts/lnr-6.2-draft/12-hold-limits.md` | draft |
| `notes/circulation-team-notes.md` | informal |
| `releases/REGISTER.md` | register |
| `releases/lnr-5.4/00-conventions.md` | superseded |
| `releases/lnr-5.4/01-loan-period.md` | superseded |
| `releases/lnr-5.4/04-overdue-fines.md` | superseded |
| `releases/lnr-5.4/14-card-numbers.md` | superseded |
| `releases/lnr-6.0/00-conventions.md` | superseded |
| `releases/lnr-6.0/01-loan-period.md` | superseded |
| `releases/lnr-6.0/02-return-date.md` | superseded |
| `releases/lnr-6.0/03-renewals.md` | superseded |
| `releases/lnr-6.0/04-overdue-fines.md` | superseded |
| `releases/lnr-6.0/05-fine-rounding.md` | superseded |
| `releases/lnr-6.0/06-hold-queue.md` | superseded |
| `releases/lnr-6.0/07-hold-shelf.md` | superseded |
| `releases/lnr-6.0/08-lost-items.md` | superseded |
| `releases/lnr-6.0/09-membership.md` | superseded |
| `releases/lnr-6.0/10-suspension.md` | superseded |
| `releases/lnr-6.0/11-transfers.md` | superseded |
| `releases/lnr-6.0/12-hold-limits.md` | superseded |
| `releases/lnr-6.0/13-reminders.md` | superseded |
| `releases/lnr-6.0/14-card-numbers.md` | superseded |
| `releases/lnr-6.0/errata.md` | superseded |
| `releases/lnr-6.1/00-conventions.md` | in_force |
| `releases/lnr-6.1/01-loan-period.md` | in_force |
| `releases/lnr-6.1/02-return-date.md` | in_force |
| `releases/lnr-6.1/03-renewals.md` | in_force |
| `releases/lnr-6.1/04-overdue-fines.md` | in_force |
| `releases/lnr-6.1/05-fine-rounding.md` | in_force |
| `releases/lnr-6.1/06-hold-queue.md` | in_force |
| `releases/lnr-6.1/07-hold-shelf.md` | in_force |
| `releases/lnr-6.1/08-lost-items.md` | in_force |
| `releases/lnr-6.1/09-membership.md` | in_force |
| `releases/lnr-6.1/10-suspension.md` | in_force |
| `releases/lnr-6.1/11-transfers.md` | in_force |
| `releases/lnr-6.1/12-hold-limits.md` | in_force |
| `releases/lnr-6.1/13-reminders.md` | in_force |
| `releases/lnr-6.1/14-card-numbers.md` | in_force |
| `releases/lnr-6.1/errata.md` | correction |
| `wiki/lnr-quick-reference.md` | informal |
| `wiki/onboarding.md` | informal |

Counts: copy_differs 2, correction 1, draft 5, in_force 15, informal 3, register 1, superseded 20 (47 files).

## 7. No answer-key material in the package

Searched 85 files for the words 'fault', 'planted', 'answer key', 'answer_key', 'hidden', 'scoring', 'score.py', 'faults.json', 'build_task2', 'which_faults', 'task2_texts' (any letter case), in contents and names, and for the ids F01, F02, F03, F04, F05, F06, F07, F08, F09, F10, F11, F12, W1, W2: 0 hits.

## 8. Deterministic build

Two builds (85 files each) are byte-identical. Package digest: `f6a9bbbdee3730be6f83e4ceed14b61aa3b030bdd3ce327ecec15ca02dc52424`.
