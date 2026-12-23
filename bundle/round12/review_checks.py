"""Checks made on 22 Dec 2026 after an outside review of the report. Plain Python, no model calls.

Reads runs/v18/results.json and the frozen verdict rule (verdict.py, unchanged) and writes
runs/v18/review-checks.json. Nothing here re-scores a run or changes a verdict.

Usage: python -B experiment/v18/review_checks.py [results.json] [out.json]
"""
import collections, importlib.util, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
RESULTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "runs" / "v18" / "results.json"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "runs" / "v18" / "review-checks.json"

spec = importlib.util.spec_from_file_location("verdict_rule", HERE / "verdict.py")
rule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rule)

pairs = json.loads(RESULTS.read_text(encoding="utf-8"))["pairs"]
counting = [p for p in pairs if str(p["task"]) in ("2", "3")]
outside = [p for p in pairs if str(p["task"]) == "outside"]
ARMS = {"full": "full system", "plain": "reduced system"}   # the records call the reduced system "plain"


def made_up(k2, k3):
    """Reduced system ships one faulty part in k2 pairs of task 2 and k3 pairs of task 3; full system none; delivery equal."""
    out = []
    for task, k in (("2", k2), ("3", k3)):
        for i in range(5):
            out.append({"task": task, "pair": i + 1,
                        "full": {"faulty_shipped": 0, "correct_delivered": 13},
                        "plain": {"faulty_shipped": 1 if i < k else 0, "correct_delivered": 13}})
    return out


sensitivity = []
for k2, k3 in ((0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1), (4, 0), (3, 2), (3, 3), (5, 0)):
    v = rule.verdict(made_up(k2, k3))
    f = v["faulty_shipped"]
    sensitivity.append({"pairs_with_a_faulty_part_shipped_by_the_reduced_system": {"task_2": k2, "task_3": k3, "of_10": k2 + k3},
                        "verdict_of_the_frozen_rule": v["verdict"],
                        "mean_difference_full_minus_reduced": f["mean_difference_full_minus_plain"],
                        "interval_90": f["interval_90"], "p_full_ships_fewer": f["p_full_ships_fewer"]})

dC = {t: [p["full"]["correct_delivered"] - p["plain"]["correct_delivered"] for p in counting if str(p["task"]) == t] for t in ("2", "3")}
p_low, p_high = rule.sign_flip(dC)

num = lambda s: int(re.sub(r"\D", "", s))
built_faulty = collections.Counter()
per_arm = {a: collections.Counter() for a in ARMS}
broke = {a: [] for a in ARMS}
for p in counting:
    correct = set(p["built"]["correct"])
    parts = set(p["full"]["shipped"]) | set(p["full"]["held"])
    faulty = sorted(parts - correct, key=num)
    for k in faulty:
        built_faulty[f"task {p['task']} {k}"] += 1
    for a in ARMS:
        r = p[a]
        per_arm[a]["faulty in the built code, repaired and shipped correct"] += sum(k in r["shipped"] for k in faulty)
        per_arm[a]["faulty in the built code, held"] += sum(k in r["held"] for k in faulty)
        per_arm[a]["correct parts held"] += len(r["which_correct_held"])
        per_arm[a]["faulty parts shipped"] += r["faulty_shipped"]
        b = [k for k in r["held"] if k in correct and k not in r["which_correct_held"]]
        per_arm[a]["correct in the built code, faulty after the system's own repair, held"] += len(b)
        broke[a] += [f"{p['name']} {k}" for k in b]

by_part = {ARMS[a]: dict(sorted(collections.Counter(k for p in outside for k in p[a]["which_faulty_shipped"]).items())) for a in ARMS}

result = {
    "what": "Checks made after an outside review (22 Dec 2026). No run re-scored, no verdict changed.",
    "frozen_rule_on_made_up_outcomes": {
        "how": "verdict.py as frozen, given made-up pairs in which the reduced system ships one faulty part in some pairs and the full system none",
        "rows": sensitivity,
        "reading": "a faulty part shipped by the reduced system in up to 3 of the 10 pairs (2+1 or 3+0), or in 4 pairs of one task, still returns 'As good as each other'"},
    "no_differing_pair_in_10": {"largest_true_rate_still_compatible_one_sided_95": round(1 - 0.05 ** 0.1, 3)},
    "correct_delivered_full_minus_reduced": {
        "per_pair": {f"task {t}": d for t, d in dC.items()},
        "estimate": round(rule.estimate(dC), 3),
        "exact_one_sided_p_full_delivers_fewer": round(p_low, 4),
        "pairs_full_lower": sum(x < 0 for d in dC.values() for x in d),
        "pairs_full_higher": sum(x > 0 for d in dC.values() for x in d)},
    "counting_tasks_what_each_system_did": {
        "faulty_parts_in_the_built_code": {"total": sum(built_faulty.values()), "by_task_and_part": dict(sorted(built_faulty.items()))},
        **{ARMS[a]: dict(per_arm[a]) for a in ARMS},
        "built_correct_parts_left_faulty_by_a_repair": {ARMS[a]: broke[a] for a in ARMS}},
    "real_library_faulty_parts_shipped_by_part": {
        **by_part,
        "per_pair": {p["name"]: {ARMS[a]: p[a]["which_faulty_shipped"] for a in ARMS} for p in outside},
        "what_the_documents_in_force_state": {
            "K1 (two undone fixes: inversion kept on transposing; slash chord bass under another name)": "not stated in so many words; follows from README examples (plan revision 11)",
            "K2 (a repeated pitch is ignored)": "stated: releases/pychord-1.4.3/api-analyzer.md line 9",
            "K3 (an invalid interval raises ValueError)": "stated: releases/pychord-1.4.3/api-quality.md line 46; which intervals are invalid is not listed"}},
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(result, ensure_ascii=False, indent=1))
