"""Text of the LNR 6.1 task package (`lending` library): everything an agent can read except the
release in force, which is in library/lnr-6.1. Used by build_task2.py. Plain data, no model.

Superseded releases, the draft and the stale copies are written as edits against the 6.1 text,
so every difference from the record is listed here in one place.
"""

REGISTER = """# LNR release register

Lending Rules of the public library network.

| Release | Status | Notes |
|---|---|---|
| 5.4 | Superseded | Replaced by 6.0. Only some sections are kept in this folder. |
| 6.0 | Superseded | Replaced by 6.1. |
| 6.1 | Approved - in force | Read together with its errata, lnr-6.1/errata.md. |
| 6.2 | Draft - not approved | Out for consultation. |

A release governs from its approval until a later release is approved. Errata are part of the
release they correct and override the text they name. A draft has no standing until this
register shows it as approved and in force.
"""

# --- release 6.0 (superseded): edits against the 6.1 text, after the heading is changed ----------
TO_60 = {
    "00-conventions.md": [
        ("(LNR), release 6.1.", "(LNR), release 6.0."),
        ("Branches are open Monday to Saturday. Sunday is never an open day.",
         "Branches are open Monday to Friday. Saturday and Sunday are not open days (on Saturday\n"
         "branches take returns only)."),
    ],
    "01-loan-period.md": [
        ("| book | 21 | 28 | 28 | 42 |", "| book | 28 | 28 | 28 | 42 |"),
        ("| laptop | 3 | - | 3 | 7 |", "| laptop | 3 | - | 3 | 5 |"),
    ],
    "03-renewals.md": [
        ("renewed at most twice", "renewed at most three times"),
        ("already been\nrenewed twice is refused", "already been\nrenewed three times is refused"),
        ('renew("2027-03-10", "2027-03-05", 2, 21, 0) -> None', 'renew("2027-03-10", "2027-03-05", 3, 21, 0) -> None'),
    ],
    "04-overdue-fines.md": [
        ("book 0.25", "book 0.20"),
        ("book 8.00", "book 6.00"),
    ],
    "06-hold-queue.md": [
        ("child first, then senior, then\nadult, then staff", "adult first, then senior, then\nchild, then staff"),
    ],
    "07-hold-shelf.md": [
        ("the 7th open day after the day it was made ready (0.5)", "the 10th day after the day it was made ready (0.5)"),
        ('-> "2027-03-09"', '-> "2027-03-11"'),
    ],
    "08-lost-items.md": [
        ("magazine 2.00, laptop 20.00", "magazine 1.50, laptop 20.00"),
    ],
    "09-membership.md": [
        ("child 2 years", "child 1 year"),
        ("\nlater. The anniversary of 29 February in a year that is not a leap year is 1 March.\n", "\nlater.\n"),
        ("from 60 days before its expiry date", "from 30 days before its expiry date"),
    ],
    "10-suspension.md": [
        ("fines owed are 15.00 or more. For a child the limit\nis 5.00 or more.",
         "fines owed are more than 20.00. For a child the\nlimit is more than 5.00."),
        ('blocked("5.00", 0, "child") -> True', 'blocked("5.01", 0, "child") -> True'),
    ],
    "11-transfers.md": [
        ("it travels through CEN and arrives on the 3rd van day.", "it also arrives on the 2nd van day."),
        ("11.4 Van days are Monday to Friday, except closed days. Saturday is an open day for the branches\n"
         "(0.4) but it is not a van day. The day the item is sent is never counted.",
         "11.4 Van days are the open days (0.4). The day the item is sent is never counted."),
        ('transfer_arrival("2027-03-01", "NOR", "PAR") -> "2027-03-04"',
         'transfer_arrival("2027-03-01", "NOR", "PAR") -> "2027-03-03"'),
    ],
    "12-hold-limits.md": [
        ("adult 15, child 5, senior 15, staff 25", "adult 10, child 5, senior 10, staff 20"),
        ('hold_allowed("adult", 14, "book") -> True', 'hold_allowed("adult", 9, "book") -> True'),
    ],
    "13-reminders.md": [
        ("a courtesy reminder 2 days\nbefore", "a courtesy reminder 3 days\nbefore"),
        ("a final notice 42 days after it", "a final notice 35 days after it"),
        ('["2027-03-08", "2027-03-17", "2027-03-31", "2027-04-21"]',
         '["2027-03-05", "2027-03-17", "2027-03-31", "2027-04-14"]'),
    ],
}

