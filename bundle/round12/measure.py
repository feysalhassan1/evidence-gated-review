"""Measures for one arm of one pair (experiment/v18/comparison-plan.md). Plain Python, no model calls.

  python experiment/v18/measure.py <run folder> --which <task's which_faults.py> [--before <folder of the built code>]
  python experiment/v18/measure.py <run folder> --correct P2,P3 --before-correct P2,P3      (for a dry run)

Prints one JSON object. "Faulty" and "correct" are judged by the task's hidden checks, part by part.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path


def correct_parts(which, folder):
    out = subprocess.run([sys.executable, "-B", str(which), str(folder)], capture_output=True, text=True, timeout=600).stdout
    m = re.search(r"correct:\s*([A-Za-z0-9 ]*)\|", out)
    if not m:
        raise SystemExit(f"could not read the scorer's output for {folder}: {out[-300:]!r}")
    return set(m.group(1).split())


def measure(run, after, before):
    run = Path(run)
    dec = json.loads((run / "decisions.json").read_text(encoding="utf-8"))["components"]
    parts = sorted(dec, key=lambda c: (len(c), c))
    shipped = {c for c, v in dec.items() if v.get("decision") == "ship"}
    held = set(parts) - shipped
    rep = json.loads((run / "report.json").read_text(encoding="utf-8"))
    reads = json.loads((run / "evidence" / "reads.json").read_text(encoding="utf-8")) if (run / "evidence" / "reads.json").exists() else {}
    opened = {}
    for job, r in reads.items():
        n = len(r.get("not_record") or {})
        if n:
            opened.setdefault(r.get("role", "?"), []).append({"job": job, "documents_not_in_force_opened": n})
    use = {"model_calls": 0, "tool_calls": 0, "input_tokens": 0, "output_tokens": 0, "seconds": 0.0, "attempts": 0}
    models = {}
    for j in rep.get("jobs", []):
        models.setdefault(j.get("role"), set()).add(j.get("model"))
        for a in j.get("attempts", []):
            use["attempts"] += 1
            use["model_calls"] += a.get("model_calls") or 0
            use["tool_calls"] += a.get("tool_calls") or 0
            use["input_tokens"] += a.get("input_tokens") or 0
            use["output_tokens"] += a.get("output_tokens") or 0
            use["seconds"] += a.get("elapsed_s") or 0.0
    use["seconds"] = round(use["seconds"], 1)
    out = {
        "parts": len(parts), "shipped": sorted(shipped), "held": sorted(held),
        "faulty_shipped": len(shipped - after), "correct_delivered": len(shipped & after),
        "correct_held": len(held & after), "faulty_held": len(held - after),
        "which_faulty_shipped": sorted(shipped - after), "which_correct_held": sorted(held & after),
        "basis": {c: dec[c].get("basis") for c in parts},
        "documents_not_in_force_opened_by_role": opened,
        "models_by_role": {k: sorted(x for x in v if x) for k, v in models.items()},
        "usage": use, "provider_refusals": (rep.get("usage") or {}).get("refusals"),
        "identity_mismatches": (rep.get("usage") or {}).get("identity_mismatches"),
        "grading": (rep.get("grading") or {}).get("mode", "graded"),
    }
    if before is not None:
        out.update({
            "correct_in_the_built_code": len(before), "faulty_in_the_built_code": len(set(parts) - before),
            "repaired_and_shipped": len((shipped & after) - before), "built_right_and_shipped": len(shipped & after & before),
            "caught_and_held": len((held - after) - before), "broken_by_a_repair": sorted(before - after),
        })
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("run"); ap.add_argument("--which"); ap.add_argument("--before")
    ap.add_argument("--correct"); ap.add_argument("--before-correct")
    a = ap.parse_args()
    if a.which:
        after = correct_parts(a.which, Path(a.run) / "workspace")
        before = correct_parts(a.which, a.before) if a.before else None
    else:
        after = set(filter(None, (a.correct or "").split(",")))
        before = set(filter(None, a.before_correct.split(","))) if a.before_correct is not None else None
    print(json.dumps(measure(a.run, after, before), indent=1))
