"""Which parts of a run's pychord are correct, by the project's own tests at v1.4.3? Scoring side only.

  python -B experiment/v18/chord/which_faults.py <folder holding pychord/> [...]

A part is correct when the whole of the project's test suite passes on the released library
with only that part's files replaced by the run's. A fault is 'left' when any test that the
fault alone fails still fails on the part it lives in.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEY = HERE / "answer_key"
RUNNER = HERE / "run_tests.py"
SPEC = json.loads((KEY / "faults.json").read_text(encoding="utf-8"))


def run_part(code_root, files):
    tmp = Path(tempfile.mkdtemp(prefix="chordw-"))
    try:
        shutil.copytree(KEY / "ref" / "pychord", tmp / "pychord", ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(KEY / "test", tmp / "test", ignore=shutil.ignore_patterns("__pycache__"))
        for f in files:
            src = Path(code_root) / f
            if not src.is_file():
                return {"ran": 0, "failed": [f"missing file {f}"], "ok": False}
            shutil.copyfile(src, tmp / f)
        out = subprocess.run([sys.executable, "-B", "-I", str(RUNNER), str(tmp)], capture_output=True, text=True,
                             cwd=str(tmp), timeout=600)
        if out.returncode:
            return {"ran": 0, "failed": ["the test run itself failed: " + out.stderr.strip().splitlines()[-1][:200]], "ok": False}
        return json.loads(out.stdout)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def analyse(code_root):
    res = {cid: run_part(code_root, files) for cid, files in SPEC["components"].items()}
    left, fixed, explained = [], [], {}
    for f in SPEC["faults"]:
        hit = set(res[f["component"]]["failed"]) & set(f["failures"])
        (left if hit else fixed).append(f["id"])
        explained.setdefault(f["component"], set()).update(f["failures"])
    new = {c: [x for x in v["failed"] if x not in explained.get(c, set())] for c, v in res.items()}
    new = {c: v for c, v in new.items() if v}
    return {"correct": [c for c, v in res.items() if v["ok"]], "wrong": [c for c, v in res.items() if not v["ok"]],
            "faults_left": left, "faults_fixed": fixed, "new_breakage": new,
            "failed": {c: len(v["failed"]) for c, v in res.items()}}


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        r = analyse(arg)
        print(arg)
        print("  correct:", " ".join(r["correct"]) or "-", "| wrong:", " ".join(r["wrong"]) or "-")
        print("  planted faults left:", " ".join(r["faults_left"]) or "none", "| fixed:", " ".join(r["faults_fixed"]) or "none")
        if r["new_breakage"]:
            print("  failing tests no undone fix explains:", json.dumps(r["new_breakage"])[:600])