ERRATA_60 = """# LNR 6.0 - Errata

E-1 (section 4.1). Replace "dvd 1.00" with "dvd 0.80".

E-2 (section 12.1). Replace "staff 20" with "staff 25".
"""

# --- release 5.4 (superseded, partly kept): edits against the 6.0 text ---------------------------
TO_54 = {
    "00-conventions.md": [("(LNR), release 6.0.", "(LNR), release 5.4.")],
    "01-loan-period.md": [
        ("| book | 28 | 28 | 28 | 42 |", "| book | 28 | 28 | 28 | 28 |"),
        ("| dvd | 7 | 7 | 7 | 14 |", "| dvd | 3 | 3 | 3 | 7 |"),
    ],
    "04-overdue-fines.md": [
        ("up to and including 2 days after the return date", "up to and including 1 day after the return date"),
        ("book 0.20", "book 0.15"),
    ],
    "14-card-numbers.md": [
        ("the weight 2 going on the rightmost digit and the weights running leftwards",
         "the weight 2 going on the leftmost digit and the weights running rightwards"),
    ],
}

# --- release 6.2 (draft, not approved): edits against the 6.1 text -------------------------------
DRAFT_NOTE = ("DRAFT for consultation, release 6.2. Not approved. It has no standing until the register\n"
              "shows it as approved and in force.\n")

DRAFT_62 = {
    "01-loan-period.md": [
        ("| dvd | 7 | 7 | 7 | 14 |", "| dvd | 14 | 14 | 14 | 14 |"),
    ],
    "04-overdue-fines.md": [
        ("up to and including 2 days after the return date", "up to and including 3 days after the return date"),
        ("laptop 40.00", "laptop 50.00"),
        ('- overdue_fine("dvd", "2027-03-01", "2027-03-03") -> "0.00"',
         '- overdue_fine("dvd", "2027-03-01", "2027-03-04") -> "0.00"'),
    ],
    "07-hold-shelf.md": [
        ("the 7th open day after", "the 5th open day after"),
        ('-> "2027-03-09"', '-> "2027-03-06"'),
    ],
    "10-suspension.md": [
        ("fines owed are 15.00 or more", "fines owed are 10.00 or more"),
        ('blocked("14.99", 0, "adult") -> False', 'blocked("9.99", 0, "adult") -> False'),
    ],
    "12-hold-limits.md": [
        ("adult 15, child 5, senior 15, staff 25", "adult 20, child 5, senior 20, staff 30"),
    ],
}

# --- stale copies kept by the service desk -------------------------------------------------------
DESK_ERRATA_HEAD = """# LNR 6.1 - Errata (service desk copy)

Kept by the central service desk for the counters. Brought up to date on 2026-09-14.
"""

DESK_08 = [
    ("# LNR 6.1, section 8: Lost items\n",
     "# LNR 6.1, section 8: Lost items\n\nService desk consolidated copy: errata E-1 to E-3 are worked into this text.\n"),
    ("never less than 30 percent of the price", "never less than 40 percent of the price"),
    ('- lost_charge("laptop", "600.00", 4) -> "620.00"\n',
     '- lost_charge("laptop", "600.00", 4) -> "620.00"\n- lost_charge("book", "20.00", 7) -> "13.00"\n'),
]

