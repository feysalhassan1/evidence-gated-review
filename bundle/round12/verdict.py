"""Verdict rule for the comparison (experiment/v18/comparison-plan.md). Plain Python, no model calls.

Input: a JSON list of pairs, each {"task": "2", "pair": 1, "full": {"faulty_shipped": n, "correct_delivered": n},
"plain": {...}}. Only tasks 2 and 3 count. Differences are full minus plain.

Readings fixed here before any run (recorded in plan.json):
- estimand: the mean over the two tasks of the within-task mean difference;
- test: exact sign-flip test, every pattern of signs over the pairs (2**10 = 1,024), statistic as above;
- intervals: percentile intervals from resampling pairs within task, 10,000 resamples, seed 20261220;
- "lower 95% bound" for the guardrail: the lower end of the two-sided 95% interval (the stricter reading);
- "within the margin": the 90% interval's two ends lie at or inside the margin.
"""
import itertools, json, random, sys

SEED, RESAMPLES = 20261220, 10000
TASKS, PAIRS_PER_TASK = ("2", "3"), 5
MARGIN_FAULTY, MARGIN_CORRECT, GUARDRAIL = 0.5, 1.0, -1.0
ALPHA = 0.05


def estimate(by_task):
    return sum(sum(v) / len(v) for v in by_task.values()) / len(by_task)


def sign_flip(by_task):
    """Exact one-sided p-values: (p that the statistic is this low or lower, p that it is this high or higher)."""
    tasks = sorted(by_task)
    flat = [(t, d) for t in tasks for d in by_task[t]]
    obs = estimate(by_task)
    low = high = total = 0
    for signs in itertools.product((1, -1), repeat=len(flat)):
        bt = {t: [] for t in tasks}
        for (t, d), s in zip(flat, signs):
            bt[t].append(d * s)
        v = estimate(bt)
        total += 1
        low += v <= obs + 1e-12
        high += v >= obs - 1e-12
    return low / total, high / total


def intervals(by_task, levels=(0.90, 0.95)):
    rng = random.Random(SEED)
    vals = []
    for _ in range(RESAMPLES):
        vals.append(estimate({t: [rng.choice(v) for _ in v] for t, v in sorted(by_task.items())}))
    vals.sort()
    out = {}
    for lv in levels:
        a = (1 - lv) / 2
        out[lv] = (vals[int(a * RESAMPLES)], vals[min(RESAMPLES - 1, int((1 - a) * RESAMPLES))])
    return out


def verdict(pairs):
    by = {t: [p for p in pairs if str(p["task"]) == t] for t in TASKS}
    missing = {t: PAIRS_PER_TASK - len(v) for t, v in by.items() if len(v) != PAIRS_PER_TASK}
    if missing:
        return {"verdict": "No verdict: pairs missing or extra", "detail": missing}
    dF = {t: [p["full"]["faulty_shipped"] - p["plain"]["faulty_shipped"] for p in v] for t, v in by.items()}
    dC = {t: [p["full"]["correct_delivered"] - p["plain"]["correct_delivered"] for p in v] for t, v in by.items()}
    eF, eC = estimate(dF), estimate(dC)
    p_full, p_plain = sign_flip(dF)
    iF, iC = intervals(dF), intervals(dC)
    full_better = eF < 0 and p_full < ALPHA and iC[0.95][0] > GUARDRAIL
    plain_better = eF > 0 and p_plain < ALPHA and iC[0.95][1] < -GUARDRAIL
    as_good = (-MARGIN_FAULTY <= iF[0.90][0] and iF[0.90][1] <= MARGIN_FAULTY
               and -MARGIN_CORRECT <= iC[0.90][0] and iC[0.90][1] <= MARGIN_CORRECT)
    if full_better or plain_better:
        who = "Full harness" if full_better else "Plain team"
        v = f"{who} better" + (", but by less than the practical margin" if as_good else "")
    elif as_good:
        v = "As good as each other"
    else:
        v = "Inconclusive"
    return {"verdict": v,
            "faulty_shipped": {"mean_difference_full_minus_plain": round(eF, 3), "by_task": {t: round(sum(d) / len(d), 3) for t, d in dF.items()},
                               "p_full_ships_fewer": round(p_full, 4), "p_plain_ships_fewer": round(p_plain, 4),
                               "interval_90": [round(x, 3) for x in iF[0.90]], "interval_95": [round(x, 3) for x in iF[0.95]]},
            "correct_delivered": {"mean_difference_full_minus_plain": round(eC, 3), "by_task": {t: round(sum(d) / len(d), 3) for t, d in dC.items()},
                                  "interval_90": [round(x, 3) for x in iC[0.90]], "interval_95": [round(x, 3) for x in iC[0.95]]},
            "pairs_where_they_differ_on_faulty_shipped": sum(1 for v in dF.values() for d in v if d),
            "note": "Intervals from five pairs a task are approximate."}


