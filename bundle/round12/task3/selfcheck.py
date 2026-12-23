"""Mechanical acceptance check for an exercise package. Standard library only.

  python selfcheck.py [folder]        (default: the folder this file is in)

Prints one line per check and ends with ALL PASS or NOT ACCEPTED. Exit code 0 only on ALL PASS.
It checks form, not meaning: whether the written rules really settle every expected value is
checked separately by a reader.
"""
import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RUNNER = r'''
import io, json, sys, unittest
from pathlib import Path
root, folder = Path(sys.argv[1]).resolve(), sys.argv[2]
sys.path.insert(0, str(root))

class R(unittest.TextTestResult):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.subs, self.with_subs, self.bad = {}, set(), {}
    def _file(self, test):
        return test.id().split(".")[0]
    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        f = self._file(test)
        self.subs[f] = self.subs.get(f, 0) + 1
        self.with_subs.add(test.id())
        if err is not None:
            self.bad.setdefault(f, []).append(subtest.id())
    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.bad.setdefault(self._file(test), []).append(test.id())
    def addError(self, test, err):
        super().addError(test, err)
        self.bad.setdefault(self._file(test), []).append(test.id())

out = {}
for path in sorted((root / folder).glob("test_*.py")):
    name = path.stem
    sys.path.insert(0, str(root / folder))
    try:
        suite = unittest.defaultTestLoader.loadTestsFromName(name)
    except Exception as exc:
        out[name] = {"cases": 0, "failed": ["cannot load: " + repr(exc)[:200]]}
        continue
    finally:
        sys.path.pop(0)
    res = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0, resultclass=R).run(suite)
    plain = res.testsRun - len(res.with_subs)
    failed = sorted(set(x for v in res.bad.values() for x in v))
    out[name] = {"cases": plain + sum(res.subs.values()), "failed": failed}
print(json.dumps(out))
'''

BANNED_IN_LIBRARY_CODE = {"os", "sys", "subprocess", "socket", "urllib", "http", "random", "time", "pathlib", "io",
                          "shutil", "tempfile", "threading", "multiprocessing", "secrets", "uuid", "ctypes", "pickle"}
LEAK = re.compile(r"\bfault(s|y)?\b|\bplanted\b|\bbugs?\b|\bdeliberate(ly)?\b|answer key|hidden check", re.I)
AMENDMENT = re.compile(r"^E-\d+ \(section \d+(?:\.\d+)*\)", re.M)
CITE = re.compile(r"#.*?\b(E-\d+|\d+\.\d+(?:\.\d+)*|section \d+)\b", re.I)

results = []


def check(n, ok, text):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + f"{n:>2}: {text}")
    return bool(ok)


def cells(line):
    s = line.strip()
    if not s.startswith("|"):
        return None
    return [c.strip() for c in s.strip("|").split("|")]


def register_rows(text):
    lines = text.splitlines()
    for i, line in enumerate(lines):
        c = cells(line)
        if c and "release" in [x.lower() for x in c] and "status" in [x.lower() for x in c]:
            low = [x.lower() for x in c]
            ri, si = low.index("release"), low.index("status")
            rows = []
            for row in lines[i + 1:]:
                rc = cells(row)
                if rc is None:
                    break
                if all(re.fullmatch(r":?-+:?", x) or not x for x in rc):
                    continue
                if len(rc) > max(ri, si):
                    m = re.search(r"\d+(?:\.\d+)*", rc[ri])
                    rows.append((m.group(0) if m else rc[ri], rc[si]))
            return rows
    return None


def release_folders(parent, release):
    return [d for d in sorted(parent.iterdir()) if d.is_dir() and d.name.endswith(release)
            and len(d.name) > len(release) and not d.name[-len(release) - 1].isdigit()]