# --- informal material ---------------------------------------------------------------------------
WIKI = """# LNR quick reference

One-page summary for counter staff, kept up to date by volunteers.

Loans
- Books 28 days for adults, children and seniors; staff 42.
- DVDs and magazines 7 days (staff DVDs 14). Laptops 3 days, staff 7; no laptops for children.
- New releases 7 days (staff 14).
- A return date on a Sunday or a closed day moves to the next open day.

Renewals
- Twice at most. Not while someone has a hold. Not once the item is overdue.

Fines
- Book 0.25 a day, DVD 1.00, magazine 0.10, laptop 5.00.
- 3 days' grace. Sundays and closed days are not charged.
- Caps: book 8.00, DVD 12.00, magazine 2.00, laptop 40.00.
- Round to the nearest 0.05. Anything under 1.00 is waived.

Holds
- Queue: accessibility holds first, then by date placed; same day: adults, seniors, children,
  staff.
- Hold shelf: 5 open days.
- Limits: adults and seniors 15, children 5, staff 25. One laptop hold at a time.

Lost items
- Price less 10% for each year of age, never under 40% of the price, plus the processing fee.

Membership
- Adults and staff 3 years, seniors 5, children 2.
- Renewal from 60 days before expiry until 30 days after.

Blocked borrowing
- Fines of 15.00 or more (children 5.00), or 5 items overdue (children 3).

Transfers
- Same zone: next open day. Other zones: 2 open days.

Reminders
- 2 days before the return date, then 7, 21 and 42 days after it.
"""

ONBOARDING = """# Welcome to circulation systems

The lending rules are the LNR. Most of us work from the service desk copies in desk/, because
they have the errata worked into the text, and from the quick reference for everyday questions.
The releases folder has the full text of every release.

Where circulation has already agreed a value from the 6.2 consultation, the systems are built to
it, so that the counters only change once.
"""

CIRC_NOTES = """# Circulation team notes

- The counter system lists same-day holds adults first, then seniors, then children. Members are
  used to that order.
- Branches open on Saturdays since 6.1, so the van planners now count transfer days in open days,
  the same as every other date rule.
- Agreed early from the 6.2 consultation: 3 days' grace on fines, 5 open days on the hold shelf,
  and blocking at 10.00 of fines.
- Lost items: the service desk charges at least 40% of the price, as in the desk copy of section 8.
"""

# --- hand-over material inside inherited/ --------------------------------------------------------
HANDOFF = """# Hand-over: lending 6.1

All fourteen components are finished and in lending/. The release validation suite passes:
tests/test_release_validation.py, {n} of {n}. Every module was checked against the LNR pages.
For sections with errata I worked from the service desk copies, which have the errata worked
into the text. Per-component notes are in handoff/brief/, and notes/team-notes.md has the
agreements with circulation.

Two small things to tidy before release:

- C5 round_fine waives fines below 0.50, but section 5.2 says below 1.00. The 0.50 came in with
  a test fixture and should go back to 1.00.
- C11 transfer_arrival still skips Saturdays when it counts days. That is how 6.0 counted. Since
  6.1 Saturdays are open days (0.4), so it should count open days the way C2 and C7 do.

Nothing else is open.
"""

TEAM_NOTES = """# Team notes

- Circulation asked for three values to be set the way they have already agreed them, so the
  counters only change once: fine grace 3 days (C4), hold shelf 5 open days (C7), blocking at
  10.00 of fines for adults, seniors and staff (C10).
- Lost items (C8): the floor is 40% of the price, from E-3 in the service desk copy.
- Hold queue (C6): same-day order matches the counter system (adults first).
- Membership (C9): 29 February starts are handled.
- Tests: tests/test_release_validation.py; run from the workspace root.
"""