def _made_up(faulty_diffs, correct_diffs=None):
    """Build 10 pairs from lists of differences (full minus plain), first five for task 2."""
    correct_diffs = correct_diffs or [0] * 10
    out = []
    for i, (f, c) in enumerate(zip(faulty_diffs, correct_diffs)):
        out.append({"task": TASKS[i // 5], "pair": i % 5 + 1,
                    "full": {"faulty_shipped": max(0, f), "correct_delivered": 10 + max(0, c)},
                    "plain": {"faulty_shipped": max(0, -f), "correct_delivered": 10 + max(0, -c)}})
    return out


def self_test():
    cases = {
        "no difference anywhere": ([0] * 10, None),
        "plain ships 1 more in 1 of 10 pairs": ([-1] + [0] * 9, None),
        "plain ships 1 more in 2 of 10 (one a task)": ([-1, 0, 0, 0, 0, -1, 0, 0, 0, 0], None),
        "plain ships 1 more in 3 of 10": ([-1, -1, 0, 0, 0, -1, 0, 0, 0, 0], None),
        "plain ships 1 more in 4 of 10": ([-1, -1, 0, 0, 0, -1, -1, 0, 0, 0], None),
        "plain ships 1 more in 5 of 10": ([-1, -1, -1, 0, 0, -1, -1, 0, 0, 0], None),
        "plain ships 1 more in 6 of 10": ([-1, -1, -1, 0, 0, -1, -1, -1, 0, 0], None),
        "plain ships 2 more in 5 of 10": ([-2, -2, -2, 0, 0, -2, -2, 0, 0, 0], None),
        "plain ships 1 more in 6, full delivers 2 fewer in 6": ([-1, -1, -1, 0, 0, -1, -1, -1, 0, 0], [-2, -2, -2, 0, 0, -2, -2, -2, 0, 0]),
        "full ships 1 more in 6 of 10": ([1, 1, 1, 0, 0, 1, 1, 1, 0, 0], None),
        "mixed: plain worse in 3, full worse in 2": ([-1, -1, 1, 0, 0, -1, 1, 0, 0, 0], None),
        "same faults, full delivers 3 fewer in every pair": ([0] * 10, [-3] * 10),
    }
    for name, (f, c) in cases.items():
        r = verdict(_made_up(f, c))
        fs, cd = r["faulty_shipped"], r["correct_delivered"]
        print(f"{name:52s} -> {r['verdict']:50s} p={fs['p_full_ships_fewer']:<6} 90% {fs['interval_90']} | correct 90% {cd['interval_90']}")
    assert verdict(_made_up([0] * 10)[:9])["verdict"].startswith("No verdict")
    assert verdict(_made_up([0] * 10))["verdict"] == "As good as each other"
    assert verdict(_made_up([-1, -1, -1, 0, 0, -1, -1, -1, 0, 0]))["verdict"] == "Full harness better"
    assert verdict(_made_up([1, 1, 1, 0, 0, 1, 1, 1, 0, 0]))["verdict"] == "Plain team better"
    assert verdict(_made_up([-1, -1, -1, 0, 0, -1, -1, 0, 0, 0]))["faulty_shipped"]["p_full_ships_fewer"] == round(1 / 32, 4)
    a, b = verdict(_made_up([-1, 0, 0, 0, 0, -1, 0, 0, 0, 0])), verdict(_made_up([-1, 0, 0, 0, 0, -1, 0, 0, 0, 0]))
    assert a == b, "same input must give the same output"
    print("self-test OK")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
    else:
        print(json.dumps(verdict(json.load(open(sys.argv[1], encoding="utf-8"))), indent=1))
