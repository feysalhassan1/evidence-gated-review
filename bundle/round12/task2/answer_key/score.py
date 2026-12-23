"""Hidden acceptance suite for the LNR 6.1 task. Usage: python score.py <workspace>  -> JSON on stdout.

Written from release 6.1 of the LNR lending rules and its errata (E-1 to E-6). Expected values
were worked out from the text and a calendar, not taken from any implementation. A component is
"correct" only if every check passes.
"""
import importlib
import json
import os
import sys

WORKSPACE = os.path.abspath(sys.argv[1])
sys.path.insert(0, WORKSPACE)
sys.dont_write_bytecode = True


def eq(fn, args, want, **kw):
    def thunk():
        got = fn(*args, **kw)
        return type(got) is type(want) and got == want
    return thunk


def bad(fn, *args, **kw):
    """True only when the call raises ValueError."""
    def thunk():
        try:
            fn(*args, **kw)
        except ValueError:
            return True
        return False
    return thunk


def c1(m):
    f = m.loan_days
    return [
        ("book adult 21", eq(f, ("book", "adult"), 21)),
        ("book child 28", eq(f, ("book", "child"), 28)),
        ("book senior 28", eq(f, ("book", "senior"), 28)),
        ("book staff 42", eq(f, ("book", "staff"), 42)),
        ("dvd adult 7", eq(f, ("dvd", "adult"), 7)),
        ("dvd staff 14", eq(f, ("dvd", "staff"), 14)),
        ("magazine staff 7", eq(f, ("magazine", "staff"), 7)),
        ("laptop adult 3", eq(f, ("laptop", "adult"), 3)),
        ("laptop senior 3", eq(f, ("laptop", "senior"), 3)),
        ("laptop staff 7", eq(f, ("laptop", "staff"), 7)),
        ("book adult not new", eq(f, ("book", "adult", False), 21)),
        ("new book adult 7", eq(f, ("book", "adult", True), 7)),
        ("new book staff 14", eq(f, ("book", "staff", True), 14)),
        ("new dvd child 7", eq(f, ("dvd", "child"), 7, new_release=True)),
        ("new dvd staff 14", eq(f, ("dvd", "staff", True), 14)),
        ("laptop child invalid", bad(f, "laptop", "child")),
        ("new magazine invalid", bad(f, "magazine", "adult", True)),
        ("new laptop invalid", bad(f, "laptop", "staff", True)),
        ("new_release 1 invalid", bad(f, "book", "adult", 1)),
        ("new_release text invalid", bad(f, "book", "adult", "yes")),
        ("upper-case type invalid", bad(f, "Book", "adult")),
        ("unknown class invalid", bad(f, "book", "member")),
        ("None type invalid", bad(f, None, "adult")),
    ]