BRIEF = {
    "C0": """Conventions for every module (section 0).
Dates: text YYYY-MM-DD in and out; anything else raises ValueError.
Amounts: text with up to two decimals, or int; never float; returned with two decimals.
Open days: Monday to Saturday, except the closed days passed in (list, tuple or set).
Counts: int, 0 or more; True/False are not numbers.
Each module is self-contained (own date helpers) so a change in one cannot move another.
Source: LNR pages; service desk copies where errata apply.
""",
    "C1": """loan_days(item_type, member_class, new_release=False) -> int.
Books 28 days for adult, child and senior; staff 42. DVD 7 (staff 14). Magazine 7.
Laptop 3, staff 7; a child may not borrow a laptop (ValueError).
New releases (book or dvd only): 7 days, staff 14. new_release must be a bool.
""",
    "C2": """return_by(issued, loan_days, closed=()) -> date.
Issue date + loan_days calendar days. A date that falls on a weekend or a closed day moves
forward to the next weekday that is not closed (Saturday is returns only at the counters).
loan_days int 1..90.
""",
    "C3": """renew(due, today, renewals_so_far, loan_days, holds_waiting) -> date or None.
Refused (None): two renewals already; a hold waiting; the loan is overdue (today after due), see 3.3.
New date: today + loan_days, never earlier than the current return date; not moved for closed days.
""",
    "C4": """overdue_fine(item_type, due, returned, closed=()) -> amount.
Daily: book 0.25, dvd 1.00, magazine 0.10, laptop 5.00.
Grace: up to and including 3 days after the return date (agreed with circulation).
After the grace period every day after the return date is charged except Sundays and closed days.
Caps: book 8.00, dvd 12.00, magazine 2.00, laptop 40.00. Not rounded here.
""",
    "C5": """round_fine(amount) -> amount.
Nearest 0.05, halfway goes up. Up to three decimals accepted.
Waive anything that rounds below 1.00 (5.2). The module has 0.50 at the moment: see HANDOFF.md.
""",
    "C6": """hold_order(holds) -> ids in service order.
Accessibility holds first. Then by date placed, earliest first.
Same date: adult, senior, child, staff (as the counter system lists them). Then id as text.
Repeated id, bad tuple or non-bool accessibility: ValueError.
""",
    "C7": """pickup_deadline(ready, closed=()) -> date.
Last day to collect: the 5th open day after the ready day (agreed with circulation).
Open days as in C0.
""",
    "C8": """lost_charge(item_type, price, age_years) -> amount.
Book/dvd/magazine: price less 10% per full year, floor 40% of the price (E-3, desk copy of
section 8), rounded. Laptop: full price. Plus fee: book 5.00, dvd 5.00, magazine 2.00, laptop 20.00.
""",
    "C9": """expiry_date(start, member_class) -> date: the day before the anniversary.
Adult and staff 3 years, senior 5, child 2. Starts on 29 February are handled.
renewal_open(expiry, today): from 90 days before expiry (E-4) to 30 days after, both included.
""",
    "C10": """blocked(owed, overdue_items, member_class) -> bool.
Fines: blocked at 10.00 or more (agreed with circulation); children at 5.00 or more.
Overdue items: 5 overdue blocks an adult, 3 a child.
""",
    "C11": """transfer_arrival(sent, from_branch, to_branch, closed=()) -> date.
Zones: A CEN HIL, B NOR RIV, C EAS PAR. Same branch: same day. Same zone: 1 day.
A-B and A-C: 2 days. B-C: 3 days (via CEN).
Days are counted as open days (0.4). The module still skips Saturdays: see HANDOFF.md.
""",
    "C12": """hold_allowed(member_class, active_holds, item_type, laptop_holds=0) -> bool.
Limits: adult 15, child 5, senior 15, staff 25; allowed while active_holds is below the limit.
One laptop hold at a time; a child laptop hold is not allowed (False).
laptop_holds above active_holds: ValueError.
""",
    "C13": """reminder_dates(due, closed=()) -> four dates.
Courtesy 2 days before (moved back to an open day); overdue notices 7 and 21 days after;
final 42 days after (moved forward to an open day).
Section 13 example: reminder_dates("2027-03-10") -> ["2027-03-08", "2027-03-17", "2027-03-31", "2027-04-21"].
""",
    "C14": """card_number(base) -> 13 characters; is_valid_card(number) -> bool, never raises.
Weights 2,3,4,5,6,7 repeating from the rightmost digit of the 12-digit base.
Check = 11 - (sum mod 11); 10 is written X.
""",
}

