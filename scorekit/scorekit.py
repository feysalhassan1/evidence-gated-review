"""scorekit: score a checking pipeline's release decisions in four boxes, and compare two set-ups
with a verdict rule that is written down and fingerprinted before any run.

Standard library only. No model calls, no network.

    python scorekit.py score  RUN.json               four-box counts for one run
    python scorekit.py freeze PLAN.json              fingerprint the plan before any run
    python scorekit.py verdict PLAN.json PAIRS.json  apply the frozen plan to paired results

This kit scores and compares. It does not check code, and it does not make software safe.
"""
from __future__ import annotations

import datetime
import hashlib
import itertools
import json
import random
import sys
from pathlib import Path

BOXES = ("shipped_correct", "shipped_faulty", "held_faulty", "held_correct")
TOL = 1e-12


# ---------------------------------------------------------------- four boxes

def part_is_faulty(check_results) -> bool:
    """A part is faulty if it fails at least one of its hidden checks (True means the check passed)."""
    results = list(check_results)
    if not results:
        raise ValueError("a part needs at least one hidden check")
    if not all(isinstance(r, bool) for r in results):
        raise ValueError("check results must be true or false")
    return not all(results)


def four_box(parts) -> dict:
    """Count parts into the four boxes.

    parts: iterable of {"part": id, "decision": "ship" or "hold", "faulty": true/false}.
    Held work is never counted as delivered: "delivered" is shipped and correct only.
    """
    counts = dict.fromkeys(BOXES, 0)
    seen = set()
    for p in parts:
        pid = p["part"]
        if pid in seen:
            raise ValueError(f"part {pid!r} appears twice")
        seen.add(pid)
        decision = p["decision"]
        if decision not in ("ship", "hold"):
            raise ValueError(f"part {pid!r}: decision must be 'ship' or 'hold', not {decision!r}")
        box = ("shipped_" if decision == "ship" else "held_") + ("faulty" if p["faulty"] else "correct")
        counts[box] += 1
    counts["parts"] = len(seen)
    counts["delivered"] = counts["shipped_correct"]
    counts["escapes"] = counts["shipped_faulty"]
    return counts


def score_run(run: dict) -> dict:
    """run: {"decisions": {part: "ship"/"hold"}, "checks": {part: [true, false, ...]}}.

    Every part must have a decision and at least one hidden check.
    """
    decisions, checks = run["decisions"], run["checks"]
    if set(decisions) != set(checks):
        missing = sorted(set(decisions) ^ set(checks))
        raise ValueError(f"parts without both a decision and hidden checks: {missing}")
    return four_box({"part": k, "decision": decisions[k], "faulty": part_is_faulty(checks[k])}
                    for k in sorted(decisions))


# ---------------------------------------------------------------- the plan, fixed in advance

REQUIRED = ("arms", "strata", "pairs_per_stratum", "primary", "guardrail", "alpha",
            "equivalence_level", "guardrail_level", "resamples", "seed")


def load_plan(path) -> dict:
    plan = json.loads(Path(path).read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if k not in plan]
    if missing:
        raise ValueError(f"plan is missing {missing}")
    if len(plan["arms"]) != 2 or plan["arms"][0] == plan["arms"][1]:
        raise ValueError("plan needs two different arm names")
    for key in ("primary", "guardrail"):
        m = plan[key]
        for k in ("measure", "lower_is_better", "margin"):
            if k not in m:
                raise ValueError(f"plan {key} needs {k!r}")
    if "max_loss" not in plan["guardrail"]:
        raise ValueError("plan guardrail needs 'max_loss'")
    return plan