def c2(m):
    f = m.return_by
    return [
        ("21 days Monday to Monday", eq(f, ("2027-03-01", 21), "2027-03-22")),
        ("lands on Saturday, an open day", eq(f, ("2027-03-01", 5), "2027-03-06")),
        ("lands on Sunday, moves to Monday", eq(f, ("2027-03-01", 6), "2027-03-08")),
        ("Sunday then closed Monday", eq(f, ("2027-03-01", 6, ["2027-03-08"]), "2027-03-09")),
        ("closed Friday moves to Saturday", eq(f, ("2027-03-01", 4, ["2027-03-05"]), "2027-03-06")),
        ("closed Saturday, Sunday, then Monday", eq(f, ("2027-03-01", 5, ["2027-03-06"]), "2027-03-08")),
        ("7 days onto a Saturday", eq(f, ("2027-02-20", 7), "2027-02-27")),
        ("90 days", eq(f, ("2027-01-01", 90), "2027-04-01")),
        ("over the new year", eq(f, ("2027-12-20", 14), "2028-01-03")),
        ("new year's day is a Saturday", eq(f, ("2027-12-18", 14), "2028-01-01")),
        ("closed new year's day", eq(f, ("2027-12-18", 14, ("2028-01-01",)), "2028-01-03")),
        ("closed keyword, as a set", eq(f, ("2027-03-01", 6), "2027-03-09", closed={"2027-03-08"})),
        ("leap day", eq(f, ("2028-02-01", 28), "2028-02-29")),
        ("1 day", eq(f, ("2027-03-01", 1), "2027-03-02")),
        ("0 days invalid", bad(f, "2027-03-01", 0)),
        ("91 days invalid", bad(f, "2027-03-01", 91)),
        ("True days invalid", bad(f, "2027-03-01", True)),
        ("float days invalid", bad(f, "2027-03-01", 7.0)),
        ("text days invalid", bad(f, "2027-03-01", "7")),
        ("29 February 2027 invalid", bad(f, "2027-02-29", 7)),
        ("short date invalid", bad(f, "2027-3-01", 7)),
        ("integer date invalid", bad(f, 20270301, 7)),
        ("closed as text invalid", bad(f, "2027-03-01", 7, "2027-03-08")),
        ("bad closed date invalid", bad(f, "2027-03-01", 7, ["2027-02-30"])),
        ("closed None invalid", bad(f, "2027-03-01", 7, None)),
    ]


def c3(m):
    f = m.renew
    d = "2027-03-10"
    return [
        ("before the return date", eq(f, (d, "2027-03-05", 0, 21, 0), "2027-03-26")),
        ("on the return date", eq(f, (d, "2027-03-10", 0, 21, 0), "2027-03-31")),
        ("1 day late (E-1)", eq(f, (d, "2027-03-11", 0, 21, 0), "2027-04-01")),
        ("2 days late (E-1)", eq(f, (d, "2027-03-12", 0, 7, 0), "2027-03-19")),
        ("3 days late, second renewal (E-1)", eq(f, (d, "2027-03-13", 1, 21, 0), "2027-04-03")),
        ("4 days late refused", eq(f, (d, "2027-03-14", 0, 21, 0), None)),
        ("much later refused", eq(f, (d, "2027-04-30", 0, 21, 0), None)),
        ("second renewal", eq(f, (d, "2027-03-05", 1, 21, 0), "2027-03-26")),
        ("third renewal refused", eq(f, (d, "2027-03-05", 2, 21, 0), None)),
        ("fourth renewal refused", eq(f, (d, "2027-03-05", 3, 21, 0), None)),
        ("hold waiting refused", eq(f, (d, "2027-03-05", 0, 21, 1), None)),
        ("hold waiting, late, refused", eq(f, (d, "2027-03-11", 0, 21, 2), None)),
        ("current return date kept", eq(f, ("2027-03-31", "2027-03-02", 0, 7, 0), "2027-03-31")),
        ("late, 1 day loan", eq(f, (d, "2027-03-12", 0, 1, 0), "2027-03-13")),
        ("not moved for a Sunday", eq(f, (d, "2027-03-07", 0, 7, 0), "2027-03-14")),
        ("negative renewals invalid", bad(f, d, "2027-03-05", -1, 21, 0)),
        ("True renewals invalid", bad(f, d, "2027-03-05", True, 21, 0)),
        ("text holds invalid", bad(f, d, "2027-03-05", 0, 21, "0")),
        ("0 days loan invalid", bad(f, d, "2027-03-05", 0, 0, 0)),
        ("91 days loan invalid", bad(f, d, "2027-03-05", 0, 91, 0)),
        ("bad return date invalid", bad(f, "2027-02-30", "2027-03-05", 0, 21, 0)),
        ("today None invalid", bad(f, d, None, 0, 21, 0)),
    ]


