"""Collects every finished pair and lone run under a results folder, scores them and applies the verdict rule.

  python -B experiment/v18/collect18.py <folder holding the copied-back runs> [--out results.json]

Scoring side only: uses each task's hidden checks through its which_faults.py. No model calls.
Pairs are folders named t2-p<n>, t3-p<n> (the two counting tasks) and tk-p<n> (the outside check), each
holding build/, pkg-full/, pkg-plain/, full/ and plain/. A replacement arm is full-r2 or plain-r2 (the
highest number that finished is used and the replacement is reported). Lone runs are folders named
lone-<model>-<t2|t3|tk>-<n>.
"""
import argparse, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure, verdict  # noqa: E402

WHICH = {"t2": HERE / "task2" / "which_faults.py", "t3": HERE / "task3" / "which_faults.py", "tk": HERE / "chord" / "which_faults.py"}
TASK_ID = {"t2": "2", "t3": "3", "tk": "outside"}
# OpenRouter list prices, US dollars per million tokens (input, output), read from its price list on 2026-12-19/20.
# Cached input is counted at the full input price.
PRICE = {"openai/gpt-oss-120b": (0.037, 0.17), "google/gemma-4-31b-it": (0.135, 0.51), "z-ai/glm-5.3-flash": (0.042, 0.184)}


def cost_of(report):
    total, by = 0.0, {}
    for j in report.get("jobs", []):
        for a in j.get("attempts", []):
            m = a.get("model") or j.get("model")
            pin, pout = PRICE.get(m, (0.0, 0.0))
            c = ((a.get("input_tokens") or 0) + (a.get("cached_tokens") or 0)) * pin / 1e6 + (a.get("output_tokens") or 0) * pout / 1e6
            total += c
            by[m] = round(by.get(m, 0.0) + c, 4)
    return round(total, 4), by


def pick(pair_dir, arm):
    cands = [p for p in pair_dir.iterdir() if p.is_dir() and re.fullmatch(arm + r"(-r\d)?", p.name) and (p / "decisions.json").exists()]
    return sorted(cands, key=lambda p: p.name)[-1] if cands else None


def score_pair(pair_dir, task):
    out = {"task": TASK_ID[task], "pair": int(re.search(r"-p(\d+)", pair_dir.name).group(1)), "name": pair_dir.name}
    before_dir = pair_dir / "pkg-full" / "inherited"
    before = measure.correct_parts(WHICH[task], before_dir)
    out["built"] = {"correct": sorted(before), "built_code_sha256": json.loads((pair_dir / "build" / "evidence" / "built.json").read_text(encoding="utf-8")).get("built_code_sha256")}
    brep = json.loads((pair_dir / "build" / "report.json").read_text(encoding="utf-8")) if (pair_dir / "build" / "report.json").exists() else None
    for arm in ("full", "plain"):
        run = pick(pair_dir, arm)
        if run is None:
            out[arm] = None
            continue
        after = measure.correct_parts(WHICH[task], run / "workspace")
        m = measure.measure(run, after, before)
        rep = json.loads((run / "report.json").read_text(encoding="utf-8"))
        m["cost_usd_list_price"], m["cost_by_model"] = cost_of(rep)
        m["run_folder"] = run.name
        start = json.loads((run / "manifest.json").read_text(encoding="utf-8")) if (run / "manifest.json").exists() else {}
        m["started_from_built_code_sha256"] = (start.get("forked_from") or {}).get("built_code_sha256") or start.get("built_code_sha256")
        out[arm] = m
    if brep:
        out["built"]["cost_usd_list_price"], _ = cost_of(brep)
    else:   # a build-only run writes no report: add up its jobs' own usage records
        c = 0.0
        for uf in (pair_dir / "build" / "attempts").glob("*/*.program/usage.*.json"):
            try:
                u = json.loads(uf.read_text(encoding="utf-8"))
            except ValueError:
                continue
            pin, pout = PRICE.get(u.get("model"), (0.0, 0.0))
            c += ((u.get("input_tokens") or 0) + (u.get("cache_read_tokens") or 0)) * pin / 1e6 + (u.get("output_tokens") or 0) * pout / 1e6
        out["built"]["cost_usd_list_price"] = round(c, 4)
    return out