def fingerprint(path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def freeze(plan_path) -> dict:
    """Check the plan and write PLAN.lock.json with its fingerprint. Do this before any run,
    and keep the lock somewhere others can see it (a commit, an email, a public record)."""
    load_plan(plan_path)
    lock_path = Path(str(plan_path) + ".lock.json")
    if lock_path.exists():
        raise FileExistsError(f"{lock_path} already exists; a frozen plan is not frozen again")
    lock = {"plan_sha256": fingerprint(plan_path),
            "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
    lock_path.write_text(json.dumps(lock, indent=1) + "\n", encoding="utf-8")
    return lock


def check_frozen(plan_path) -> dict:
    lock_path = Path(str(plan_path) + ".lock.json")
    if not lock_path.exists():
        raise ValueError("the plan was never frozen: run 'freeze' before any run")
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    if lock["plan_sha256"] != fingerprint(plan_path):
        raise ValueError("the plan has changed since it was frozen; no verdict")
    return lock


# ---------------------------------------------------------------- paired comparison

def _improvements(plan, pairs, measure_key):
    """Per stratum, the per-pair improvement of arm A over arm B on one measure (positive = A better)."""
    a, b = plan["arms"]
    m = plan[measure_key]
    out = {s: [] for s in plan["strata"]}
    for p in pairs:
        diff = p[a][m["measure"]] - p[b][m["measure"]]
        out[str(p["stratum"])].append(-diff if m["lower_is_better"] else diff)
    return out


def estimate(by_stratum) -> float:
    """Mean over strata of the within-stratum mean."""
    return sum(sum(v) / len(v) for v in by_stratum.values()) / len(by_stratum)


def sign_flip(by_stratum, max_exact_pairs=16, resamples=10000, seed=0):
    """One-sided p-values (A better, B better) from flipping the sign of each pair's difference.

    Exact (every pattern) up to max_exact_pairs pairs; above that, a seeded random sample of patterns.
    """
    k = len(by_stratum)
    terms = [(d, 1.0 / (len(v) * k)) for v in by_stratum.values() for d in v]
    obs = sum(d * w for d, w in terms)
    if len(terms) <= max_exact_pairs:
        patterns, exact = itertools.product((1, -1), repeat=len(terms)), True
    else:
        rng = random.Random(seed)
        patterns, exact = ([rng.choice((1, -1)) for _ in terms] for _ in range(resamples)), False
    hi = lo = total = 0
    for signs in patterns:
        v = sum(d * w * s for (d, w), s in zip(terms, signs))
        total += 1
        hi += v >= obs - TOL
        lo += v <= obs + TOL
    return hi / total, lo / total, exact


def interval(by_stratum, level, resamples, seed):
    """Percentile interval of the estimate, resampling pairs within each stratum."""
    rng = random.Random(seed)
    vals = sorted(estimate({s: [rng.choice(v) for _ in v] for s, v in sorted(by_stratum.items())})
                  for _ in range(resamples))
    a = (1 - level) / 2
    return vals[int(a * resamples)], vals[min(resamples - 1, int((1 - a) * resamples))]


def _r(x):
    return round(x, 4) + 0.0


def verdict(plan, pairs) -> dict:
    a, b = plan["arms"]
    counts = {s: 0 for s in plan["strata"]}
    ids = set()
    for p in pairs:
        s = str(p.get("stratum"))
        if s not in counts:
            return {"verdict": "No verdict: a pair names a stratum the plan does not", "stratum": s}
        if (s, p.get("pair")) in ids:
            return {"verdict": "No verdict: a pair appears twice", "pair": [s, p.get("pair")]}
        ids.add((s, p.get("pair")))
        counts[s] += 1
    wrong = {s: n for s, n in counts.items() if n != plan["pairs_per_stratum"]}
    if wrong:
        return {"verdict": "No verdict: pairs missing or extra", "pairs_found": wrong,
                "pairs_expected_per_stratum": plan["pairs_per_stratum"]}

    seed, n = plan["seed"], plan["resamples"]
    prim = _improvements(plan, pairs, "primary")
    guard = _improvements(plan, pairs, "guardrail")
    e_p, e_g = estimate(prim), estimate(guard)
    p_a, p_b, exact = sign_flip(prim, plan.get("max_exact_pairs", 16), n, seed)
    ip_eq = interval(prim, plan["equivalence_level"], n, seed)
    ig_eq = interval(guard, plan["equivalence_level"], n, seed)
    ig_gd = interval(guard, plan["guardrail_level"], n, seed)
    loss = plan["guardrail"]["max_loss"]
    mp, mg = plan["primary"]["margin"], plan["guardrail"]["margin"]

    a_better = e_p > 0 and p_a < plan["alpha"] and ig_gd[0] > -loss
    b_better = e_p < 0 and p_b < plan["alpha"] and ig_gd[1] < loss
    same = -mp <= ip_eq[0] and ip_eq[1] <= mp and -mg <= ig_eq[0] and ig_eq[1] <= mg
    if a_better or b_better:
        text = f"{a if a_better else b} better" + (", but by less than the practical margin" if same else "")
    elif same:
        text = "As good as each other"
    else:
        text = "Inconclusive"
    lvl_e, lvl_g = plan["equivalence_level"], plan["guardrail_level"]
    return {
        "verdict": text,
        "arms": [a, b],
        "sign": f"positive numbers mean {a} did better than {b}",
        "primary": {"measure": plan["primary"]["measure"], "mean_improvement": _r(e_p),
                    f"p_{a}_better": _r(p_a), f"p_{b}_better": _r(p_b), "test_exact": exact,
                    f"interval_{int(lvl_e * 100)}": [_r(x) for x in ip_eq],
                    "pairs_that_differ": sum(1 for v in prim.values() for d in v if d)},
        "guardrail": {"measure": plan["guardrail"]["measure"], "mean_improvement": _r(e_g),
                      f"interval_{int(lvl_e * 100)}": [_r(x) for x in ig_eq],
                      f"interval_{int(lvl_g * 100)}": [_r(x) for x in ig_gd]},
        "note": "Intervals from few pairs are approximate. The verdict is a statement about this rule and these pairs.",
    }


# ---------------------------------------------------------------- command line

def main(argv):
    if len(argv) == 3 and argv[1] == "score":
        out = score_run(json.loads(Path(argv[2]).read_text(encoding="utf-8")))
    elif len(argv) == 3 and argv[1] == "freeze":
        out = freeze(argv[2])
    elif len(argv) == 4 and argv[1] == "verdict":
        lock = check_frozen(argv[2])
        plan = load_plan(argv[2])
        out = verdict(plan, json.loads(Path(argv[3]).read_text(encoding="utf-8")))
        out["plan_sha256"] = lock["plan_sha256"]
        out["plan_frozen_at_utc"] = lock["frozen_at_utc"]
    else:
        print(__doc__)
        return 2
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
