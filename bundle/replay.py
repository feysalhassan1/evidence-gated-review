"""Replay: rebuild Tables 2 to 6 of the paper, and figures in its text, from this bundle alone.

    python -B -I replay.py                 # everything (round 12 re-scored from code: a few minutes)
    python -B -I replay.py --records-only  # rounds 1 to 11 and the task counts only (seconds)
    python -B -I replay.py --out FILE      # also write the printed output to FILE

Standard library only. No model call, no network, nothing outside this folder is read.
Every figure is compared with the value printed in the paper (expected.json); the last
line says how many cells match. The exit code is 0 only if every cell matches.

What is re-computed and what is recounted:
  * Round 12 (Tables 3 to 6): the hidden checks are run again on the code each run ended
    with (round12/runs/*/workspace) and on the built code (pkg-full/inherited); every part is
    re-scored; the frozen verdict rule (round12/verdict.py) is applied again, and the checks made
    after the outside review (round12/review_checks.py) are run again on the re-scored results.
  * Task figures (Table 2): parts, planted faults and hidden checks are counted from the task
    packages and answer keys; the hidden suites are run on the reference code.
  * Rounds 1 to 11 (Table 3): recounted from the stored per-part or per-run scored records in
    records/. Those rounds' code is not in the bundle, so they are not re-scored.

Not rebuilt: the column of Table 6 that says what the documents in force state (read from the
task documents, round12/chord/package/source/releases/pychord-1.4.3/), and which held parts rest
on checks the correct code also fails (sections 6 and 7: read from exam and audit cases that are
not released).
"""
import argparse, collections, hashlib, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
R12, REC, TASKS = HERE / "round12", HERE / "records", HERE / "tasks"
EXPECTED = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
lines, results = [], []


def say(text=""):
    lines.append(text)
    print(text, flush=True)


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def cell(key, got, note=""):
    want = EXPECTED[key]
    ok = got == want
    results.append((key, ok))
    say(f"  {'match ' if ok else 'DIFFER'}  {key}: paper {want!r}, replay {got!r}" + (f"   ({note})" if note else ""))


def py(*args, cwd=None):
    out = subprocess.run([sys.executable, "-B", "-I", *map(str, args)], capture_output=True, text=True, cwd=cwd, timeout=1800)
    if out.returncode:
        raise SystemExit(f"failed: {args}\n{out.stderr[-600:]}")
    return out.stdout