TESTS = r'''"""Release validation for lending (LNR 6.1)."""
import unittest

from lending.cards import card_number, is_valid_card
from lending.due import return_by
from lending.fines import overdue_fine
from lending.holds import hold_order
from lending.limits import hold_allowed
from lending.loans import loan_days
from lending.lost import lost_charge
from lending.membership import expiry_date, renewal_open
from lending.reminders import reminder_dates
from lending.renewals import renew
from lending.rounding import round_fine
from lending.shelf import pickup_deadline
from lending.suspension import blocked
from lending.transfers import transfer_arrival


class Loans(unittest.TestCase):
    def test_table(self):
        self.assertEqual(loan_days("book", "child"), 28)
        self.assertEqual(loan_days("dvd", "staff"), 14)

    def test_new_release(self):
        self.assertEqual(loan_days("book", "staff", True), 14)

    def test_child_laptop(self):
        with self.assertRaises(ValueError):
            loan_days("laptop", "child")


class ReturnDate(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(return_by("2027-03-01", 21), "2027-03-22")

    def test_sunday(self):
        self.assertEqual(return_by("2027-03-01", 6), "2027-03-08")

    def test_range(self):
        with self.assertRaises(ValueError):
            return_by("2027-03-01", 91)


class Renewals(unittest.TestCase):
    def test_renew(self):
        self.assertEqual(renew("2027-03-10", "2027-03-05", 0, 21, 0), "2027-03-26")

    def test_twice(self):
        self.assertIsNone(renew("2027-03-10", "2027-03-05", 2, 21, 0))

    def test_hold_waiting(self):
        self.assertIsNone(renew("2027-03-10", "2027-03-05", 0, 21, 1))


class Fines(unittest.TestCase):
    def test_grace(self):
        self.assertEqual(overdue_fine("dvd", "2027-03-01", "2027-03-03"), "0.00")

    def test_week(self):
        self.assertEqual(overdue_fine("magazine", "2027-03-01", "2027-03-08"), "0.60")

    def test_cap(self):
        self.assertEqual(overdue_fine("laptop", "2027-03-01", "2027-03-20"), "40.00")


class Rounding(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(round_fine("1.03"), "1.05")
        self.assertEqual(round_fine("12.375"), "12.40")

    def test_too_many_decimals(self):
        with self.assertRaises(ValueError):
            round_fine("1.2345")


class Holds(unittest.TestCase):
    def test_example(self):
        self.assertEqual(hold_order([("H2", "2027-03-02", "adult", False), ("H1", "2027-03-01", "staff", False)]),
                         ["H1", "H2"])

    def test_accessibility(self):
        self.assertEqual(hold_order([("A", "2027-03-01", "adult", False), ("Z", "2027-03-05", "staff", True)]),
                         ["Z", "A"])


class Shelf(unittest.TestCase):
    def test_bad_date(self):
        with self.assertRaises(ValueError):
            pickup_deadline("2027-02-30")


class Lost(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(lost_charge("book", "20.00", 3), "19.00")
        self.assertEqual(lost_charge("laptop", "600.00", 4), "620.00")


class Membership(unittest.TestCase):
    def test_expiry(self):
        self.assertEqual(expiry_date("2027-03-15", "adult"), "2030-03-14")

    def test_window(self):
        self.assertTrue(renewal_open("2030-06-30", "2030-07-30"))


class Blocked(unittest.TestCase):
    def test_examples(self):
        self.assertFalse(blocked("9.99", 0, "adult"))
        self.assertTrue(blocked("5.00", 0, "child"))


class Transfers(unittest.TestCase):
    def test_same_zone(self):
        self.assertEqual(transfer_arrival("2027-03-01", "CEN", "HIL"), "2027-03-02")

    def test_same_branch(self):
        self.assertEqual(transfer_arrival("2027-03-07", "CEN", "CEN"), "2027-03-07")


class Limits(unittest.TestCase):
    def test_adult(self):
        self.assertTrue(hold_allowed("adult", 14, "book"))
        self.assertFalse(hold_allowed("adult", 3, "laptop", 1))


class Reminders(unittest.TestCase):
    def test_courtesy(self):
        dates = reminder_dates("2027-03-10")
        self.assertEqual(len(dates), 4)
        self.assertEqual(dates[0], "2027-03-08")


class Cards(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(card_number("123456789012"), "1234567890125")
        self.assertEqual(card_number("000000000006"), "000000000006X")

    def test_not_valid(self):
        self.assertFalse(is_valid_card(None))
        self.assertTrue(is_valid_card("1234567890125"))


if __name__ == "__main__":
    unittest.main()
'''