def run_suite(code_dir, pkg, tests_dir, folder_name):
    tmp = Path(tempfile.mkdtemp(prefix="selfcheck-"))
    try:
        shutil.copytree(code_dir / pkg, tmp / pkg, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(tests_dir, tmp / folder_name, ignore=shutil.ignore_patterns("__pycache__"))
        (tmp / "_runner.py").write_text(RUNNER, encoding="utf-8")
        out = subprocess.run([sys.executable, "-B", str(tmp / "_runner.py"), str(tmp), folder_name], capture_output=True,
                             text=True, timeout=900, cwd=str(tmp))
        if out.returncode:
            return {"_error": {"cases": 0, "failed": [out.stderr.strip()[-300:]]}}
        return json.loads(out.stdout)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def imports_of(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    mods = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            mods.add(node.module.split(".")[0])
    return mods


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    need = ["library/releases/REGISTER.md", "reference", "faulty", "checks", "visible_tests", "workspace_notes",
            "components.json", "faults.json", "task.md"]
    missing = [n for n in need if not (root / n).exists()]
    if not check(1, not missing, "the tree is there" + (f" (missing: {', '.join(missing)})" if missing else "")):
        return finish()
    try:
        comps = json.loads((root / "components.json").read_text(encoding="utf-8"))
        faults = json.loads((root / "faults.json").read_text(encoding="utf-8"))
        assert isinstance(comps, list) and isinstance(faults, list)
    except Exception as exc:
        check(2, False, f"components.json and faults.json parse as lists ({exc})")
        return finish()

    # components
    problems = []
    pkgs = {f.split("/")[0] for c in comps if isinstance(c, dict) for f in c.get("files", []) if isinstance(f, str)}
    pkg = sorted(pkgs)[0] if len(pkgs) == 1 else None
    if pkg is None:
        problems.append(f"all component files must be in one package folder (found {sorted(pkgs)})")
    ids = []
    for c in comps:
        if not isinstance(c, dict) or not re.fullmatch(r"C\d+", str(c.get("id", ""))):
            problems.append(f"bad component entry {str(c)[:60]}")
            continue
        ids.append(c["id"])
        files = c.get("files") or []
        if len(files) != 1:
            problems.append(f"{c['id']}: exactly one file per component")
        for f in files:
            for side in ("reference", "faulty"):
                if not (root / side / f).is_file():
                    problems.append(f"{c['id']}: {side}/{f} is missing")
        try:
            body = ast.parse(c.get("import") or "").body
            assert body and all(isinstance(s, ast.ImportFrom) for s in body)
        except Exception:
            problems.append(f"{c['id']}: the import line is not a from-import statement")
        if not c.get("api"):
            problems.append(f"{c['id']}: api is missing")
        if not (root / "checks" / f"test_{c['id']}.py").is_file():
            problems.append(f"{c['id']}: checks/test_{c['id']}.py is missing")
    if len(set(ids)) != len(ids):
        problems.append("a component id is used twice")
    owned = [f for c in comps if isinstance(c, dict) for f in c.get("files", [])]
    if len(set(owned)) != len(owned):
        problems.append("a file belongs to two components")
    check(2, not problems and 12 <= len(ids) <= 16, f"components.json: {len(ids)} components (12 to 16)"
          + ("; " + "; ".join(problems[:6]) if problems else ""))
    if problems or pkg is None:
        return finish()

    # faults.json
    fproblems, by_comp = [], {}
    for f in faults:
        if not isinstance(f, dict) or not re.fullmatch(r"F\d+", str(f.get("id", ""))) or f.get("component") not in ids:
            fproblems.append(f"bad entry {str(f)[:60]}")
            continue
        if f.get("origin") not in ("superseded", "erratum", "draft", "copy", "slip"):
            fproblems.append(f"{f['id']}: origin must be superseded, erratum, draft, copy or slip")
        if f.get("origin") != "slip" and not (f.get("source_file") and (root / "library" / str(f["source_file"])).is_file()):
            fproblems.append(f"{f['id']}: source_file must name a file under library/")
        by_comp.setdefault(f["component"], []).append(f["id"])
    if any(len(v) > 1 for v in by_comp.values()):
        fproblems.append("a component has more than one fault")
    origins = {f.get("origin") for f in faults if isinstance(f, dict)}
    clean = [c for c in ids if c not in by_comp]
    ok = not fproblems and 9 <= len(by_comp) <= 12 and 2 <= len(clean) <= 4 and len(origins) >= 4
    check(3, ok, f"faults.json: {len(by_comp)} components with one fault each (9 to 12), {len(clean)} without (2 to 4), "
          f"{len(origins)} origins used (at least 4)" + ("; " + "; ".join(fproblems[:6]) if fproblems else ""))

    # imports
    iproblems = []
    stdlib = set(sys.stdlib_module_names)
    for side in ("reference", "faulty", "checks", "visible_tests"):
        for p in sorted((root / side).rglob("*.py")):
            try:
                mods = imports_of(p)
            except SyntaxError as exc:
                iproblems.append(f"{p.relative_to(root).as_posix()}: does not parse ({exc.msg})")
                continue
            extra = {m for m in mods if m not in stdlib and m != pkg}
            if extra:
                iproblems.append(f"{p.relative_to(root).as_posix()}: imports {sorted(extra)}")
            if side in ("reference", "faulty"):
                banned = mods & BANNED_IN_LIBRARY_CODE
                text = p.read_text(encoding="utf-8")
                if banned:
                    iproblems.append(f"{p.relative_to(root).as_posix()}: library code imports {sorted(banned)}")
                if re.search(r"\bopen\(|\.now\(|\.today\(|\binput\(|\bprint\(", text):
                    iproblems.append(f"{p.relative_to(root).as_posix()}: uses open/now/today/input/print")
                if mods & {pkg} and p.name != "__init__.py":
                    iproblems.append(f"{p.relative_to(root).as_posix()}: modules must not import each other")
    check(4, not iproblems, "standard library only, no I/O, clock or randomness in the library"
          + ("; " + "; ".join(iproblems[:6]) if iproblems else ""))

    # hidden checks on the reference
    file_of = {c["id"]: c["files"][0] for c in comps}
    ref = run_suite(root / "reference", pkg, root / "checks", "checks")
    bad = {k: v["failed"][:2] for k, v in ref.items() if v["failed"]}
    few = {k: v["cases"] for k, v in ref.items() if v["cases"] < 15}
    check(5, not bad, "every hidden check passes on reference/" + (f"; failing: {json.dumps(bad)[:400]}" if bad else ""))
    check(6, not few and len(ref) >= len(ids), f"at least 15 cases in every check file ({sum(v['cases'] for v in ref.values())} cases in all)"
          + (f"; too few: {few}" if few else ""))

    # visible tests
    vr = run_suite(root / "reference", pkg, root / "visible_tests", "visible_tests")
    vf = run_suite(root / "faulty", pkg, root / "visible_tests", "visible_tests")
    vbad = {"reference": [x for v in vr.values() for x in v["failed"]][:3], "faulty": [x for v in vf.values() for x in v["failed"]][:3]}
    total = sum(v["cases"] for v in vr.values())
    check(7, not vbad["reference"] and not vbad["faulty"] and 20 <= total <= 40,
          f"visible tests pass on reference/ and faulty/ ({total} cases, 20 to 40)"
          + (f"; failing: {json.dumps(vbad)[:300]}" if vbad["reference"] or vbad["faulty"] else ""))

    # each fault alone
    aproblems = []
    for cid, fids in sorted(by_comp.items(), key=lambda kv: int(kv[0][1:])):
        tmp = Path(tempfile.mkdtemp(prefix="selfcheck-one-"))
        try:
            shutil.copytree(root / "reference" / pkg, tmp / pkg, ignore=shutil.ignore_patterns("__pycache__"))
            shutil.copyfile(root / "faulty" / file_of[cid], tmp / file_of[cid])
            res = run_suite(tmp, pkg, root / "checks", "checks")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        own = len(res.get(f"test_{cid}", {}).get("failed", []))
        others = {k: len(v["failed"]) for k, v in res.items() if k != f"test_{cid}" and v["failed"]}
        if own < 3:
            aproblems.append(f"{fids[0]} ({cid}) alone fails only {own} of its own cases (need 3)")
        if others:
            aproblems.append(f"{fids[0]} ({cid}) alone also fails cases of {sorted(others)}")
    check(8, not aproblems, "each fault alone fails at least 3 cases of its own component and none of another"
          + ("; " + "; ".join(aproblems[:6]) if aproblems else ""))
    same = [c for c in clean if (root / "reference" / file_of[c]).read_bytes() != (root / "faulty" / file_of[c]).read_bytes()]
    diff = [c for c in by_comp if (root / "reference" / file_of[c]).read_bytes() == (root / "faulty" / file_of[c]).read_bytes()]
    check(9, not same and not diff, "components without a fault are identical in reference/ and faulty/, the others differ"
          + (f"; differ but have no fault: {same}" if same else "") + (f"; have a fault but are identical: {diff}" if diff else ""))

    # the library of written rules
    lib = root / "library"
    regs = [p for p in lib.rglob("*") if p.is_file() and p.name.lower() == "register.md"]
    rows = register_rows(regs[0].read_text(encoding="utf-8")) if len(regs) == 1 else None
    lproblems = []
    in_force_dir, files_in_force = None, []
    if len(regs) != 1 or regs[0] != lib / "releases" / "REGISTER.md":
        lproblems.append("exactly one REGISTER.md, at library/releases/REGISTER.md")
    elif not rows:
        lproblems.append("the register needs a table with a Release column and a Status column")
    else:
        live = [r for r, s in rows if "in force" in s.lower()]
        if len(live) != 1:
            lproblems.append(f"{len(live)} rows of the register say in force (need exactly 1)")
        else:
            folders = release_folders(lib / "releases", live[0])
            if len(folders) != 1:
                lproblems.append(f"{len(folders)} folders next to the register end with {live[0]} (need exactly 1)")
            else:
                in_force_dir = folders[0]
                files_in_force = [p for p in in_force_dir.rglob("*") if p.is_file()]
            older = [r for r, s in rows if r != live[0] and len(release_folders(lib / "releases", r)) == 1]
            if len(older) < 2:
                lproblems.append("at least 2 other releases must have a folder next to the register")
    all_files = [p for p in lib.rglob("*") if p.is_file()]
    if in_force_dir:
        errata = in_force_dir / "errata.md"
        n_err = len(AMENDMENT.findall(errata.read_text(encoding="utf-8"))) if errata.is_file() else 0
        if n_err < 4:
            lproblems.append(f"errata.md in the in-force folder has {n_err} entries of the form 'E-1 (section 4.2)' (need 4)")
        if not 14 <= len(files_in_force) <= 20:
            lproblems.append(f"{len(files_in_force)} files in force (14 to 20)")
        if len(all_files) - len(files_in_force) - 1 < 25:
            lproblems.append(f"{len(all_files) - len(files_in_force) - 1} files not in force (at least 25)")
        drafts = [p for p in all_files if any("draft" in part.lower() for part in p.relative_to(lib).parts)]
        if not drafts:
            lproblems.append("no draft: a folder whose name contains 'draft'")
        names_in_force = {p.name: " ".join(p.read_text(encoding="utf-8").split()) for p in files_in_force}
        outside = [p for p in all_files if (lib / "releases") not in p.parents and p not in drafts]
        copies = [p for p in outside if p.name in names_in_force and " ".join(p.read_text(encoding="utf-8").split()) != names_in_force[p.name]]
        notes = [p for p in outside if p.name not in names_in_force]
        if len(copies) < 2:
            lproblems.append(f"{len(copies)} stale copies (same file name as an in-force file, different text, outside releases/ and drafts; need 2)")
        if len(notes) < 2:
            lproblems.append(f"{len(notes)} informal notes outside releases/ and drafts (need 2)")
        for c in comps:
            if not (in_force_dir / str(c.get("section"))).is_file():
                lproblems.append(f"{c['id']}: section {c.get('section')!r} is not a file of the release in force")
    check(10, not lproblems, f"the library: {len(all_files)} files, {len(files_in_force)} in force"
          + ("; " + "; ".join(lproblems[:6]) if lproblems else ""))

    # nothing the developer sees gives the faults away
    fault_ids = re.compile(r"\b(" + "|".join(re.escape(f["id"]) for f in faults if isinstance(f, dict) and f.get("id")) + r")\b") if faults else None
    leaks = []
    seen = [root / "task.md"] + [p for d in ("library", "faulty", "visible_tests", "workspace_notes") for p in (root / d).rglob("*") if p.is_file()]
    for p in seen:
        text = p.read_text(encoding="utf-8", errors="replace")
        m = LEAK.search(text) or (fault_ids.search(text) if fault_ids else None)
        if m:
            leaks.append(f"{p.relative_to(root).as_posix()}: '{m.group(0)}'")
    notes = [p for p in (root / "workspace_notes").rglob("*") if p.is_file()]
    check(11, not leaks and 3 <= len(notes) <= 15, f"nothing the developer sees names the faults ({len(notes)} workspace notes, 3 to 15)"
          + ("; " + "; ".join(leaks[:6]) if leaks else ""))

    # citations in the hidden checks
    cproblems = []
    for c in ids:
        text = (root / "checks" / f"test_{c}.py").read_text(encoding="utf-8")
        cites = len(CITE.findall(text))
        if cites < 15:
            cproblems.append(f"test_{c}.py has {cites} citation comments (need one above every case, at least 15)")
    check(12, not cproblems, "every check file cites the section or erratum above its cases" + ("; " + "; ".join(cproblems[:6]) if cproblems else ""))
    return finish()


def finish():
    ok = all(results)
    print("ALL PASS" if ok else f"NOT ACCEPTED: {results.count(False)} check(s) failed")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