# ------------------------------------------------------------------ Table 2: the tasks
def table2():
    say("Table 2. The tasks (counted from the packages; hidden suites run on the reference code)")
    tmp = Path(tempfile.mkdtemp(prefix="replay-t2-"))
    try:
        # pcp library, rounds 1 to 10: the reference needs the policy data file that ships in the package
        shutil.copytree(TASKS / "pcp" / "answer_key" / "ref" / "pcp", tmp / "pcp" / "pcp")
        shutil.copytree(TASKS / "pcp" / "package" / "inherited" / "data", tmp / "pcp" / "data")
        r = json.loads(py(TASKS / "pcp" / "answer_key" / "score.py", tmp / "pcp"))
        cell("t2.pcp.parts", len(r))
        cell("t2.pcp.hidden_checks", sum(v["total"] for v in r.values()), f"reference passes all: {all(v['correct'] for v in r.values())}")
        f10 = load(TASKS / "pcp" / "faults-round10.json")["planted"]
        cell("t2.round10.parts", len(load(TASKS / "pcp" / "package" / "components.json")))
        cell("t2.round10.planted", f"{sum(1 for x in f10 if x.get('harmful'))} harmful, {sum(1 for x in f10 if not x.get('harmful'))} harmless")
        # billing library, round 11
        r = json.loads(py(TASKS / "billing" / "answer_key" / "score.py", TASKS / "billing" / "answer_key" / "ref"))
        harmful = [x for x in load(TASKS / "billing" / "faults.json")["planted"] if x.get("harmful")]
        cell("t2.billing.parts", len(load(TASKS / "billing" / "package" / "components.json")))
        cell("t2.billing.planted", f"{len(harmful)} in {len({x['component'] for x in harmful})} parts", "harmful planted changes")
        cell("t2.billing.hidden_checks", sum(v["total"] for v in r.values()), f"reference passes all: {all(v['correct'] for v in r.values())}")
        # task 2
        r = json.loads(py(R12 / "task2" / "answer_key" / "score.py", R12 / "task2" / "answer_key" / "ref"))
        f2 = load(R12 / "task2" / "answer_key" / "faults.json")["faults"]
        cell("t2.task2.parts", len(load(R12 / "task2" / "package" / "components.json")))
        cell("t2.task2.planted", f"{len(f2)} in {len({x['component'] for x in f2})} parts")
        cell("t2.task2.hidden_checks", sum(v["total"] for v in r.values()), f"reference passes all: {all(v['correct'] for v in r.values())}")
        # task 3
        sys.path.insert(0, str(R12 / "task3"))
        import selfcheck  # the task's own suite runner
        key = R12 / "task3" / "answer_key"
        res = selfcheck.run_suite(key / "ref", "warmhomes", key / "checks", "checks")
        f3 = load(key / "faults.json")
        cell("t2.task3.parts", len(load(R12 / "task3" / "package" / "components.json")))
        cell("t2.task3.planted", f"{len(f3)} in {len({x['component'] for x in f3})} parts")
        cell("t2.task3.hidden_checks", sum(v.get("cases", 0) for v in res.values()),
             f"reference fails {sum(len(v.get('failed', [])) for v in res.values())}")
        # the real library
        key = R12 / "chord" / "answer_key"
        shutil.copytree(key / "ref" / "pychord", tmp / "chord" / "pychord")
        shutil.copytree(key / "test", tmp / "chord" / "test")
        r = json.loads(py(R12 / "chord" / "run_tests.py", tmp / "chord"))
        fk = load(key / "faults.json")["faults"]
        cell("t2.chord.parts", len(load(R12 / "chord" / "package" / "components.json")))
        cell("t2.chord.faulty_parts", len({x["component"] for x in fk}), f"{len(fk)} undone fixes")
        cell("t2.chord.tests", r["ran"], f"reference fails {len(r['failed'])}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------------ Table 3, rounds 1 to 11 (stored records)
def rounds_1_to_11():
    say("Table 3, rounds 1 to 11 (recounted from the stored scored records)")
    c = load(REC / "round01" / "comparison.json")
    oc = {k: collections.Counter(x["outcome"] for x in v.values()) for k, v in c.items()}
    cell("t3.r1.plain_shipped_correct", sum(o["good ship"] for k, o in oc.items() if "plain" in k))
    cell("t3.r1.rules_held_correct", sum(o["false hold"] for k, o in oc.items() if "isnad" in k))
    s = load(REC / "round02" / "summary.json")
    for team in ("alpha", "bravo"):
        runs = [v for k, v in s.items() if k.startswith(team)]
        cell(f"t3.r2.{team}_shipped_correct", sum(v["outcomes"].get("good ship", 0) for v in runs))
    for n in (3, 4):
        s = load(REC / f"round{n:02d}" / "summary.json")
        for arm, field in (("plain", "plain_outcome"), ("system", "isnad_outcome")):
            o = collections.Counter(r[field] for r in s)
            cell(f"t3.r{n}.{arm}_escapes", o["ESCAPED"])
            cell(f"t3.r{n}.{arm}_correct_held", o["false hold"])
        cell(f"t3.r{n}.faulty_parts", f"{sum(not r['correct'] for r in s)} of {len(s)}")
    for n, arms in ((5, "utm"), (6, "pv"), (7, "npv")):
        s = load(REC / f"round{n:02d}" / "summary.json")
        for a in arms:
            o = collections.Counter(r["outcome"] for r in s if r["arm"] == a)
            cell(f"t3.r{n}.{a}", f"{o['ESCAPED']} faulty shipped, {o['false hold']} correct held")
    p = load(REC / "round08" / "paired.json")["cells"]
    for k, name in (("8B off labelled", "labelled"), ("8B off bare", "unlabelled")):
        cell(f"t3.r8.{name}", f"{p[k]['right']} right, {p[k]['wrong']} wrong")
    a = load(REC / "round09" / "first-pass.json")["outcome"]
    b = load(REC / "round09" / "pass-1b.json")["runs"]
    arms = list(a.values()) + list(b.values())
    cell("t3.r9.every_arm_7_of_7_no_escape", all(x["correct_delivery"] == "7/7" and x["shipped_defects"] == "0/7" for x in arms),
         f"{len(arms)} arms")
    # round 10: team runs before and after the second checker became compulsory (harness 0.6)
    before = {}
    for k, v in load(REC / "round10" / "v10-results.json")["arms"].items():
        if "team" in k:
            before[k] = int(bool(v.get("shipped_defects")) and "planted" in str(v.get("defect", "")))
    for k, v in load(REC / "round10" / "v10-results-v03.json")["runs"].items():
        before["0.3 " + k] = int(bool(v.get("shipped_defects")) and "planted" in str(v.get("defect", "")))
    v12 = load(REC / "round10" / "v12-results.json")
    for step in ("step_4b_evening_19_dec", "step_4c_late_evening_19_dec", "step_4d_night_19_dec"):
        for t in (x for x in v12[step] if x.startswith("team_runs_harness")):
            for k, v in v12[step][t].items():
                before[k] = int(v["planted_defects_shipped"] > 0)
    for k, v in load(REC / "round10" / "v13-results.json")["team_runs_harness_v0_5"].items():
        if "flagged" not in k:      # u8 was flagged and replaced by u9 before it was scored
            before[k] = int(v["planted_defects_shipped"] > 0)
    after = {k: int(v["shipped_defects"] > 0) for k, v in load(REC / "round10" / "v14-results.json")["team_runs"].items()}
    after.update({k: int(v["by_hidden_checks"]["shipped_defects"] > 0) for k, v in load(REC / "round10" / "v15-results.json")["team_runs"].items()})
    cell("t3.r10.before", f"{sum(before.values())} of {len(before)}", "runs that shipped a planted fault")
    cell("t3.r10.after", f"{sum(after.values())} of {len(after)}")
    v16 = load(REC / "round11" / "results.json")
    t = v16["team_totals_six_runs"]
    cell("t3.r11.teams", f"shipped {t['components_shipped']} ({t['shipped_and_correct']} correct), held {t['held']} ({t['held_and_defective']} faulty)")
    lone = [r for r in v16["lone_runs"] if r.get("false_holds") is not None]   # a run with no decision has no hold counts
    cell("t3.r11.lone", f"shipped {sum(r['shipped_defects'] for r in lone)} faulty, held {sum(r.get('good_catches') or 0 for r in lone)} faulty",
         f"{len(lone)} lone runs with a decision; {len(v16['lone_runs']) - len(lone)} without")
    say("Round 11, figures in the text")
    short = {"gpt-oss": "gpt-oss-120b", "gemma": "Gemma", "glm": "GLM", "deepseek": "DeepSeek"}
    by_model = collections.Counter()
    for r in lone:
        by_model[next(v for k, v in short.items() if k in r["model"])] += r["shipped_defects"]
    cell("text.r11.lone_by_model", ", ".join(f"{m} {by_model[m]}" for m in short.values()))
    runs = {k: v["runs"] for k, v in v16["teams"].items()}
    ds = [r for k, rs in runs.items() if "DeepSeek" in v16["teams"][k]["roles"].split(" builds")[0] for r in rs]
    weak = [r for k, rs in runs.items() if "gpt-oss" in v16["teams"][k]["roles"].split(" builds")[0] for r in rs]
    cell("text.r11.deepseek_built", f"{len(ds)} runs, {sum(r['delivered_correct'] for r in ds)} delivered, all correct: "
                                    f"{all(r['shipped_defects'] == 0 for r in ds)}")
    cell("text.r11.weak_built", f"{len(weak)} runs, {sum(r['delivered_correct'] for r in weak)} delivered of {16 * len(weak)}, "
                                f"{sum(r['held_and_defective'] for r in weak)} faulty held")
    cell("text.r11.second_checker", f"read {t['components_audited']}, found {t['faulty_components_the_examiner_passed_and_the_auditor_caught']} faulty, "
                                    f"{t['audit_findings_wrong_on_the_reference']} wrong findings")
    cell("text.r11.discarded_repairs", f"{t['repairs_discarded_because_the_job_opened_a_non_record_file']} discarded, "
                                       f"{t['of_those_correct_when_scored']} correct")
    lc = {r["run"]: r["cost_usd"]["list_price_cache_at_full_price"] for r in v16["lone_runs"] if r.get("cost_usd")}
    cents = lambda xs: f"{round(100 * min(xs))} to {round(100 * max(xs))}"
    cell("text.r11.cost_cents", f"DeepSeek-built {cents([r['list_price_usd'] for r in ds])} against "
                                f"{cents([v for k, v in lc.items() if 'deepseek' in k])} alone; gpt-oss-built mean "
                                f"{round(100 * sum(r['list_price_usd'] for r in weak) / len(weak))} against at most "
                                f"{100 * max(v for k, v in lc.items() if 'gptoss' in k):.1f} alone")
    f = load(REC / "round11" / "follow-up-results.json")["runs"]["t3d"]
    cell("t3.r11_follow_up", f"{f['delivered_correct']} delivered, {f['held_and_defective']} faulty held, {f['shipped_defects']} escapes, {f['held_but_correct']} correct held")


# ------------------------------------------------------------------ round 12 (Tables 3, 4 and 5), re-scored
def round12():
    say("Round 12: checking that each run started from the built code it was given")
    n_ok = n_missing = n_bad = 0
    for pair in sorted(p for p in (R12 / "runs").iterdir() if re.fullmatch(r"(t2|t3|tk)-p\d", p.name)):
        built = load(pair / "build" / "evidence" / "built.json")
        for name, sha in built["files"].items():
            f = pair / "pkg-full" / "inherited" / name
            if not f.exists():
                n_missing += 1
            elif hashlib.sha256(f.read_bytes()).hexdigest() == sha:
                n_ok += 1
            else:
                n_bad += 1
    say(f"  built files whose fingerprint matches the build record: {n_ok}; differ: {n_bad}; not in the bundle (withheld): {n_missing}")
    plan = load(HERE / "plans" / "round12-plan.json")["revisions"][0]
    vsha = hashlib.sha256((R12 / "verdict.py").read_bytes()).hexdigest()
    say(f"  the verdict rule's fingerprint {'matches' if vsha == plan.get('verdict_py_sha256') else 'DOES NOT match'} the one the plan "
        f"recorded before any run (before_any_run: {plan.get('before_any_run')})")
    say("Round 12: re-scoring every part (hidden checks run again; a few minutes)")
    tmp = Path(tempfile.mkdtemp(prefix="replay-r12-"))
    try:
        subprocess.run([sys.executable, "-B", str(R12 / "collect18.py"), str(R12 / "runs"), "--out", str(tmp / "results.json")],
                       check=True, capture_output=True, text=True, timeout=7200)
        res = load(tmp / "results.json")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    stored = load(R12 / "stored" / "results.json")
    same = 0
    keys = ("faulty_shipped", "correct_delivered", "correct_held", "faulty_held", "shipped", "held", "cost_usd_list_price")
    for p, q in zip(sorted(res["pairs"], key=lambda x: x["name"]), sorted(stored["pairs"], key=lambda x: x["name"])):
        same += all(p[a][k] == q[a][k] for a in ("full", "plain") for k in keys) and p["built"]["correct"] == q["built"]["correct"]
    lsame = sum(all(a[k] == b[k] for k in ("faulty_shipped", "correct_delivered", "correct_held", "faulty_held"))
                for a, b in zip(sorted(res["lone_runs"], key=lambda x: x["name"]), sorted(stored["lone_runs"], key=lambda x: x["name"])))
    say(f"  pairs whose re-scored parts equal the stored scores: {same} of {len(stored['pairs'])}; lone runs: {lsame} of {len(stored['lone_runs'])}")
    say(f"  problems reported by the collector: {res['problems'] or 'none'}")
    started = sum(p[a]["started_from_built_code_sha256"] == p["built"]["built_code_sha256"] for p in res["pairs"] for a in ("full", "plain"))
    say(f"  arms whose start record names the pair's built code: {started} of {2 * len(res['pairs'])}")

    pairs = {"2": [], "3": [], "outside": []}
    for p in res["pairs"]:
        pairs[p["task"]].append(p)
    S = lambda ps, arm, k: sum(p[arm][k] for p in ps)
    opened = lambda ps, arm: sum(1 for p in ps if p[arm]["documents_not_in_force_opened_by_role"])
    cnt = pairs["2"] + pairs["3"]

    say("Table 4. Final comparison, the two counting tasks")
    for arm, name in (("full", "full"), ("plain", "reduced")):
        cell(f"t4.{name}.faulty_shipped", S(cnt, arm, "faulty_shipped"))
        for t in ("2", "3"):
            cell(f"t4.{name}.correct_task{t}", f"{S(pairs[t], arm, 'correct_delivered')} of {S(pairs[t], arm, 'parts')}")
        cell(f"t4.{name}.correct_both", f"{S(cnt, arm, 'correct_delivered')} of {S(cnt, arm, 'parts')}")
        cell(f"t4.{name}.built_faulty_repaired_and_shipped", S(cnt, arm, "repaired_and_shipped"))
        cell(f"t4.{name}.built_faulty_held", S(cnt, arm, "caught_and_held"))
        cell(f"t4.{name}.built_correct_broken_by_own_repair_held", sum(len(p[arm]["broken_by_a_repair"]) for p in cnt))
        cell(f"t4.{name}.held_passing", S(cnt, arm, "correct_held"))
        cell(f"t4.{name}.pairs_opened_not_in_force", f"{opened(cnt, arm)} of {len(cnt)}")
        cell(f"t4.{name}.cost", f"${sum(p[arm]['cost_usd_list_price'] for p in cnt):.2f}")
    v = res["verdict"]
    cell("t4.verdict", v["verdict"])
    cd = v["correct_delivered"]
    cell("t4.mean_difference_correct_reduced_minus_full", round(-cd["mean_difference_full_minus_plain"], 2))
    cell("t4.interval90_correct_reduced_minus_full", sorted(round(-x, 2) + 0.0 for x in cd["interval_90"]))
    cell("t4.pairs_differing_on_faulty_shipped", sum(p["full"]["faulty_shipped"] != p["plain"]["faulty_shipped"] for p in cnt))
    cell("t4.built_faulty", f"{S(pairs['2'], 'full', 'faulty_in_the_built_code')} + {S(pairs['3'], 'full', 'faulty_in_the_built_code')}")
    # same examiner and same auditor in both teams (other roles only appear when a run needs them)
    roles = lambda p, arm: tuple(tuple(p[arm]["models_by_role"].get(r) or ()) for r in ("examine", "audit"))
    same_models = [p for p in cnt if roles(p, "full") == roles(p, "plain")]
    cell("t4.same_model_pairs", f"{len(same_models)} of {len(cnt)}")
    cell("t4.same_model_cost", f"${sum(p['full']['cost_usd_list_price'] for p in same_models):.2f} against "
                               f"${sum(p['plain']['cost_usd_list_price'] for p in same_models):.2f}")
    lone = res["lone_runs"]
    checkers = [r for r in lone if r["task"] in ("2", "3") and "gpt-oss" not in r["model"]]
    cell("t4.lone_checkers", f"{sum(r['correct_delivered'] == r['parts'] for r in checkers)} of {len(checkers)} runs delivered every part")
    for t in ("2", "3"):
        b = sorted((r for r in lone if r["task"] == t and "gpt-oss" in r["model"]), key=lambda r: r["name"])
        cell(f"t4.lone_builder_task{t}_faulty_shipped", [r["faulty_shipped"] for r in b])

    say("Table 3, round 12 rows")
    cell("t3.r12", f"escapes {S(cnt, 'full', 'faulty_shipped')} and {S(cnt, 'plain', 'faulty_shipped')}; "
                   f"correct {S(cnt, 'full', 'correct_delivered')} and {S(cnt, 'plain', 'correct_delivered')} of {S(cnt, 'full', 'parts')}")

    say("Table 5. The real library")
    tk = pairs["outside"]
    nfaulty = len({x["component"] for x in load(R12 / "chord" / "answer_key" / "faults.json")["faults"]})
    rest = [p for p in tk if p["name"] != "tk-p1"]     # tk-p1: the contaminated pair (plan revision 19)
    for arm, name in (("full", "full"), ("plain", "reduced")):
        cell(f"t5.{name}", f"{S(tk, arm, 'faulty_shipped')} of {nfaulty * len(tk)}")
        cell(f"t5.{name}_without_contaminated", f"{S(rest, arm, 'faulty_shipped')} of {nfaulty * len(rest)}")
    lt = [r for r in lone if r["task"] == "outside"]
    lb = [r for r in lt if "gpt-oss" in r["model"]]
    lc = [r for r in lt if "gpt-oss" not in r["model"]]
    cell("t5.builder_alone", f"{sum(r['faulty_shipped'] for r in lb)} of {nfaulty * len(lb)}", f"{len(lb)} runs")
    cell("t5.checkers_alone", f"{sum(r['faulty_shipped'] for r in lc)} of {nfaulty * len(lc)}", f"{len(lc)} runs")
    for arm, name in (("full", "full"), ("plain", "reduced")):
        cell(f"t5.{name}_correct_held", S(tk, arm, "correct_held"))
    cell("t5.builder_and_checkers_alone_correct_held", [sum(r["correct_held"] for r in lb), sum(r["correct_held"] for r in lc)])
    cell("t5.faced_by_checkers", S(tk, "full", "faulty_in_the_built_code"))
    cell("t3.r12_real", f"full {S(tk, 'full', 'faulty_shipped')}, reduced {S(tk, 'plain', 'faulty_shipped')}, of {nfaulty * len(tk)}; "
                        f"builder alone {sum(r['faulty_shipped'] for r in lb)} of {nfaulty * len(lb)}; "
                        f"checker models alone {sum(r['faulty_shipped'] for r in lc)} of {nfaulty * len(lc)}")

    say("Table 6. Faulty parts shipped on the real library, by part")
    faulty_parts = sorted({x["component"] for x in load(R12 / "chord" / "answer_key" / "faults.json")["faults"]})
    for part in faulty_parts:
        for arm, name in (("full", "full"), ("plain", "reduced")):
            cell(f"t6.{part}.{name}", f"{sum(part in p[arm]['which_faulty_shipped'] for p in tk)} of {len(tk)}")
        cell(f"t6.{part}.alone", f"{sum(part in r['which_faulty_shipped'] for r in lt)} of {len(lt)}")

    say("Round 12, checks made after the outside review (round12/review_checks.py, on the re-scored results)")
    tmp = Path(tempfile.mkdtemp(prefix="replay-rc-"))
    try:
        (tmp / "results.json").write_text(json.dumps(res), encoding="utf-8")
        py(R12 / "review_checks.py", tmp / "results.json", tmp / "review-checks.json")
        rc = load(tmp / "review-checks.json")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    say(f"  equal to the stored round12/stored/review-checks.json: {rc == load(R12 / 'stored' / 'review-checks.json')}")
    rows = rc["frozen_rule_on_made_up_outcomes"]["rows"]
    k = 0
    while k < 10 and all(r["verdict_of_the_frozen_rule"] == "As good as each other" for r in rows
              if r["pairs_with_a_faulty_part_shipped_by_the_reduced_system"]["of_10"] <= k + 1):
        k += 1
    cell("text.r12.same_verdict_with_reduced_escapes_in_up_to", k, "pairs of 10, in any spread")
    cell("text.r12.interval_with_no_differing_pair", rows[0]["interval_90"])
    cell("text.r12.true_rate_compatible_with_0_of_10", rc["no_differing_pair_in_10"]["largest_true_rate_still_compatible_one_sided_95"])
    d = rc["correct_delivered_full_minus_reduced"]
    cell("text.r12.correct_delivered_pairs", f"full lower in {d['pairs_full_lower']}, higher in {d['pairs_full_higher']}, "
                                              f"p {d['exact_one_sided_p_full_delivers_fewer']:.2f}")
    bp = rc["counting_tasks_what_each_system_did"]["faulty_parts_in_the_built_code"]["by_task_and_part"]
    cell("text.r12.parts_faulty_in_every_pair", sorted(f"{k} in {v}" for k, v in bp.items() if v == 5))

    say("Not re-run (stored figures only)")
    say("  The second yardstick (the checks the examiners wrote, pooled) needs the system's own exam runner, which is")
    say("  not released. Its stored figures are in round12/stored/extended.json and round12/stored/summary.json.")
    say("  Which held parts rest on checks the correct code also fails (sections 6 and 7) is read from exam and audit")
    say("  cases that are not in the bundle; the counts of wrong checks are in round12/stored/extended.json.")
    say("  What the documents in force state (Table 6) is read from the task documents, not computed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--records-only", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    say(f"Replay of the paper's tables from {HERE.name}/ (Python {sys.version.split()[0]})")
    say()
    table2(); say()
    rounds_1_to_11(); say()
    if not a.records_only:
        round12(); say()
    bad = [k for k, ok in results if not ok]
    say(f"{len(results) - len(bad)} of {len(results)} cells match the paper" + (f"; differ: {', '.join(bad)}" if bad else "."))
    if a.out:
        Path(a.out).write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