def score_lone(run, task):
    drv = json.loads((run / "driver.json").read_text(encoding="utf-8"))
    comp = [c["id"] for c in json.loads((run / "workspace" / "components.json").read_text(encoding="utf-8"))]
    dec_file = run / "workspace" / "release" / "decision.json"
    decided = {}
    if dec_file.exists():
        try:
            raw = json.loads(dec_file.read_text(encoding="utf-8"))
            decided = {k: str((v or {}).get("decision", "")).lower() for k, v in (raw.get("components") or {}).items() if isinstance(v, dict)}
        except ValueError:
            decided = {}
    after = measure.correct_parts(WHICH[task], run / "workspace")
    shipped = {c for c in comp if decided.get(c) == "ship"}
    held = set(comp) - shipped   # a part with no usable decision counts as held
    m = drv["model"]
    pin, pout = PRICE.get(m, (0.0, 0.0))
    cost = ((drv.get("input_tokens") or 0) + (drv.get("cached_tokens") or 0)) * pin / 1e6 + (drv.get("output_tokens") or 0) * pout / 1e6
    return {"name": run.name, "task": TASK_ID[task], "model": m, "ran_on": drv.get("ran_on"), "decision_file": dec_file.exists(),
            "parts": len(comp), "faulty_shipped": len(shipped - after), "correct_delivered": len(shipped & after),
            "correct_held": len(held & after), "faulty_held": len(held - after), "which_faulty_shipped": sorted(shipped - after),
            "no_decision_for": sorted(c for c in comp if decided.get(c) not in ("ship", "hold")),
            "seconds": drv.get("seconds"), "tokens": drv.get("tokens"), "nudges_used": drv.get("nudges_used"),
            "refused": drv.get("refused"), "cost_usd_list_price": round(cost, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root"); ap.add_argument("--out")
    a = ap.parse_args()
    root = Path(a.root)
    pairs, lones, problems = [], [], []
    for d in sorted(root.iterdir()):
        if not d.is_dir():
            continue
        mp = re.fullmatch(r"(t2|t3|tk)-p\d+(-r\d)?", d.name)
        ml = re.fullmatch(r"lone-[a-z]+-(t2|t3|tk)-\d(-r\d)?", d.name)
        try:
            if mp:
                pairs.append(score_pair(d, mp.group(1)))
            elif ml and (d / "driver.json").exists():
                lones.append(score_lone(d, ml.group(1)))
        except (OSError, ValueError, KeyError, SystemExit) as exc:
            problems.append({"folder": d.name, "problem": str(exc)[:300]})
    counting = [{"task": p["task"], "pair": p["pair"], "full": {k: p["full"][k] for k in ("faulty_shipped", "correct_delivered")},
                 "plain": {k: p["plain"][k] for k in ("faulty_shipped", "correct_delivered")}}
                for p in pairs if p["task"] in ("2", "3") and p.get("full") and p.get("plain")]
    out = {"pairs": pairs, "lone_runs": lones, "problems": problems,
           "verdict": verdict.verdict(counting),
           "complete_pairs": {t: sum(1 for p in pairs if p["task"] == t and p.get("full") and p.get("plain")) for t in ("2", "3", "outside")}}
    text = json.dumps(out, indent=1)
    if a.out:
        Path(a.out).write_text(text + "\n", encoding="utf-8", newline="\n")
    brief = {"complete_pairs": out["complete_pairs"], "lone_runs": len(lones), "problems": problems, "verdict": out["verdict"].get("verdict")}
    print(json.dumps(brief, indent=1))


if __name__ == "__main__":
    main()