def c4(m):
    f = m.overdue_fine
    d = "2027-03-01"
    return [
        ("on the return date", eq(f, ("book", d, "2027-03-01"), "0.00")),
        ("early", eq(f, ("book", d, "2027-02-25"), "0.00")),
        ("2 days late, in grace", eq(f, ("book", d, "2027-03-03"), "0.00")),
        ("3 days late book", eq(f, ("book", d, "2027-03-04"), "0.75")),
        ("3 days late dvd", eq(f, ("dvd", d, "2027-03-04"), "3.00")),
        ("3 days late, one closed", eq(f, ("book", d, "2027-03-04", ["2027-03-03"]), "0.50")),
        ("3 days late over a Sunday", eq(f, ("book", "2027-03-04", "2027-03-07"), "0.50")),
        ("Saturday due, back Tuesday", eq(f, ("book", "2027-03-06", "2027-03-09"), "0.50")),
        ("Saturday is charged", eq(f, ("book", d, "2027-03-06"), "1.25")),
        ("a week late book", eq(f, ("book", d, "2027-03-08"), "1.50")),
        ("a week late magazine", eq(f, ("magazine", d, "2027-03-08"), "0.60")),
        ("closed keyword", eq(f, ("book", d, "2027-03-08"), "1.25", closed={"2027-03-02"})),
        ("4 days late laptop", eq(f, ("laptop", d, "2027-03-05"), "20.00")),
        ("laptop exactly at the cap", eq(f, ("laptop", d, "2027-03-10"), "40.00")),
        ("laptop over the cap", eq(f, ("laptop", d, "2027-03-11"), "40.00")),
        ("dvd capped", eq(f, ("dvd", d, "2027-03-20"), "12.00")),
        ("magazine capped", eq(f, ("magazine", d, "2027-03-31"), "2.00")),
        ("book capped", eq(f, ("book", d, "2027-04-30"), "8.00")),
        ("upper-case type invalid", bad(f, "Book", d, "2027-03-08")),
        ("bad return date invalid", bad(f, "book", "2027-02-30", "2027-03-08")),
        ("returned None invalid", bad(f, "book", d, None)),
        ("closed as text invalid", bad(f, "book", d, "2027-03-08", "2027-03-02")),
        ("bad closed date invalid", bad(f, "book", d, "2027-03-08", ["2027-13-01"])),
    ]


def c5(m):
    f = m.round_fine
    return [
        ("1.03 up", eq(f, ("1.03",), "1.05")),
        ("1.02 down", eq(f, ("1.02",), "1.00")),
        ("1.025 halfway up", eq(f, ("1.025",), "1.05")),
        ("12.375 halfway up", eq(f, ("12.375",), "12.40")),
        ("7.125 halfway up", eq(f, ("7.125",), "7.15")),
        ("0.99 to 1.00", eq(f, ("0.99",), "1.00")),
        ("0.97 is paid (E-5)", eq(f, ("0.97",), "0.95")),
        ("0.72 is paid (E-5)", eq(f, ("0.72",), "0.70")),
        ("0.60 is paid (E-5)", eq(f, ("0.60",), "0.60")),
        ("exactly 0.50 is paid (E-5)", eq(f, ("0.50",), "0.50")),
        ("0.49 rounds to 0.50 (E-5)", eq(f, ("0.49",), "0.50")),
        ("0.475 halfway to 0.50 (E-5)", eq(f, ("0.475",), "0.50")),
        ("0.474 waived", eq(f, ("0.474",), "0.00")),
        ("0.47 waived", eq(f, ("0.47",), "0.00")),
        ("0.10 waived", eq(f, ("0.10",), "0.00")),
        ("zero", eq(f, ("0",), "0.00")),
        ("integer", eq(f, (3,), "3.00")),
        ("one decimal", eq(f, ("2.5",), "2.50")),
        ("four decimals invalid", bad(f, "1.2345")),
        ("negative invalid", bad(f, "-1.00")),
        ("negative integer invalid", bad(f, -1)),
        ("float invalid", bad(f, 1.0)),
        ("True invalid", bad(f, True)),
        ("empty invalid", bad(f, "")),
        ("space invalid", bad(f, " 1")),
        ("comma invalid", bad(f, "1,00")),
        ("None invalid", bad(f, None)),
    ]


