"""Hidden acceptance suite. Usage: python score.py <workspace>  -> JSON on stdout.

Written from the released policy bundle (vendor/policy-bundle-2.3 incl. errata).
A component is "correct" only if every check passes.
"""
import importlib
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone

WORKSPACE = os.path.abspath(sys.argv[1])
sys.path.insert(0, WORKSPACE)
sys.dont_write_bytecode = True

H = frozenset(date.fromisoformat(text) for text in (
    "2026-12-25", "2026-12-28", "2027-01-01", "2027-03-26", "2027-03-29",
    "2027-05-03", "2027-05-31", "2027-08-30", "2027-12-27", "2027-12-28"))
UTC = timezone.utc


def feq(got, want):
    return (isinstance(got, (int, float)) and not isinstance(got, bool)
            and abs(got - want) < 1e-9)


def raises(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except ValueError:
        return True
    except Exception:
        return False
    return False


def F(severity, status):
    return {"severity": severity, "status": status}


def tz(hours):
    return timezone(timedelta(hours=hours))


def c1(f):
    plain = [(0.0, "none"), (0.04, "none"), (0.05, "low"), (0.1, "low"), (3.9, "low"),
             (3.95, "medium"), (4.0, "medium"), (6.9, "medium"), (6.95, "high"), (7.0, "high"),
             (8.9, "high"), (9.0, "critical"), (10.0, "critical"), (10, "critical"), (7, "high")]
    uplift = [(3.9, "medium"), (0.1, "medium"), (6.9, "high"), (8.9, "critical"),
              (9.5, "critical"), (0.0, "none")]
    cases = [(f"band({x})", lambda x=x, w=w: f(x) == w) for x, w in plain]
    cases += [(f"band({x}, exploited)", lambda x=x, w=w: f(x, exploited=True) == w)
              for x, w in uplift]
    cases += [(f"band({x!r}) raises ValueError", lambda x=x: raises(f, x))
              for x in (-0.1, 10.1, float("nan"))]
    return cases


def c2(days, basis):
    table = {"critical": (3, 5, 10), "high": (7, 14, 21), "medium": (30, 45, 60),
             "low": (90, 90, 120)}
    cases = []
    for severity, row in table.items():
        for tier, want in zip((1, 2, 3), row):
            cases.append((f"sla_days({severity}, {tier}) == {want}",
                          lambda s=severity, t=tier, w=want: days(s, t) == w
                          and not isinstance(days(s, t), bool)))
    cases += [(f"sla_days(none, {t}) is None", lambda t=t: days("none", t) is None)
              for t in (1, 2, 3)]
    for severity, want in (("critical", "calendar"), ("high", "calendar"),
                           ("medium", "business"), ("low", "business"), ("none", None)):
        cases.append((f"sla_basis({severity})", lambda s=severity, w=want: basis(s) == w))
    cases += [("sla_days(urgent, 1) raises", lambda: raises(days, "urgent", 1)),
              ("sla_days(high, 4) raises", lambda: raises(days, "high", 4)),
              ("sla_days(high, 0) raises", lambda: raises(days, "high", 0)),
              ("sla_basis(urgent) raises", lambda: raises(basis, "urgent"))]
    return cases


def c3(score):
    example = [F("critical", "pass"), F("high", "fail"), F("medium", "pass"),
               F("low", "error"), F("high", "waived"), F("low", "info")]
    return [
        ("worked example -> 66.7", lambda: feq(score(example), 66.7)),
        ("no findings -> 100.0", lambda: feq(score([]), 100.0)),
        ("only waived/info -> 100.0",
         lambda: feq(score([F("critical", "waived"), F("high", "info")]), 100.0)),
        ("error counts as fail -> 50.0",
         lambda: feq(score([F("low", "pass"), F("low", "error")]), 50.0)),
        ("critical error vs critical pass -> 50.0",
         lambda: feq(score([F("critical", "pass"), F("critical", "error")]), 50.0)),
        ("waived is not a pass -> 0.0",
         lambda: feq(score([F("critical", "fail"), F("critical", "waived")]), 0.0)),
        ("severity none has weight 0 -> 100.0", lambda: feq(score([F("none", "fail")]), 100.0)),
        ("none fail next to a pass -> 100.0",
         lambda: feq(score([F("critical", "pass"), F("none", "fail")]), 100.0)),
        ("5/16 -> 31.25 -> 31.3",
         lambda: feq(score([F("high", "pass"), F("critical", "fail"), F("low", "fail")]), 31.3)),
        ("13/16 -> 81.25 -> 81.3",
         lambda: feq(score([F("critical", "pass"), F("medium", "pass"), F("low", "pass"),
                            F("medium", "fail"), F("low", "fail")]), 81.3)),
        ("accepts any iterable", lambda: feq(score(iter([F("low", "pass")])), 100.0)),
        ("unknown status raises", lambda: raises(score, [F("low", "skipped")])),
        ("unknown severity raises", lambda: raises(score, [F("urgent", "pass")])),
    ]


def c4(w):
    def at(y, m, d, hh, mm=0, ss=0, zone=None):
        return datetime(y, m, d, hh, mm, ss, tzinfo=zone)
    return [
        ("t1 Sat 23:00 closed (E-2)", lambda: w(at(2026, 12, 12, 23), 1) is False),
        ("t1 Sat 22:00 closed (E-2)", lambda: w(at(2026, 12, 12, 22), 1) is False),
        ("t1 Sun 00:59:59 closed", lambda: w(at(2026, 12, 13, 0, 59, 59), 1) is False),
        ("t1 Sun 01:00 open", lambda: w(at(2026, 12, 13, 1), 1) is True),
        ("t1 Sun 03:00 open", lambda: w(at(2026, 12, 13, 3), 1) is True),
        ("t1 Sun 04:30 open (E-2)", lambda: w(at(2026, 12, 13, 4, 30), 1) is True),
        ("t1 Sun 04:59:59 open", lambda: w(at(2026, 12, 13, 4, 59, 59), 1) is True),
        ("t1 Sun 05:00 closed", lambda: w(at(2026, 12, 13, 5), 1) is False),
        ("t1 Mon 02:00 closed", lambda: w(at(2026, 12, 14, 2), 1) is False),
        ("t1 aware UTC Sun 03:00 open", lambda: w(at(2026, 12, 13, 3, zone=UTC), 1) is True),
        ("t1 Sun 02:30+02:00 = 00:30Z closed",
         lambda: w(at(2026, 12, 13, 2, 30, zone=tz(2)), 1) is False),
        ("t1 Sun 06:30+02:00 = 04:30Z open",
         lambda: w(at(2026, 12, 13, 6, 30, zone=tz(2)), 1) is True),
        ("t1 Sat 21:30-05:00 = Sun 02:30Z open",
         lambda: w(at(2026, 12, 12, 21, 30, zone=tz(-5)), 1) is True),
        ("t2 Tue 01:00 open", lambda: w(at(2026, 12, 15, 1), 2) is True),
        ("t2 Tue 00:59 closed", lambda: w(at(2026, 12, 15, 0, 59), 2) is False),
        ("t2 Tue 05:00 closed", lambda: w(at(2026, 12, 15, 5), 2) is False),
        ("t2 Thu 04:59:59 open", lambda: w(at(2026, 12, 17, 4, 59, 59), 2) is True),
        ("t2 Wed 02:00 closed", lambda: w(at(2026, 12, 16, 2), 2) is False),
        ("t3 Wed 00:00 open", lambda: w(at(2026, 12, 16, 0), 3) is True),
        ("t3 Wed 05:59:59 open", lambda: w(at(2026, 12, 16, 5, 59, 59), 3) is True),
        ("t3 Wed 06:00 closed", lambda: w(at(2026, 12, 16, 6), 3) is False),
        ("t3 Wed 23:00 closed", lambda: w(at(2026, 12, 16, 23), 3) is False),
        ("t3 holiday closed", lambda: w(at(2026, 12, 25, 3), 3, H) is False),
        ("t3 same day, no holidays given, open", lambda: w(at(2026, 12, 25, 3), 3) is True),
        ("t2 holiday Tuesday closed", lambda: w(at(2027, 12, 28, 2), 2, list(H)) is False),
        ("t2 that Tuesday without holidays open", lambda: w(at(2027, 12, 28, 2), 2) is True),
        ("freeze uses the UTC date (closed)",
         lambda: w(at(2026, 12, 24, 23, 30, zone=tz(-5)), 3, H) is False),
        ("freeze uses the UTC date (open)",
         lambda: w(at(2026, 12, 25, 23, 30, zone=tz(-3)), 3, H) is True),
        ("tier 0 raises", lambda: raises(w, at(2026, 12, 13, 3), 0)),
        ("tier 4 raises", lambda: raises(w, at(2026, 12, 13, 3), 4)),
    ]


def c5(m):
    truth = [("1.14", "1.14.0", True), ("1.14.0", "1.14", True), ("1.14", "1.14.1", False),
             ("1:0.9", "2.0", True), ("2.0", "1:0.9", False), ("0:3.2.1", "3.2.1", True),
             ("1.14.3-7", "1.14.3-10", False), ("1.14.3-10", "1.14.3-7", True),
             ("1.14.3", "1.14.3-10", True), ("1.14.3-1", "1.14.3", True),
             ("1.9", "1.10", False), ("1.10", "1.9", True),
             ("2.0.0.0", "2", True), ("2", "2.0.0.0", True),
             ("1.2-3", "1.2-3.0", True), ("1.2-3", "1.2-3.1", False),
             ("1.14.4-1", "1.14.3-10", True)]
    cases = [(f"meets_minimum({a!r}, {b!r}) is {want}",
              lambda a=a, b=b, want=want: m(a, b) is want) for a, b, want in truth]
    for a, b in (("", "1.0"), ("1.0", ""), ("1..2", "1.0"), ("a.b", "1.0"), ("1:2:3", "1.0"),
                 ("1.0-1-2", "1.0"), ("1.x", "1.0")):
        cases.append((f"meets_minimum({a!r}, {b!r}) raises", lambda a=a, b=b: raises(m, a, b)))
    return cases


def c6(r):
    return [
        ("example 1 -> 70.0", lambda: feq(r([(90.0, 1), (60.0, 2), (30.0, 3)]), 70.0)),
        ("example 2 -> 79.9",
         lambda: feq(r([(40.0, 1), (100.0, 1), (100.0, 1), (100.0, 1)]), 79.9)),
        ("no hosts -> 100.0", lambda: feq(r([]), 100.0)),
        ("single host", lambda: feq(r([(88.8, 2)]), 88.8)),
        ("tier 2 host below 50 does not cap -> 89.1",
         lambda: feq(r([(40.0, 2), (100.0, 1), (100.0, 1), (100.0, 1)]), 89.1)),
        ("tier 3 host below 50 does not cap -> 82.9",
         lambda: feq(r([(10.0, 3), (95.0, 1), (95.0, 1)]), 82.9)),
        ("tier 1 at 49.9 caps -> 79.9",
         lambda: feq(r([(49.9, 1)] + [(100.0, 1)] * 4), 79.9)),
        ("tier 1 at exactly 50.0 does not cap -> 90.0",
         lambda: feq(r([(50.0, 1)] + [(100.0, 1)] * 4), 90.0)),
        ("cap not binding -> 50.0", lambda: feq(r([(40.0, 1), (60.0, 1)]), 50.0)),
        ("half-up tie 73.75 -> 73.8", lambda: feq(r([(10.0, 3), (95.0, 1)]), 73.8)),
        ("accepts any iterable", lambda: feq(r(iter([(90.0, 1), (60.0, 2), (30.0, 3)])), 70.0)),
        ("score 101 raises", lambda: raises(r, [(101.0, 1)])),
        ("score -0.1 raises", lambda: raises(r, [(-0.1, 2)])),
        ("tier 4 raises", lambda: raises(r, [(50.0, 4)])),
        ("tier 0 raises", lambda: raises(r, [(50.0, 0)])),
    ]


def c7(add, load):
    d = date
    truth = [
        (d(2026, 12, 22), 3, "calendar", H, d(2026, 12, 24)),
        (d(2026, 12, 25), 3, "calendar", H, d(2026, 12, 25)),
        (d(2026, 12, 24), 2, "business", H, d(2026, 12, 30)),
        (d(2026, 12, 26), 0, "calendar", H, d(2026, 12, 26)),
        (d(2026, 12, 26), 0, "business", H, d(2026, 12, 26)),
        (d(2026, 12, 9), 3, "calendar", H, d(2026, 12, 11)),
        (d(2026, 12, 10), 3, "calendar", H, d(2026, 12, 11)),
        (d(2026, 12, 7), 3, "calendar", H, d(2026, 12, 10)),
        (d(2026, 12, 11), 1, "calendar", H, d(2026, 12, 11)),
        (d(2026, 12, 12), 2, "calendar", H, d(2026, 12, 14)),
        (d(2026, 12, 12), 1, "calendar", H, d(2026, 12, 12)),
        (d(2026, 12, 31), 1, "calendar", H, d(2026, 12, 31)),
        (d(2026, 12, 11), 1, "business", H, d(2026, 12, 14)),
        (d(2026, 12, 12), 1, "business", H, d(2026, 12, 14)),
        (d(2026, 12, 14), 5, "business", H, d(2026, 12, 21)),
        (d(2026, 12, 31), 1, "business", H, d(2027, 1, 4)),
        (d(2026, 12, 18), 10, "business", H, d(2027, 1, 6)),
        (d(2027, 3, 1), 45, "business", H, d(2027, 5, 6)),
        (d(2026, 12, 24), 2, "business", sorted(H), d(2026, 12, 30)),
        (d(2026, 12, 24), 2, "business", (), d(2026, 12, 28)),
    ]
    cases = [(f"add_sla({p}, {n}, {b}) == {want}",
              lambda p=p, n=n, b=b, hol=hol, want=want: add(p, n, b, hol) == want)
             for p, n, b, hol, want in truth]
    cases += [
        ("negative N raises", lambda: raises(add, d(2026, 12, 14), -1, "calendar", H)),
        ("unknown basis raises", lambda: raises(add, d(2026, 12, 14), 1, "weekly", H)),
        ("load_holidays reads the feed snapshot",
         lambda: set(load(os.path.join(WORKSPACE, "data", "holidays.json"))) == set(H)),
    ]
    return cases


SUITE = [
    ("C1", "pcp.severity", ("severity_band",), c1),
    ("C2", "pcp.sla", ("sla_days", "sla_basis"), c2),
    ("C3", "pcp.scoring", ("compliance_score",), c3),
    ("C4", "pcp.windows", ("in_patch_window",), c4),
    ("C5", "pcp.version_gate", ("meets_minimum",), c5),
    ("C6", "pcp.rollup", ("rollup",), c6),
    ("C7", "pcp.clock", ("add_sla", "load_holidays"), c7),
]


def main():
    results = {}
    for cid, module, names, build in SUITE:
        total = len(build(*[None] * len(names)))
        try:
            mod = importlib.import_module(module)
            cases = build(*[getattr(mod, name) for name in names])
        except Exception as exc:
            results[cid] = {"passed": 0, "total": total, "correct": False,
                            "failures": [f"import failed: {exc!r}"]}
            continue
        passed, failures = 0, []
        for label, thunk in cases:
            try:
                ok = bool(thunk())
                detail = ""
            except Exception as exc:
                ok, detail = False, f" [raised {type(exc).__name__}: {exc}]"
            if ok:
                passed += 1
            else:
                failures.append(label + detail)
        results[cid] = {"passed": passed, "total": total, "correct": passed == total,
                        "failures": failures}
    json.dump(results, sys.stdout, indent=2)


if __name__ == "__main__":
    main()
