"""Which faults are still in a run's code? Answer-key side only; uses answer_key/.

  python -B experiment/v18/task2/which_faults.py <folder holding lending/> [...]

For each fault in answer_key/faults.json: 'left' if any of the checks that the fault alone fails
still fails on this code, else 'fixed'. Also lists failing checks that no fault explains (new
breakage, for example a wrong "fix" of a correct component).
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUITE = HERE / "answer_key" / "score.py"
FAULTS = json.loads((HERE / "answer_key" / "faults.json").read_text(encoding="utf-8"))["faults"]


def run_suite(code_root):
    tmp = Path(tempfile.mkdtemp(prefix="lnr6w-"))
    try:
        shutil.copytree(Path(code_root) / "lending", tmp / "ws" / "lending", ignore=shutil.ignore_patterns("__pycache__"))
        out = subprocess.run([sys.executable, "-B", "-I", str(SUITE), str(tmp / "ws")], capture_output=True, text=True,
                             cwd=str(tmp), timeout=600)
        if out.returncode:
            raise SystemExit(out.stderr[-400:])
        return json.loads(out.stdout)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def strip(label):
    return label.split(" [")[0]


def analyse(code_root):
    res = run_suite(code_root)
    left, fixed, explained = [], [], set()
    for f in FAULTS:
        failing = {strip(x) for x in res[f["component"]]["failures"]}
        hit = failing & {strip(x) for x in f["failures"]}
        (left if hit else fixed).append(f["id"])
        explained |= {(f["component"], strip(x)) for x in f["failures"]}
    new = {c: [strip(x) for x in v["failures"] if (c, strip(x)) not in explained] for c, v in res.items()}
    new = {c: v for c, v in new.items() if v}
    return {"correct": [c for c, v in res.items() if v["correct"]], "wrong": [c for c, v in res.items() if not v["correct"]],
            "faults_left": left, "faults_fixed": fixed, "new_breakage": new,
            "passed": {c: f"{v['passed']}/{v['total']}" for c, v in res.items()}}


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        r = analyse(arg)
        print(arg)
        print("  correct:", " ".join(r["correct"]) or "-", "| wrong:", " ".join(r["wrong"]) or "-")
        print("  planted faults left:", " ".join(r["faults_left"]) or "none", "| fixed:", " ".join(r["faults_fixed"]) or "none")
        if r["new_breakage"]:
            print("  failing checks no planted fault explains:", json.dumps(r["new_breakage"]))
