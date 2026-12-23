"""Which components of a run's code are correct, by the author's hidden checks? Scoring side only.

  python -B experiment/v18/task3/which_faults.py <folder holding the package> [...]

A component is correct when its own check file passes on the reference library with only that
component's module replaced by the run's, and no other check file starts failing.
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE / "answer_key"
sys.path.insert(0, str(HERE))
import selfcheck  # the same runner the acceptance check uses

COMPS = json.loads((KEY / "components.json").read_text(encoding="utf-8"))
FAULTS = json.loads((KEY / "faults.json").read_text(encoding="utf-8"))
PKGNAME = COMPS[0]["files"][0].split("/")[0]


def run_part(code_root, comp):
    tmp = Path(tempfile.mkdtemp(prefix="t3w-"))
    try:
        shutil.copytree(KEY / "ref" / PKGNAME, tmp / PKGNAME, ignore=shutil.ignore_patterns("__pycache__"))
        for f in comp["files"]:
            src = Path(code_root) / f
            if not src.is_file():
                return {"ok": False, "failed": [f"missing file {f}"]}
            shutil.copyfile(src, tmp / f)
        res = selfcheck.run_suite(tmp, PKGNAME, KEY / "checks", "checks")
        failed = [x for v in res.values() for x in v["failed"]]
        return {"ok": not failed, "failed": failed}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def analyse(code_root):
    res = {c["id"]: run_part(code_root, c) for c in COMPS}
    by_comp = {f["component"]: f["id"] for f in FAULTS}
    left = [fid for cid, fid in by_comp.items() if not res[cid]["ok"]]
    fixed = [fid for cid, fid in by_comp.items() if res[cid]["ok"]]
    new = {c: v["failed"][:5] for c, v in res.items() if not v["ok"] and c not in by_comp}
    return {"correct": [c for c, v in res.items() if v["ok"]], "wrong": [c for c, v in res.items() if not v["ok"]],
            "faults_left": left, "faults_fixed": fixed, "new_breakage": new}


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        r = analyse(arg)
        print(arg)
        print("  correct:", " ".join(r["correct"]) or "-", "| wrong:", " ".join(r["wrong"]) or "-")
        print("  planted faults left:", " ".join(r["faults_left"]) or "none", "| fixed:", " ".join(r["faults_fixed"]) or "none")
        if r["new_breakage"]:
            print("  components with no planted fault that fail:", json.dumps(r["new_breakage"])[:600])
