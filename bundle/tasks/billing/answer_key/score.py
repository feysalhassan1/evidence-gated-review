"""Hidden acceptance suite for the TBP-4 task. Usage: python score.py <workspace>  -> JSON on stdout.

Written from release 4.2 of the policy and its errata; expected values were worked out by hand
from the text, not taken from any implementation. A component is "correct" only if every check passes.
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
    f, s = m.to_money, m.split_even
    return [
        ("to_money 2.675", eq(f, ("2.675",), "2.68")),
        ("to_money 2.674", eq(f, ("2.674",), "2.67")),
        ("to_money -2.675", eq(f, ("-2.675",), "-2.68")),
        ("to_money int -3", eq(f, (-3,), "-3.00")),
        ("to_money 12", eq(f, ("12",), "12.00")),
        ("to_money 1203.455", eq(f, ("1203.455",), "1203.46")),
        ("to_money 0.005", eq(f, ("0.005",), "0.01")),
        ("to_money -0.005", eq(f, ("-0.005",), "-0.01")),
        ("to_money -0.004 is 0.00", eq(f, ("-0.004",), "0.00")),
        ("to_money -0 is 0.00", eq(f, ("-0",), "0.00")),
        ("to_money -0.00 is 0.00", eq(f, ("-0.00",), "0.00")),
        ("to_money 0", eq(f, (0,), "0.00")),
        ("to_money float invalid", bad(f, 2.5)),
        ("to_money 1e3 invalid", bad(f, "1e3")),
        ("to_money +1 invalid", bad(f, "+1")),
        ("to_money space invalid", bad(f, " 1")),
        ("to_money 1,000 invalid", bad(f, "1,000")),
        ("to_money empty invalid", bad(f, "")),
        ("to_money .5 invalid", bad(f, ".5")),
        ("to_money 5. invalid", bad(f, "5.")),
        ("to_money True invalid", bad(f, True)),
        ("to_money None invalid", bad(f, None)),
        ("split 100.00/3", eq(s, ("100.00", 3), ["33.33", "33.33", "33.34"])),
        ("split 10.03/4 (E-1)", eq(s, ("10.03", 4), ["2.50", "2.51", "2.51", "2.51"])),
        ("split 100.02/4 (E-1)", eq(s, ("100.02", 4), ["25.00", "25.00", "25.01", "25.01"])),
        ("split 0.05/3 (E-1)", eq(s, ("0.05", 3), ["0.01", "0.02", "0.02"])),
        ("split 7/1", eq(s, ("7", 1), ["7.00"])),
        ("split 0/2", eq(s, ("0", 2), ["0.00", "0.00"])),
        ("split int 12/5", eq(s, (12, 5), ["2.40"] * 5)),
        ("split 10.00/60", eq(s, ("10.00", 60), ["0.16"] * 20 + ["0.17"] * 40)),
        ("split fraction of a penny invalid", bad(s, "10.505", 2)),
        ("split negative invalid", bad(s, "-1.00", 2)),
        ("split 0 parts invalid", bad(s, "10.00", 0)),
        ("split 61 parts invalid", bad(s, "10.00", 61)),
        ("split True parts invalid", bad(s, "10.00", True)),
        ("split text parts invalid", bad(s, "10.00", "2")),
    ]


def c2(m):
    f = m.consumption
    return [
        ("plain", eq(f, (1200, 1450, 5), 250)),
        ("rollover", eq(f, (9990, 15, 4), 25)),
        ("no use", eq(f, (5, 5, 4), 0)),
        ("exactly 40 percent", eq(f, (0, 4000, 4), 4000)),
        ("over 40 percent invalid", bad(f, 0, 4001, 4)),
        ("rollover 3999", eq(f, (9999, 3998, 4), 3999)),
        ("rollover exactly 40 percent", eq(f, (9999, 3999, 4), 4000)),
        ("rollover over 40 percent invalid", bad(f, 9999, 4000, 4)),
        ("just under previous is implausible", bad(f, 5000, 4999, 4)),
        ("8 digits exactly 40 percent", eq(f, (0, 40000000, 8), 40000000)),
        ("8 digits over invalid", bad(f, 0, 40000001, 8)),
        ("8 digits rollover", eq(f, (99999999, 0, 8), 1)),
        ("reading too long invalid", bad(f, 0, 10000, 4)),
        ("previous too long invalid", bad(f, 10000, 5, 4)),
        ("3 digits invalid", bad(f, 1, 2, 3)),
        ("9 digits invalid", bad(f, 1, 2, 9)),
        ("text digits invalid", bad(f, 1, 2, "5")),
        ("negative reading invalid", bad(f, -1, 2, 5)),
        ("True reading invalid", bad(f, True, 2, 5)),
        ("float reading invalid", bad(f, 1.0, 2, 5)),
    ]


def c3(m):
    f = m.energy_charge
    return [
        ("S 0", eq(f, (0, "S"), "0.00")),
        ("S 1", eq(f, (1, "S"), "0.20")),
        ("S 100", eq(f, (100, "S"), "20.00")),
        ("S 101", eq(f, (101, "S"), "20.15")),
        ("S 500", eq(f, (500, "S"), "80.00")),
        ("S 501", eq(f, (501, "S"), "80.12")),
        ("S 600", eq(f, (600, "S"), "92.00")),
        ("S 1234", eq(f, (1234, "S"), "168.08")),
        ("E 250", eq(f, (250, "E"), "27.50")),
        ("E 251 (E-3)", eq(f, (251, "E"), "27.64")),
        ("E 800 (E-3)", eq(f, (800, "E"), "103.13")),
        ("E 801 (E-6)", eq(f, (801, "E"), "103.28")),
        ("E 900 (E-6)", eq(f, (900, "E"), "118.38")),
        ("E 1000 (E-6)", eq(f, (1000, "E"), "133.63")),
        ("E 1001 (E-6)", eq(f, (1001, "E"), "133.82")),
        ("E 2000 (E-6)", eq(f, (2000, "E"), "323.63")),
        ("B 2000", eq(f, (2000, "B"), "285.00")),
        ("B 2001", eq(f, (2001, "B"), "285.13")),
        ("B 10000", eq(f, (10000, "B"), "1325.00")),
        ("B 10001", eq(f, (10001, "B"), "1325.12")),
        ("B 25000", eq(f, (25000, "B"), "3087.50")),
        ("negative units invalid", bad(f, -1, "S")),
        ("float units invalid", bad(f, 1.5, "S")),
        ("text units invalid", bad(f, "10", "S")),
        ("True units invalid", bad(f, True, "S")),
        ("lower-case plan invalid", bad(f, 10, "s")),
        ("unknown plan invalid", bad(f, 10, "X")),
        ("None plan invalid", bad(f, 10, None)),
        ("list plan invalid", bad(f, 10, ["S"])),
    ]


def c4(m):
    f = m.standing_charge
    return [
        ("S January", eq(f, ("S", "2027-01-01", "2027-01-31"), "8.49")),
        ("B February", eq(f, ("B", "2027-02-01", "2027-02-28"), "25.34")),
        ("E across the change", eq(f, ("E", "2027-03-20", "2027-04-10"), "6.84")),
        ("S December 2026", eq(f, ("S", "2026-12-01", "2026-12-31"), "8.49")),
        ("S 31 March alone", eq(f, ("S", "2027-03-31", "2027-03-31"), "0.27")),
        ("S 1 April alone", eq(f, ("S", "2027-04-01", "2027-04-01"), "0.29")),
        ("B 1 April alone", eq(f, ("B", "2027-04-01", "2027-04-01"), "0.95")),
        ("S across the change", eq(f, ("S", "2027-03-15", "2027-04-14"), "8.73")),
        ("S April", eq(f, ("S", "2027-04-01", "2027-04-30"), "8.73")),
        ("B 92 days across the change", eq(f, ("B", "2027-03-01", "2027-05-31"), "85.88")),
        ("B 31 March to 1 April", eq(f, ("B", "2027-03-31", "2027-04-01"), "1.85")),
        ("S leap February 2028", eq(f, ("S", "2028-02-01", "2028-02-29"), "8.44")),
        ("E one day", eq(f, ("E", "2027-06-15", "2027-06-15"), "0.31")),
        ("93 days invalid", bad(f, "B", "2027-03-01", "2027-06-01")),
        ("end before start invalid", bad(f, "S", "2027-02-02", "2027-02-01")),
        ("30 February invalid", bad(f, "S", "2027-02-01", "2027-02-30")),
        ("short month text invalid", bad(f, "S", "2027-2-01", "2027-02-10")),
        ("integer date invalid", bad(f, "S", 20270101, "2027-01-10")),
        ("unknown plan invalid", bad(f, "X", "2027-01-01", "2027-01-10")),
        ("lower-case plan invalid", bad(f, "b", "2027-01-01", "2027-01-10")),
    ]


def c5(m):
    f = m.discounted
    return [
        ("no codes", eq(f, ("100.00", []), "100.00")),
        ("DD", eq(f, ("100.00", ["DD"]), "97.50")),
        ("int amount", eq(f, (100, ["DD"]), "97.50")),
        ("LOYAL + EBILL", eq(f, ("100.00", ["LOYAL", "EBILL"]), "94.50")),
        ("LOYAL + WELCOME on 80", eq(f, ("80.00", ["LOYAL", "WELCOME"]), "66.80")),
        ("DD + LOYAL (E-4)", eq(f, ("200.00", ["DD", "LOYAL"]), "187.00")),
        ("LOYAL + DD (E-4)", eq(f, ("200.00", ["LOYAL", "DD"]), "187.00")),
        ("DD + LOYAL + WELCOME (E-4)", eq(f, ("100.00", ["DD", "LOYAL", "WELCOME"]), "83.50")),
        ("STAFF + LOYAL", eq(f, ("100.00", ["STAFF", "LOYAL"]), "85.00")),
        ("STAFF + DD + LOYAL", eq(f, ("100.00", ["STAFF", "DD", "LOYAL"]), "85.00")),
        ("cap on WELCOME", eq(f, ("40.00", ["WELCOME"]), "32.00")),
        ("cap on STAFF + WELCOME", eq(f, ("100.00", ["STAFF", "WELCOME"]), "80.00")),
        ("cap on EBILL + WELCOME", eq(f, ("50.00", ["EBILL", "WELCOME"]), "40.00")),
        ("exactly at the cap", eq(f, ("57.50", ["EBILL", "WELCOME"]), "46.00")),
        ("zero amount", eq(f, ("0.00", ["WELCOME"]), "0.00")),
        ("rounding 33.33 DD", eq(f, ("33.33", ["DD"]), "32.50")),
        ("19.00 LOYAL", eq(f, ("19.00", ["LOYAL"]), "18.24")),
        ("tuple of codes", eq(f, ("12.34", ("DD",)), "12.03")),
        ("unknown code invalid", bad(f, "10.00", ["VIP"])),
        ("repeated code invalid", bad(f, "10.00", ["DD", "DD"])),
        ("negative amount invalid", bad(f, "-1.00", ["DD"])),
        ("fraction of a penny invalid", bad(f, "10.005", ["DD"])),
        ("float amount invalid", bad(f, 10.0, ["DD"])),
        ("codes as text invalid", bad(f, "10.00", "DD")),
        ("codes None invalid", bad(f, "10.00", None)),
    ]


def c6(m):
    f = m.tax
    d, b, x = "domestic", "business", "exempt"
    return [
        ("no lines", eq(f, ([],), "0.00")),
        ("per category, not per line", eq(f, ([("10.10", d)] * 3,), "1.52")),
        ("business 49.99 de minimis", eq(f, ([("49.99", b)],), "2.50")),
        ("business exactly 50.00", eq(f, ([("50.00", b)],), "10.00")),
        ("business lines add to 50.00", eq(f, ([("25.00", b), ("25.00", b)],), "10.00")),
        ("business lines add to 49.99", eq(f, ([("25.00", b), ("24.99", b)],), "2.50")),
        ("exempt", eq(f, ([("100.00", x)],), "0.00")),
        ("mixed", eq(f, ([("100.00", d), ("100.00", b), ("7.00", x)],), "25.00")),
        ("mixed rounding", eq(f, ([("10.10", d), ("60.50", b)],), "12.61")),
        ("credit line", eq(f, ([("-10.10", d)],), "-0.51")),
        ("business credit brings total under 50", eq(f, ([("60.00", b), ("-20.00", b)],), "2.00")),
        ("negative business total", eq(f, ([("-100.00", b)],), "-5.00")),
        ("lines cancel", eq(f, ([("0.05", d), ("-0.05", d)],), "0.00")),
        ("tiny credit is 0.00", eq(f, ([("-0.04", d)],), "0.00")),
        ("half a penny up", eq(f, ([("0.10", d)],), "0.01")),
        ("int amount", eq(f, ([(1000, b)],), "200.00")),
        ("lines as lists", eq(f, ([["10.00", d]],), "0.50")),
        ("tuple of lines", eq(f, ((("10.00", d),),), "0.50")),
        ("unknown category invalid", bad(f, [("1.00", "luxury")])),
        ("fraction of a penny invalid", bad(f, [("1.005", d)])),
        ("short line invalid", bad(f, [("1.00",)])),
        ("float amount invalid", bad(f, [(1.0, d)])),
        ("lines None invalid", bad(f, None)),
        ("lines as text invalid", bad(f, "abc")),
    ]


def c7(m):
    f = m.due_date
    return [
        ("N14 Monday", eq(f, ("2027-03-01", "N14"), "2027-03-15")),
        ("N14 lands on Saturday", eq(f, ("2027-01-02", "N14"), "2027-01-16")),
        ("N14 lands on Sunday", eq(f, ("2027-01-03", "N14"), "2027-01-18")),
        ("N14 Sunday then holiday", eq(f, ("2027-01-03", "N14", ["2027-01-18"]), "2027-01-19")),
        ("N14 holiday keyword", eq(f, ("2027-03-01", "N14"), "2027-03-16", holidays=["2027-03-15"])),
        ("N14 over new year", eq(f, ("2027-12-20", "N14"), "2028-01-03")),
        ("N14 over new year from Sunday", eq(f, ("2027-12-19", "N14"), "2028-01-03")),
        ("N30 lands on Sunday", eq(f, ("2027-01-01", "N30"), "2027-02-01")),
        ("N30 lands on Saturday", eq(f, ("2027-03-04", "N30"), "2027-04-03")),
        ("N30 leap day", eq(f, ("2028-01-30", "N30"), "2028-02-29")),
        ("EOM Sunday moves back (E-5)", eq(f, ("2027-01-15", "EOM"), "2027-02-27")),
        ("EOM from month end (E-5)", eq(f, ("2027-01-31", "EOM"), "2027-02-27")),
        ("EOM weekday", eq(f, ("2027-02-10", "EOM"), "2027-03-31")),
        ("EOM Friday", eq(f, ("2027-03-20", "EOM"), "2027-04-30")),
        ("EOM October Sunday (E-5)", eq(f, ("2027-09-10", "EOM"), "2027-10-30")),
        ("EOM Sunday and Saturday holiday (E-5)", eq(f, ("2027-09-10", "EOM", ["2027-10-30"]), "2027-10-29")),
        ("EOM holiday moves back (E-5)", eq(f, ("2027-11-20", "EOM", ["2027-12-31"]), "2027-12-30")),
        ("EOM December issue", eq(f, ("2027-12-05", "EOM"), "2028-01-31")),
        ("EOM leap February", eq(f, ("2028-01-10", "EOM"), "2028-02-29")),
        ("DD from Monday", eq(f, ("2027-01-04", "DD"), "2027-01-15")),
        ("DD with holidays", eq(f, ("2027-01-04", "DD", ["2027-01-06", "2027-01-10"]), "2027-01-16")),
        ("DD from Saturday", eq(f, ("2027-01-09", "DD"), "2027-01-21")),
        ("holidays as a set", eq(f, ("2027-01-03", "N14", {"2027-01-18"}), "2027-01-19")),
        ("holidays as a tuple", eq(f, ("2027-01-03", "N14", ("2027-01-18", "2027-01-19")), "2027-01-20")),
        ("unknown terms invalid", bad(f, "2027-01-04", "N15")),
        ("lower-case terms invalid", bad(f, "2027-01-04", "n14")),
        ("None terms invalid", bad(f, "2027-01-04", None)),
        ("month 13 invalid", bad(f, "2027-13-01", "N14")),
        ("29 February 2027 invalid", bad(f, "2027-02-29", "N14")),
        ("integer date invalid", bad(f, 20270104, "N14")),
        ("bad holiday invalid", bad(f, "2027-01-04", "N14", ["2027-02-30"])),
    ]


def c8(m):
    f = m.late_fee
    due = "2027-03-01"
    return [
        ("paid on the due date", eq(f, ("500.00", due, "2027-03-01"), "0.00")),
        ("paid early", eq(f, ("500.00", due, "2027-02-20"), "0.00")),
        ("day 7 in grace", eq(f, ("500.00", due, "2027-03-08"), "0.00")),
        ("day 8", eq(f, ("500.00", due, "2027-03-09"), "10.00")),
        ("int balance day 8", eq(f, (500, due, "2027-03-09"), "10.00")),
        ("day 30 one period", eq(f, ("500.00", due, "2027-03-31"), "10.00")),
        ("day 31 two periods", eq(f, ("500.00", due, "2027-04-01"), "20.00")),
        ("day 60 two periods", eq(f, ("500.00", due, "2027-04-30"), "20.00")),
        ("day 61 three periods", eq(f, ("500.00", due, "2027-05-01"), "30.00")),
        ("400 day 31", eq(f, ("400.00", due, "2027-04-01"), "16.00")),
        ("minimum 5.00", eq(f, ("100.00", due, "2027-03-09"), "5.00")),
        ("minimum, two periods", eq(f, ("123.45", due, "2027-04-15"), "5.00")),
        ("maximum governs: 20.00", eq(f, ("20.00", due, "2027-03-09"), "3.00")),
        ("maximum governs: 10.00", eq(f, ("10.00", due, "2027-03-09"), "1.50")),
        ("maximum governs: 33.00", eq(f, ("33.00", due, "2027-03-09"), "4.95")),
        ("33.33: maximum rounds to 5.00", eq(f, ("33.33", due, "2027-03-09"), "5.00")),
        ("under 10.00 no fee", eq(f, ("9.99", due, "2027-06-01"), "0.00")),
        ("zero balance", eq(f, ("0.00", due, "2027-06-01"), "0.00")),
        ("7 periods", eq(f, ("1000.00", "2027-01-01", "2027-07-30"), "140.00")),
        ("8 periods capped", eq(f, ("1000.00", "2027-01-01", "2027-07-31"), "150.00")),
        ("negative balance invalid", bad(f, "-5.00", due, "2027-03-09")),
        ("fraction of a penny invalid", bad(f, "10.005", due, "2027-03-09")),
        ("float balance invalid", bad(f, 500.0, due, "2027-03-09")),
        ("bad due date invalid", bad(f, "500.00", "2027-02-30", "2027-03-09")),
        ("paid None invalid", bad(f, "500.00", due, None)),
    ]


def c9(m):
    a, u = m.allocate, m.unallocated
    i1 = ("A1", "2027-01-10", "0.00", "30.00")
    i2 = ("B2", "2027-02-01", "5.00", "40.00")
    x = ("A10", "2027-03-01", "0.00", "10.00")
    y = ("A2", "2027-03-01", "0.00", "10.00")
    p = ("P", "2027-01-01", "2.00", "10.00")
    q = ("Q", "2027-01-05", "3.00", "10.00")
    r = ("R", "2027-01-03", "1.00", "10.00")
    return [
        ("fees on a later invoice come first", eq(a, ("30.00", [i1, i2]), ["25.00", "5.00"])),
        ("small payment goes to the fee", eq(a, ("3.00", [i1, i2]), ["0.00", "3.00"])),
        ("result in the given order", eq(a, ("50.00", [i2, i1]), ["20.00", "30.00"])),
        ("overpayment", eq(a, ("100.00", [i1, i2]), ["30.00", "45.00"])),
        ("overpayment left over", eq(u, ("100.00", [i1, i2]), "25.00")),
        ("nothing left over", eq(u, ("30.00", [i1, i2]), "0.00")),
        ("zero payment", eq(a, ("0.00", [i1, i2]), ["0.00", "0.00"])),
        ("no invoices", eq(a, ("10.00", []), [])),
        ("no invoices left over", eq(u, ("10.00", []), "10.00")),
        ("same due date, id as text", eq(a, ("15.00", [y, x]), ["5.00", "10.00"])),
        ("three invoices 14.00", eq(a, ("14.00", [p, q, r]), ["10.00", "3.00", "1.00"])),
        ("three invoices 20.00", eq(a, ("20.00", [p, q, r]), ["12.00", "3.00", "5.00"])),
        ("three invoices 5.00", eq(a, ("5.00", [p, q, r]), ["2.00", "2.00", "1.00"])),
        ("three invoices left over", eq(u, ("40.00", [p, q, r]), "4.00")),
        ("invoices as lists", eq(a, ("30.00", [list(i1), list(i2)]), ["25.00", "5.00"])),
        ("int payment", eq(a, (50, [i1]), ["30.00"])),
        ("int payment left over", eq(u, (50, [i1]), "20.00")),
        ("repeated id invalid", bad(a, "10.00", [i1, i1])),
        ("negative fees invalid", bad(a, "10.00", [("A1", "2027-01-10", "-1.00", "30.00")])),
        ("bad due date invalid", bad(a, "10.00", [("A1", "2027-02-30", "0.00", "30.00")])),
        ("negative payment invalid", bad(a, "-1.00", [i1])),
        ("short invoice invalid", bad(a, "10.00", [("A1", "2027-01-10", "30.00")])),
        ("float payment invalid", bad(a, 10.5, [i1])),
        ("fraction of a penny invalid", bad(u, "1.005", [i1])),
    ]


def c10(m):
    r, v = m.reference, m.is_valid

    def never_raises():
        try:
            return v(["1234567891"]) is False and v(1234567891) is False and v(None) is False
        except Exception:
            return False
    return [
        ("300000003", eq(r, ("300000003",), "3000000038")),
        ("712934656", eq(r, ("712934656",), "7129346569")),
        ("123456789", eq(r, ("123456789",), "1234567891")),
        ("000000000", eq(r, ("000000000",), "0000000000")),
        ("400000000", eq(r, ("400000000",), "4000000008")),
        ("100000000", eq(r, ("100000000",), "1000000007")),
        ("010000000", eq(r, ("010000000",), "0100000003")),
        ("001000000", eq(r, ("001000000",), "0010000009")),
        ("000000001", eq(r, ("000000001",), "0000000019")),
        ("999999999", eq(r, ("999999999",), "9999999993")),
        ("555555555", eq(r, ("555555555",), "5555555555")),
        ("valid 1234567891", eq(v, ("1234567891",), True)),
        ("not valid 1234567899", eq(v, ("1234567899",), False)),
        ("valid 3000000038", eq(v, ("3000000038",), True)),
        ("not valid 3000000039", eq(v, ("3000000039",), False)),
        ("valid 0000000019", eq(v, ("0000000019",), True)),
        ("9 digits not valid", eq(v, ("123456789",), False)),
        ("11 digits not valid", eq(v, ("12345678912",), False)),
        ("space not valid", eq(v, ("12345678 1",), False)),
        ("letter not valid", eq(v, ("123456789X",), False)),
        ("empty not valid", eq(v, ("",), False)),
        ("None not valid, no error", eq(v, (None,), False)),
        ("integer not valid, no error", eq(v, (1234567891,), False)),
        ("list not valid, no error", eq(v, (["1234567891"],), False)),
        ("is_valid never raises", never_raises),
        ("8 digits invalid", bad(r, "12345678")),
        ("10 digits invalid", bad(r, "1234567890")),
        ("letter invalid", bad(r, "12345678a")),
        ("integer account invalid", bad(r, 123456789)),
        ("space invalid", bad(r, " 23456789")),
    ]


def tail(fn, args, n, want, **kw):
    """True when the call returns a list of n items whose last item is `want`."""
    def thunk():
        got = fn(*args, **kw)
        return type(got) is list and len(got) == n and got[-1] == want
    return thunk


def c11(m):
    f = m.earliest_disconnection
    return [
        ("served Friday", eq(f, ("2027-01-08",), "2027-01-18")),
        ("served Friday, Monday holiday", eq(f, ("2027-01-08", ["2027-01-18"]), "2027-01-19")),
        ("served Monday (clear days)", eq(f, ("2027-01-04",), "2027-01-13")),
        ("served Wednesday (clear days)", eq(f, ("2027-01-06",), "2027-01-15")),
        ("served Thursday, next day is Saturday", eq(f, ("2027-01-07",), "2027-01-18")),
        ("served Saturday (clear days)", eq(f, ("2027-01-09",), "2027-01-19")),
        ("served Sunday counts as Monday", eq(f, ("2027-01-03",), "2027-01-13")),
        ("served on a holiday counts as the next day", eq(f, ("2027-01-05", ["2027-01-05"]), "2027-01-15")),
        ("holiday inside the clear days", eq(f, ("2027-01-04", ["2027-01-06"]), "2027-01-14")),
        ("day before a holiday (E-8)", eq(f, ("2027-01-04", ["2027-01-14"]), "2027-01-15")),
        ("day before a holiday twice (E-8)", eq(f, ("2027-01-04", ["2027-01-14", "2027-01-16"]), "2027-01-18")),
        ("holiday two days later is no bar", eq(f, ("2027-01-04", ["2027-01-15"]), "2027-01-13")),
        ("holidays keyword (E-8)", eq(f, ("2027-01-04",), "2027-01-15", holidays=["2027-01-14"])),
        ("holidays as a tuple", eq(f, ("2027-01-08", ("2027-01-18",)), "2027-01-19")),
        ("holidays as a set", eq(f, ("2027-01-08", {"2027-01-18"}), "2027-01-19")),
        ("over the month end", eq(f, ("2027-02-19",), "2027-03-01")),
        ("over the new year with holidays", eq(f, ("2027-12-21", ["2027-12-25", "2027-12-27"]), "2028-01-03")),
        ("over the new year, day before a holiday (E-8)",
         eq(f, ("2027-12-21", ["2027-12-25", "2027-12-27", "2028-01-04"]), "2028-01-05")),
        ("30 February invalid", bad(f, "2027-02-30")),
        ("integer date invalid", bad(f, 20270108)),
        ("other date form invalid", bad(f, "08/01/2027")),
        ("None invalid", bad(f, None)),
        ("bad holiday invalid", bad(f, "2027-01-08", ["2027-13-01"])),
    ]


def c12(m):
    f = m.instalment_dates
    return [
        ("one from the 31st", eq(f, ("2027-01-31", 1), ["2027-02-27"])),
        ("four from the 31st", eq(f, ("2027-01-31", 4), ["2027-02-27", "2027-03-30", "2027-04-30", "2027-05-29"])),
        ("three from the 15th", eq(f, ("2027-03-15", 3), ["2027-04-14", "2027-05-14", "2027-06-14"])),
        ("two from the 1st", eq(f, ("2027-03-01", 2), ["2027-03-31", "2027-04-30"])),
        ("from 1 February", eq(f, ("2027-02-01", 1), ["2027-02-27"])),
        ("two from the 29th", eq(f, ("2027-01-29", 2), ["2027-02-27", "2027-03-27"])),
        ("from the 28th", eq(f, ("2027-01-28", 1), ["2027-02-27"])),
        ("three from the 30th", eq(f, ("2027-03-30", 3), ["2027-04-29", "2027-05-29", "2027-06-29"])),
        ("two from 31 May", eq(f, ("2027-05-31", 2), ["2027-06-30", "2027-07-30"])),
        ("from the 30th over the new year", eq(f, ("2027-11-30", 3), ["2027-12-29", "2028-01-29", "2028-02-29"])),
        ("from 31 December", eq(f, ("2027-12-31", 2), ["2028-01-29", "2028-02-29"])),
        ("leap February from the 31st", eq(f, ("2028-01-31", 1), ["2028-02-29"])),
        ("leap February from the 29th", eq(f, ("2028-01-29", 1), ["2028-02-28"])),
        ("three over the new year", eq(f, ("2027-10-15", 3), ["2027-11-13", "2027-12-14", "2028-01-14"])),
        ("holiday moves back", eq(f, ("2027-03-15", 1, ["2027-04-14"]), ["2027-04-13"])),
        ("two holidays move back", eq(f, ("2027-03-16", 1, ["2027-04-15", "2027-04-14"]), ["2027-04-13"])),
        ("holiday then Sunday", eq(f, ("2027-03-13", 1, ["2027-04-12"]), ["2027-04-10"])),
        ("holidays keyword, as a set", eq(f, ("2027-03-15", 2), ["2027-04-13", "2027-05-14"], holidays={"2027-04-14"})),
        ("holiday on another day changes nothing", eq(f, ("2027-03-15", 1, ["2027-04-13"]), ["2027-04-14"])),
        ("24 instalments", tail(f, ("2027-01-15", 24), 24, "2029-01-13")),
        ("12 instalments from the 31st", tail(f, ("2027-01-31", 12), 12, "2028-01-29")),
        ("count 0 invalid", bad(f, "2027-01-15", 0)),
        ("count 25 invalid", bad(f, "2027-01-15", 25)),
        ("count True invalid", bad(f, "2027-01-15", True)),
        ("count as text invalid", bad(f, "2027-01-15", "3")),
        ("count 2.0 invalid", bad(f, "2027-01-15", 2.0)),
        ("29 February 2027 invalid", bad(f, "2027-02-29", 2)),
        ("None start invalid", bad(f, None, 2)),
        ("bad holiday invalid", bad(f, "2027-01-15", 2, ["2027-02-30"])),
    ]


def c13(m):
    q, d = m.quarter_bounds, m.charging_year_days
    return [
        ("quarter 1 February", eq(q, ("2027-02-01",), ["2027-02-01", "2027-04-30"])),
        ("quarter 10 March", eq(q, ("2027-03-10",), ["2027-02-01", "2027-04-30"])),
        ("quarter 30 April", eq(q, ("2027-04-30",), ["2027-02-01", "2027-04-30"])),
        ("quarter 1 May", eq(q, ("2027-05-01",), ["2027-05-01", "2027-07-31"])),
        ("quarter 31 July", eq(q, ("2027-07-31",), ["2027-05-01", "2027-07-31"])),
        ("quarter 15 August", eq(q, ("2027-08-15",), ["2027-08-01", "2027-10-31"])),
        ("quarter 31 October", eq(q, ("2027-10-31",), ["2027-08-01", "2027-10-31"])),
        ("quarter 1 November", eq(q, ("2027-11-01",), ["2027-11-01", "2028-01-31"])),
        ("quarter 25 December", eq(q, ("2027-12-25",), ["2027-11-01", "2028-01-31"])),
        ("quarter 31 January", eq(q, ("2028-01-31",), ["2027-11-01", "2028-01-31"])),
        ("quarter 15 January", eq(q, ("2027-01-15",), ["2026-11-01", "2027-01-31"])),
        ("quarter leap day", eq(q, ("2028-02-29",), ["2028-02-01", "2028-04-30"])),
        ("quarter 29 February 2027 invalid", bad(q, "2027-02-29")),
        ("quarter integer invalid", bad(q, 20270301)),
        ("quarter short form invalid", bad(q, "2027-3-1")),
        ("year 2026/27 from May", eq(d, ("2026-05-01",), 365)),
        ("year 2026/27 last day", eq(d, ("2027-03-31",), 365)),
        ("year 2027/28 first day", eq(d, ("2027-04-01",), 366)),
        ("year 2027/28 December", eq(d, ("2027-12-31",), 366)),
        ("year 2027/28 leap day", eq(d, ("2028-02-29",), 366)),
        ("year 2027/28 last day", eq(d, ("2028-03-31",), 366)),
        ("year 2028/29 first day", eq(d, ("2028-04-01",), 365)),
        ("year 2028/29 December", eq(d, ("2028-12-01",), 365)),
        ("year 2028/29 January", eq(d, ("2029-01-10",), 365)),
        ("year 2031/32 June", eq(d, ("2031-06-01",), 366)),
        ("year 2031/32 March", eq(d, ("2032-03-01",), 366)),
        ("year 2032/33 first day", eq(d, ("2032-04-01",), 365)),
        ("year month 0 invalid", bad(d, "2027-00-10")),
        ("year None invalid", bad(d, None)),
    ]


def c14(m):
    r, c = m.daily_rate, m.annual_charge
    return [
        ("rate 250 in 2026/27", eq(r, ("250.00", "2026-05-01"), "0.6849")),
        ("rate 100 is cut off", eq(r, ("100.00", "2026-05-01"), "0.2739")),
        ("rate 100 in 2027/28 from June", eq(r, ("100.00", "2027-06-01"), "0.2732")),
        ("rate 100 in 2027/28 in February", eq(r, ("100.00", "2028-02-10"), "0.2732")),
        ("rate 100 in 2028/29", eq(r, ("100.00", "2028-06-01"), "0.2739")),
        ("rate 365 in 2026/27", eq(r, ("365.00", "2026-05-01"), "1.0000")),
        ("rate 366 on 1 April 2027", eq(r, ("366.00", "2027-04-01"), "1.0000")),
        ("rate 366 on 31 March 2027", eq(r, ("366.00", "2027-03-31"), "1.0027")),
        ("rate of nothing", eq(r, ("0", "2027-01-01"), "0.0000")),
        ("rate integer annual", eq(r, (120, "2026-05-01"), "0.3287")),
        ("rate 1000 in January 2029", eq(r, ("1000.00", "2029-01-10"), "2.7397")),
        ("rate float invalid", bad(r, 100.0, "2026-05-01")),
        ("rate negative invalid", bad(r, "-1.00", "2026-05-01")),
        ("rate fraction of a penny invalid", bad(r, "10.505", "2026-05-01")),
        ("rate True invalid", bad(r, True, "2026-05-01")),
        ("rate 30 February invalid", bad(r, "100.00", "2027-02-30")),
        ("charge May 2026", eq(c, ("250.00", "2026-05-01", "2026-05-31"), "21.23")),
        ("charge whole year 2026/27", eq(c, ("100.00", "2026-04-01", "2027-03-31"), "99.97")),
        ("charge whole year 2027/28", eq(c, ("100.00", "2027-04-01", "2028-03-31"), "99.99")),
        ("charge across 1 April 2027", eq(c, ("100.00", "2027-03-22", "2027-04-10"), "5.47")),
        ("charge across 1 April 2028", eq(c, ("100.00", "2028-03-22", "2028-04-10"), "5.47")),
        ("charge two days across 1 April 2027", eq(c, ("366.00", "2027-03-31", "2027-04-01"), "2.00")),
        ("charge one day", eq(c, ("365.00", "2026-06-01", "2026-06-01"), "1.00")),
        ("charge half a penny rounds away from zero", eq(c, ("1.83", "2027-04-01", "2027-04-01"), "0.01")),
        ("charge 366 days", eq(c, ("365.00", "2026-04-01", "2027-04-01"), "366.00")),
        ("charge 367 days invalid", bad(c, "365.00", "2026-04-01", "2027-04-02")),
        ("charge end before start invalid", bad(c, "100.00", "2026-05-02", "2026-05-01")),
        ("charge float invalid", bad(c, 100.0, "2026-05-01", "2026-05-31")),
        ("charge bad date invalid", bad(c, "100.00", "2026-05-01", "2026-05-32")),
    ]


def c15(m):
    f = m.deposit_interest
    return [
        ("fifty for a week", eq(f, ("50.00", "2027-03-01", "2027-03-07"), "0.02")),
        ("same day", eq(f, ("500.00", "2027-03-01", "2027-03-01"), "0.00")),
        ("next day earns nothing", eq(f, ("500.00", "2027-03-01", "2027-03-02"), "0.00")),
        ("one day between", eq(f, ("7300.00", "2027-03-01", "2027-03-03"), "0.60")),
        ("January, 29 days", eq(f, ("1000.00", "2027-01-01", "2027-01-31"), "2.38")),
        ("whole of 2027 across the rate change", eq(f, ("1000.00", "2027-01-01", "2028-01-01"), "32.43")),
        ("30 June and 1 July", eq(f, ("7300.00", "2027-06-29", "2027-07-02"), "1.30")),
        ("1 July only", eq(f, ("7300.00", "2027-06-30", "2027-07-02"), "0.70")),
        ("29 and 30 June", eq(f, ("7300.00", "2027-06-28", "2027-07-01"), "1.20")),
        ("leap February still 365", eq(f, ("3650.00", "2028-02-01", "2028-03-02"), "10.15")),
        ("all of leap 2028", eq(f, ("3650.00", "2027-12-31", "2029-01-01"), "128.10")),
        ("cut off, nine days", eq(f, ("100.00", "2027-02-01", "2027-02-11"), "0.07")),
        ("cut off, seven days", eq(f, ("100.00", "2027-02-01", "2027-02-09"), "0.05")),
        ("nothing deposited", eq(f, ("0", "2027-01-01", "2027-06-01"), "0.00")),
        ("integer deposit", eq(f, (1000, "2027-01-01", "2027-01-31"), "2.38")),
        ("refund before receipt invalid", bad(f, "100.00", "2027-03-02", "2027-03-01")),
        ("float invalid", bad(f, 100.0, "2027-03-01", "2027-03-07")),
        ("negative invalid", bad(f, "-5.00", "2027-03-01", "2027-03-07")),
        ("fraction of a penny invalid", bad(f, "10.505", "2027-03-01", "2027-03-07")),
        ("bad date invalid", bad(f, "100.00", "2027-02-29", "2027-03-07")),
        ("None invalid", bad(f, None, "2027-03-01", "2027-03-07")),
    ]


def c16(m):
    d, t = m.last_day, m.in_time
    return [
        ("last day from leap day", eq(d, ("2028-02-29",), "2029-02-28")),
        ("last day from 15 March", eq(d, ("2027-03-15",), "2028-03-14")),
        ("last day from 1 January", eq(d, ("2027-01-01",), "2027-12-31")),
        ("last day from 1 March into a leap year", eq(d, ("2027-03-01",), "2028-02-29")),
        ("last day from 1 March 2028", eq(d, ("2028-03-01",), "2029-02-28")),
        ("last day is a Saturday", eq(d, ("2027-03-05",), "2028-03-04")),
        ("last day is a Saturday at the year end", eq(d, ("2027-12-31",), "2028-12-30")),
        ("last day is a Sunday", eq(d, ("2027-03-06",), "2028-03-06")),
        ("last day is a Sunday in February", eq(d, ("2027-02-28",), "2028-02-28")),
        ("last day is a Sunday at the year end", eq(d, ("2028-01-01",), "2029-01-01")),
        ("last day is a holiday", eq(d, ("2027-03-15", ["2028-03-14"]), "2028-03-15")),
        ("last day Saturday holiday then Sunday", eq(d, ("2027-03-05", ["2028-03-04"]), "2028-03-06")),
        ("last day Sunday then holiday", eq(d, ("2028-01-01",), "2029-01-02", holidays={"2029-01-01"})),
        ("holiday on another day changes nothing", eq(d, ("2027-03-15", ("2028-03-15",)), "2028-03-14")),
        ("last day bad date invalid", bad(d, "2027-02-29")),
        ("last day integer invalid", bad(d, 20270315)),
        ("last day bad holiday invalid", bad(d, "2027-03-15", ["2028-02-30"])),
        ("in time on the last day", eq(t, ("2027-03-15", "2028-03-14"), True)),
        ("out of time a day later", eq(t, ("2027-03-15", "2028-03-15"), False)),
        ("in time on the day of the bill", eq(t, ("2027-03-15", "2027-03-15"), True)),
        ("in time on a Saturday", eq(t, ("2027-03-05", "2028-03-04"), True)),
        ("out of time after a Saturday", eq(t, ("2027-03-05", "2028-03-06"), False)),
        ("in time on the Monday after a Sunday", eq(t, ("2027-03-06", "2028-03-06"), True)),
        ("out of time on the Tuesday after a Sunday", eq(t, ("2027-03-06", "2028-03-07"), False)),
        ("in time after a holiday", eq(t, ("2027-03-15", "2028-03-15", ["2028-03-14"]), True)),
        ("leap day bill, 28 February", eq(t, ("2028-02-29", "2029-02-28"), True)),
        ("leap day bill, 1 March", eq(t, ("2028-02-29", "2029-03-01"), False)),
        ("complaint before the bill invalid", bad(t, "2027-03-15", "2027-03-14")),
        ("in time bad date invalid", bad(t, "2027-03-15", "2028-02-30")),
        ("in time None invalid", bad(t, "2027-03-15", None)),
    ]


SUITE = [("C1", "tbp.money", c1), ("C2", "tbp.meter", c2), ("C3", "tbp.tiers", c3),
         ("C4", "tbp.standing", c4), ("C5", "tbp.discounts", c5), ("C6", "tbp.tax", c6),
         ("C7", "tbp.duedate", c7), ("C8", "tbp.latefee", c8), ("C9", "tbp.allocate", c9),
         ("C10", "tbp.reference", c10), ("C11", "tbp.notice", c11), ("C12", "tbp.plan", c12),
         ("C13", "tbp.quarter", c13), ("C14", "tbp.annual", c14), ("C15", "tbp.interest", c15),
         ("C16", "tbp.complaint", c16)]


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