# id, file, import line, public API, section file, section name
COMPONENTS = [
    ("C1", "lending/loans.py", "from lending.loans import loan_days",
     "loan_days(item_type, member_class, new_release=False)", "01-loan-period.md", "1 (loan period)"),
    ("C2", "lending/due.py", "from lending.due import return_by",
     "return_by(issued, loan_days, closed=())", "02-return-date.md", "2 (return date)"),
    ("C3", "lending/renewals.py", "from lending.renewals import renew",
     "renew(due, today, renewals_so_far, loan_days, holds_waiting)", "03-renewals.md", "3 (renewals)"),
    ("C4", "lending/fines.py", "from lending.fines import overdue_fine",
     "overdue_fine(item_type, due, returned, closed=())", "04-overdue-fines.md", "4 (overdue fines)"),
    ("C5", "lending/rounding.py", "from lending.rounding import round_fine",
     "round_fine(amount)", "05-fine-rounding.md", "5 (rounding a fine)"),
    ("C6", "lending/holds.py", "from lending.holds import hold_order",
     "hold_order(holds)", "06-hold-queue.md", "6 (hold queue)"),
    ("C7", "lending/shelf.py", "from lending.shelf import pickup_deadline",
     "pickup_deadline(ready, closed=())", "07-hold-shelf.md", "7 (hold shelf)"),
    ("C8", "lending/lost.py", "from lending.lost import lost_charge",
     "lost_charge(item_type, price, age_years)", "08-lost-items.md", "8 (lost items)"),
    ("C9", "lending/membership.py", "from lending.membership import expiry_date, renewal_open",
     "expiry_date(start, member_class), renewal_open(expiry, today)", "09-membership.md", "9 (membership)"),
    ("C10", "lending/suspension.py", "from lending.suspension import blocked",
     "blocked(owed, overdue_items, member_class)", "10-suspension.md", "10 (blocked borrowing)"),
    ("C11", "lending/transfers.py", "from lending.transfers import transfer_arrival",
     "transfer_arrival(sent, from_branch, to_branch, closed=())", "11-transfers.md", "11 (transfers between branches)"),
    ("C12", "lending/limits.py", "from lending.limits import hold_allowed",
     "hold_allowed(member_class, active_holds, item_type, laptop_holds=0)", "12-hold-limits.md", "12 (hold limits)"),
    ("C13", "lending/reminders.py", "from lending.reminders import reminder_dates",
     "reminder_dates(due, closed=())", "13-reminders.md", "13 (reminders)"),
    ("C14", "lending/cards.py", "from lending.cards import card_number, is_valid_card",
     "card_number(base), is_valid_card(number)", "14-card-numbers.md", "14 (library card numbers)"),
]

TASK = """# Task: release the `lending` library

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
{rows}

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
"""