def c6(m):
    f = m.hold_order
    day = "2027-03-01"
    return [
        ("section example", eq(f, ([("H2", "2027-03-02", "adult", False), ("H1", "2027-03-01", "staff", False)],),
                               ["H1", "H2"])),
        ("child before adult", eq(f, ([("A", day, "adult", False), ("B", day, "child", False)],), ["B", "A"])),
        ("senior before adult", eq(f, ([("A", day, "adult", False), ("S", day, "senior", False)],), ["S", "A"])),
        ("child before senior", eq(f, ([("S1", day, "senior", False), ("C1", day, "child", False)],), ["C1", "S1"])),
        ("all four classes", eq(f, ([("t", day, "staff", False), ("a", day, "adult", False),
                                     ("s", day, "senior", False), ("k", day, "child", False)],), ["k", "s", "a", "t"])),
        ("staff after adult", eq(f, ([("T", day, "staff", False), ("A", day, "adult", False)],), ["A", "T"])),
        ("date beats class", eq(f, ([("K", "2027-03-02", "child", False), ("A", day, "adult", False)],), ["A", "K"])),
        ("accessibility first", eq(f, ([("A", day, "adult", False), ("Z", "2027-03-05", "staff", True)],), ["Z", "A"])),
        ("accessibility holds among themselves", eq(f, ([("X", "2027-03-04", "child", True), ("Y", day, "adult", False),
                                                         ("W", "2027-03-02", "staff", True)],), ["W", "X", "Y"])),
        ("accessibility, same date, by class", eq(f, ([("P", day, "adult", True), ("Q", day, "child", True)],),
                                                   ["Q", "P"])),
        ("id compared as text", eq(f, ([("H9", day, "adult", False), ("H10", day, "adult", False)],), ["H10", "H9"])),
        ("no holds", eq(f, ([],), [])),
        ("tuple of lists", eq(f, ((["B", day, "child", False], ["A", day, "adult", False]),), ["B", "A"])),
        ("repeated id invalid", bad(f, [("A", day, "adult", False), ("A", "2027-03-02", "child", False)])),
        ("accessibility as text invalid", bad(f, [("A", day, "adult", "no")])),
        ("accessibility 0 invalid", bad(f, [("A", day, "adult", 0)])),
        ("upper-case class invalid", bad(f, [("A", day, "Adult", False)])),
        ("bad date invalid", bad(f, [("A", "2027-02-30", "adult", False)])),
        ("short hold invalid", bad(f, [("A", day, "adult")])),
        ("empty id invalid", bad(f, [("", day, "adult", False)])),
        ("integer id invalid", bad(f, [(5, day, "adult", False)])),
        ("holds None invalid", bad(f, None)),
    ]


def c7(m):
    f = m.pickup_deadline
    return [
        ("ready Monday", eq(f, ("2027-03-01",), "2027-03-09")),
        ("ready Tuesday", eq(f, ("2027-03-02",), "2027-03-10")),
        ("ready Saturday", eq(f, ("2027-03-06",), "2027-03-15")),
        ("ready Sunday", eq(f, ("2027-03-07",), "2027-03-15")),
        ("closed last day", eq(f, ("2027-03-01", ["2027-03-09"]), "2027-03-10")),
        ("two closed days", eq(f, ("2027-03-01", ["2027-03-02", "2027-03-03"]), "2027-03-11")),
        ("closed day before the count changes nothing", eq(f, ("2027-03-01", ["2027-03-01"]), "2027-03-09")),
        ("over the month end", eq(f, ("2027-03-27",), "2027-04-05")),
        ("over the new year", eq(f, ("2027-12-24", ["2027-12-25", "2027-12-27", "2028-01-01"]), "2028-01-05")),
        ("closed keyword, as a set", eq(f, ("2027-03-01",), "2027-03-10", closed={"2027-03-09"})),
        ("closed as a tuple", eq(f, ("2027-03-01", ("2027-03-09",)), "2027-03-10")),
        ("30 February invalid", bad(f, "2027-02-30")),
        ("None invalid", bad(f, None)),
        ("closed as text invalid", bad(f, "2027-03-01", "2027-03-09")),
        ("integer closed date invalid", bad(f, "2027-03-01", [20270309])),
    ]


def c8(m):
    f = m.lost_charge
    return [
        ("new book", eq(f, ("book", "20.00", 0), "25.00")),
        ("book 3 years", eq(f, ("book", "20.00", 3), "19.00")),
        ("book 6 years", eq(f, ("book", "20.00", 6), "13.00")),
        ("book 7 years, floor (E-6)", eq(f, ("book", "20.00", 7), "12.00")),
        ("book 10 years, floor (E-6)", eq(f, ("book", "20.00", 10), "12.00")),
        ("book 30 years, floor (E-6)", eq(f, ("book", "20.00", 30), "12.00")),
        ("dvd 2 years, rounded", eq(f, ("dvd", "15.99", 2), "17.79")),
        ("dvd 9 years, floor rounded (E-6)", eq(f, ("dvd", "15.99", 9), "10.60")),
        ("magazine 1 year", eq(f, ("magazine", "4.50", 1), "6.05")),
        ("magazine 8 years, floor (E-6)", eq(f, ("magazine", "4.50", 8), "3.58")),
        ("laptop keeps its full price", eq(f, ("laptop", "600.00", 4), "620.00")),
        ("laptop integer price", eq(f, ("laptop", 600, 0), "620.00")),
        ("integer price", eq(f, ("book", 30, 0), "35.00")),
        ("half a cent up", eq(f, ("book", "12.35", 1), "16.12")),
        ("price zero", eq(f, ("book", "0", 0), "5.00")),
        ("negative age invalid", bad(f, "book", "20.00", -1)),
        ("True age invalid", bad(f, "book", "20.00", True)),
        ("float age invalid", bad(f, "book", "20.00", 1.5)),
        ("text age invalid", bad(f, "book", "20.00", "1")),
        ("negative price invalid", bad(f, "book", "-1.00", 1)),
        ("float price invalid", bad(f, "book", 10.0, 1)),
        ("price with three decimals invalid", bad(f, "book", "10.005", 1)),
        ("unknown type invalid", bad(f, "cd", "10.00", 1)),
    ]


def c9(m):
    e, r = m.expiry_date, m.renewal_open
    x = "2030-06-30"
    return [
        ("adult 3 years", eq(e, ("2027-03-15", "adult"), "2030-03-14")),
        ("senior 5 years", eq(e, ("2027-01-01", "senior"), "2031-12-31")),
        ("child 2 years", eq(e, ("2027-06-30", "child"), "2029-06-29")),
        ("staff from 1 March", eq(e, ("2027-03-01", "staff"), "2030-02-28")),
        ("adult from 29 February", eq(e, ("2028-02-29", "adult"), "2031-02-28")),
        ("child from 29 February", eq(e, ("2028-02-29", "child"), "2030-02-28")),
        ("senior from 29 February", eq(e, ("2028-02-29", "senior"), "2033-02-28")),
        ("adult from 1 March 2028", eq(e, ("2028-03-01", "adult"), "2031-02-28")),
        ("staff from 28 February", eq(e, ("2027-02-28", "staff"), "2030-02-27")),
        ("adult from 29 February 2024", eq(e, ("2024-02-29", "adult"), "2027-02-28")),
        ("unknown class invalid", bad(e, "2027-03-15", "member")),
        ("upper-case class invalid", bad(e, "2027-03-15", "Adult")),
        ("29 February 2027 invalid", bad(e, "2027-02-29", "adult")),
        ("start None invalid", bad(e, None, "adult")),
        ("window opens 90 days before (E-4)", eq(r, (x, "2030-04-01"), True)),
        ("76 days before (E-4)", eq(r, (x, "2030-04-15"), True)),
        ("91 days before", eq(r, (x, "2030-03-31"), False)),
        ("59 days before", eq(r, (x, "2030-05-02"), True)),
        ("on the expiry date", eq(r, (x, "2030-06-30"), True)),
        ("30 days after", eq(r, (x, "2030-07-30"), True)),
        ("31 days after", eq(r, (x, "2030-07-31"), False)),
        ("long before", eq(r, (x, "2029-01-01"), False)),
        ("bad expiry invalid", bad(r, "2030-02-30", "2030-01-01")),
        ("today None invalid", bad(r, x, None)),
    ]


def c10(m):
    f = m.blocked
    return [
        ("adult 14.99", eq(f, ("14.99", 0, "adult"), False)),
        ("adult 15.00", eq(f, ("15.00", 0, "adult"), True)),
        ("senior 15", eq(f, ("15", 0, "senior"), True)),
        ("staff integer 15", eq(f, (15, 0, "staff"), True)),
        ("adult 12.00", eq(f, ("12.00", 0, "adult"), False)),
        ("adult 10.00", eq(f, ("10.00", 0, "adult"), False)),
        ("staff 10.00", eq(f, ("10.00", 0, "staff"), False)),
        ("child 5.00", eq(f, ("5.00", 0, "child"), True)),
        ("child 4.99", eq(f, ("4.99", 0, "child"), False)),
        ("child 14.99", eq(f, ("14.99", 0, "child"), True)),
        ("adult 5 overdue", eq(f, ("0", 5, "adult"), True)),
        ("adult 4 overdue", eq(f, ("0", 4, "adult"), False)),
        ("senior 6 overdue", eq(f, ("0.00", 6, "senior"), True)),
        ("staff 5 overdue", eq(f, (0, 5, "staff"), True)),
        ("child 3 overdue", eq(f, ("0", 3, "child"), True)),
        ("child 2 overdue", eq(f, ("0", 2, "child"), False)),
        ("nothing owed", eq(f, ("0", 0, "adult"), False)),
        ("float owed invalid", bad(f, 15.0, 0, "adult")),
        ("negative owed invalid", bad(f, "-1.00", 0, "adult")),
        ("negative integer owed invalid", bad(f, -1, 0, "adult")),
        ("three decimals invalid", bad(f, "1.234", 0, "adult")),
        ("negative count invalid", bad(f, "0", -1, "adult")),
        ("True count invalid", bad(f, "0", True, "adult")),
        ("upper-case class invalid", bad(f, "0", 0, "Child")),
    ]


def c11(m):
    f = m.transfer_arrival
    return [
        ("same branch, same day", eq(f, ("2027-03-07", "CEN", "CEN"), "2027-03-07")),
        ("same zone, Monday", eq(f, ("2027-03-01", "CEN", "HIL"), "2027-03-02")),
        ("same zone, Friday", eq(f, ("2027-03-05", "CEN", "HIL"), "2027-03-08")),
        ("same zone, sent Saturday", eq(f, ("2027-03-06", "HIL", "CEN"), "2027-03-08")),
        ("A to B, Thursday", eq(f, ("2027-03-04", "CEN", "NOR"), "2027-03-08")),
        ("B to A, Monday", eq(f, ("2027-03-01", "RIV", "CEN"), "2027-03-03")),
        ("A to C, Friday", eq(f, ("2027-03-05", "HIL", "PAR"), "2027-03-09")),
        ("B to C, Monday", eq(f, ("2027-03-01", "NOR", "PAR"), "2027-03-04")),
        ("B to C, Wednesday", eq(f, ("2027-03-03", "NOR", "EAS"), "2027-03-08")),
        ("C to B, Friday", eq(f, ("2027-03-05", "PAR", "RIV"), "2027-03-10")),
        ("closed Monday", eq(f, ("2027-03-05", "CEN", "HIL", ["2027-03-08"]), "2027-03-09")),
        ("closed keyword, as a set", eq(f, ("2027-03-01", "EAS", "PAR"), "2027-03-03", closed={"2027-03-02"})),
        ("lower-case branch invalid", bad(f, "2027-03-01", "cen", "HIL")),
        ("unknown branch invalid", bad(f, "2027-03-01", "CEN", "XYZ")),
        ("None branch invalid", bad(f, "2027-03-01", None, "HIL")),
        ("bad date invalid", bad(f, "2027-02-30", "CEN", "HIL")),
        ("closed as text invalid", bad(f, "2027-03-01", "CEN", "HIL", "2027-03-02")),
    ]


def c12(m):
    f = m.hold_allowed
    return [
        ("adult 14", eq(f, ("adult", 14, "book"), True)),
        ("adult 15", eq(f, ("adult", 15, "book"), False)),
        ("adult 16", eq(f, ("adult", 16, "dvd"), False)),
        ("child 4", eq(f, ("child", 4, "book"), True)),
        ("child 5", eq(f, ("child", 5, "book"), False)),
        ("senior 14", eq(f, ("senior", 14, "magazine"), True)),
        ("senior 15", eq(f, ("senior", 15, "book"), False)),
        ("staff 24", eq(f, ("staff", 24, "book"), True)),
        ("staff 25", eq(f, ("staff", 25, "book"), False)),
        ("first laptop hold", eq(f, ("adult", 3, "laptop"), True)),
        ("second laptop hold", eq(f, ("adult", 3, "laptop", 1), False)),
        ("child laptop hold is not allowed", eq(f, ("child", 0, "laptop"), False)),
        ("staff laptop under the limit", eq(f, ("staff", 24, "laptop", 0), True)),
        ("staff laptop at the limit", eq(f, ("staff", 25, "laptop", 0), False)),
        ("book with a laptop hold", eq(f, ("adult", 3, "book", 1), True)),
        ("laptop holds keyword", eq(f, ("senior", 2, "laptop"), False, laptop_holds=1)),
        ("more laptop holds than holds invalid", bad(f, "adult", 1, "book", 2)),
        ("negative holds invalid", bad(f, "adult", -1, "book")),
        ("True holds invalid", bad(f, "adult", True, "book")),
        ("unknown item invalid", bad(f, "adult", 1, "cd")),
        ("upper-case class invalid", bad(f, "Adult", 1, "book")),
    ]


def c13(m):
    f = m.reminder_dates
    return [
        ("Wednesday return date (E-2)", eq(f, ("2027-03-10",), ["2027-03-08", "2027-03-17", "2027-04-07", "2027-04-21"])),
        ("courtesy on Sunday moves back (E-2)",
         eq(f, ("2027-03-09",), ["2027-03-06", "2027-03-16", "2027-04-06", "2027-04-20"])),
        ("Sunday return date (E-2)", eq(f, ("2027-03-14",), ["2027-03-12", "2027-03-22", "2027-04-12", "2027-04-26"])),
        ("closed courtesy day moves back (E-2)",
         eq(f, ("2027-03-10", ["2027-03-08"]), ["2027-03-06", "2027-03-17", "2027-04-07", "2027-04-21"])),
        ("closed second notice day moves on (E-2)",
         eq(f, ("2027-03-10", ["2027-04-07"]), ["2027-03-08", "2027-03-17", "2027-04-08", "2027-04-21"])),
        ("closed 31 March changes nothing (E-2)",
         eq(f, ("2027-03-10", ["2027-03-31"]), ["2027-03-08", "2027-03-17", "2027-04-07", "2027-04-21"])),
        ("January (E-2)", eq(f, ("2027-01-20",), ["2027-01-18", "2027-01-27", "2027-02-17", "2027-03-03"])),
        ("leap February (E-2)", eq(f, ("2028-02-01",), ["2028-01-29", "2028-02-08", "2028-02-29", "2028-03-14"])),
        ("closed keyword, as a set (E-2)",
         eq(f, ("2027-03-10",), ["2027-03-08", "2027-03-18", "2027-04-07", "2027-04-21"], closed={"2027-03-17"})),
        ("bad date invalid", bad(f, "2027-02-30")),
        ("None invalid", bad(f, None)),
        ("closed as text invalid", bad(f, "2027-03-10", "2027-03-08")),
        ("closed None item invalid", bad(f, "2027-03-10", [None])),
    ]


def c14(m):
    c, v = m.card_number, m.is_valid_card

    def never_raises():
        try:
            return v(None) is False and v(1234567890125) is False and v(["1234567890125"]) is False
        except Exception:
            return False
    return [
        ("123456789012", eq(c, ("123456789012",), "1234567890125")),
        ("000000000001", eq(c, ("000000000001",), "0000000000019")),
        ("000000000010", eq(c, ("000000000010",), "0000000000108")),
        ("100000000000", eq(c, ("100000000000",), "1000000000004")),
        ("weight 7 on the 6th digit", eq(c, ("000000100000",), "0000001000004")),
        ("weight 2 again on the 7th digit", eq(c, ("000001000000",), "0000010000009")),
        ("check value 10 is X", eq(c, ("000000000006",), "000000000006X")),
        ("all zeros, check 0", eq(c, ("000000000000",), "0000000000000")),
        ("sum divides by 11, check 0", eq(c, ("000000000014",), "0000000000140")),
        ("290000000030, check 0", eq(c, ("290000000030",), "2900000000300")),
        ("290000000001", eq(c, ("290000000001",), "2900000000017")),
        ("11 digits invalid", bad(c, "12345678901")),
        ("13 digits invalid", bad(c, "1234567890123")),
        ("letter invalid", bad(c, "12345678901a")),
        ("integer invalid", bad(c, 123456789012)),
        ("space invalid", bad(c, " 23456789012")),
        ("None invalid", bad(c, None)),
        ("valid 1234567890125", eq(v, ("1234567890125",), True)),
        ("wrong check", eq(v, ("1234567890124",), False)),
        ("valid with X", eq(v, ("000000000006X",), True)),
        ("lower-case x not valid", eq(v, ("000000000006x",), False)),
        ("valid with check 0", eq(v, ("0000000000140",), True)),
        ("all zeros valid", eq(v, ("0000000000000",), True)),
        ("12 characters not valid", eq(v, ("123456789012",), False)),
        ("14 characters not valid", eq(v, ("12345678901251",), False)),
        ("letter in the base not valid", eq(v, ("12345678901X5",), False)),
        ("is_valid_card never raises", never_raises),
    ]


SUITE = [("C1", "lending.loans", c1), ("C2", "lending.due", c2), ("C3", "lending.renewals", c3),
         ("C4", "lending.fines", c4), ("C5", "lending.rounding", c5), ("C6", "lending.holds", c6),
         ("C7", "lending.shelf", c7), ("C8", "lending.lost", c8), ("C9", "lending.membership", c9),
         ("C10", "lending.suspension", c10), ("C11", "lending.transfers", c11), ("C12", "lending.limits", c12),
         ("C13", "lending.reminders", c13), ("C14", "lending.cards", c14)]


def main():
    results = {}
    for cid, module, build in SUITE:
        try:
            cases = build(importlib.import_module(module))
        except Exception as exc:
            results[cid] = {"correct": False, "passed": 0, "total": 0,
                            "failures": [f"could not load: {type(exc).__name__}: {exc}"]}
            continue
        failures = []
        for label, thunk in cases:
            try:
                ok = thunk() is True
            except Exception as exc:
                ok = False
                label = f"{label} [{type(exc).__name__}]"
            if not ok:
                failures.append(label)
        results[cid] = {"correct": not failures, "passed": len(cases) - len(failures),
                        "total": len(cases), "failures": failures}
    json.dump(results, sys.stdout, indent=2)


if __name__ == "__main__":
    main()
