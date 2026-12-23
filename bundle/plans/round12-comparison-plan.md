# Plan: the full harness against a plain two-checker team

**Status:** design only, written 20 Dec 2026. Nothing has been run. Nothing runs until this plan is approved and then frozen.
**Why:** Astra 6.3 and I both said the findings should be published only after this comparison. It was reviewed by Astra twice; every change it asked for is in here.

## The question

Do the method's own rules (grading the checkers, and controlling which documents they see) do better than ordinary double-checking by two models from different families?

## In simple terms

Two teams get the same half-built, faulty code. Both teams have two inspectors and the same rule for what may leave the site. One team also has the special rules: inspectors are picked by their test grades, they are handed only the real rulebook, and the harness watches which papers they open. The other team has none of that. We count how many faulty parts each team lets out.

## The two arms

| | Full harness | Plain team |
|---|---|---|
| Who examines and who audits | Set by the grade registry: Gemma 4 31B examines and rules on disputes, GLM 5.3 Flash audits | No grades: the two checker models swap roles from pair to pair, balanced within each task |
| Documents given to checkers and repairers | Only the documents in force | The whole library |
| Labels on search results | Yes | No |
| What a job opened | Taken from the tool log and acted on: a repair or exam made after opening a document not in force is put back or distrusted | Recorded for analysis; no rule acts on it |

**The same in both arms:** the three models (gpt-oss-120b builds and repairs), the steps (exam, repair, fresh exam, rulings, audit, repair of audit findings, re-audit, decision), the tools, the limits on time and calls, the rule for keeping a repair, and the release rule (a part ships only if it passes the exam and the audit agrees). The prompts differ only in the sentences that describe the controls.

## Pairing

The weak builder's luck swamped earlier results: the same team delivered 10 and 4 parts on one task. So each run is a pair:

1. The builder stages (build, then review) run once, with the whole library and no labels.
2. The code they produce is handed, byte for byte, to both arms.
3. Each arm runs its own checking, repair and release in its own folder. Neither arm can see the other.
4. Which arm of a pair runs first is drawn at random from a fixed seed.

**What this narrows:** the test is of checking and release given the same built code, not of the harness end to end. Labels on the builder's searches are no longer tested.

## The three tasks

| Task | What it is | Role in the verdict |
|---|---|---|
| 1. The existing 16-part task | Already used. One harness fix was made after seeing runs on it | Supporting evidence only, reported separately |
| 2. A fresh made-up task | New domain, written by me after the system is frozen: 12 to 16 parts, planted faults in most, two or three correct parts that look wrong, misleading hand-off notes, a library with superseded releases, drafts and stale copies | Counts |
| 3. An outside task | A small existing open-source Python library. The faults are its own past bugs (each fix undone). The hidden checks are that project's own tests. The record is its documentation at the target release; older documentation is the superseded material | Counts |

**Choosing the outside project.** The search query, the order candidates are looked at and these criteria go into the frozen plan before I look at any candidate: pure Python; permissive licence; at least 8 documented functions each with a tested bug fix; documentation across at least 3 releases; small; preferably little known, with recent fixes. The first candidate that meets all of them is used. Every exclusion is recorded with its reason.

**Checks on every task before use:** the reference code passes every hidden check; each fault on its own fails its intended check; undoing all fixes together causes no extra failures; hidden checks and fixes never enter a run folder or the server.

## Runs

- **Pairs:** 5 per task, 15 in all. That is 15 builder runs and 30 checking runs.
- **Plain-arm roles:** within each task the two checker models examine in 2 and 3 of the 5 pairs; which gets the extra pair is drawn from the fixed seed, balanced over the tasks.
- **Lone runs:** each of the three models alone, twice, on tasks 2 and 3, to show how hard the tasks are.
- **Every run** starts in a new folder. Every job is audited for which model ran.

## What is measured, per pair and arm

Faulty parts shipped. Correct parts delivered. Correct parts held. Wrong checks written. Audit findings and wrong findings. Repairs kept, correct and discarded. Documents not in force that were opened, by role. Tokens, cost and minutes. Faults stopped from shipping are counted apart from faults repaired.

## The verdict rule

Wording follows Astra's review. It is frozen before the first run.

- **Primary measure:** faulty parts shipped. **Guardrail:** correct parts delivered.
- **What is estimated:** the average difference within a pair, full minus plain, over the 10 pairs of tasks 2 and 3, each task weighted equally.
- **Test:** a sign-flip randomisation test on the pair differences, kept within task. Pairs with no difference stay in as zeros.
- **Intervals:** resampling pairs within task (10,000 resamples, fixed seed). With five pairs per task these are approximate, and the report will say so.

| Verdict | Condition |
|---|---|
| Full harness better | It ships fewer faulty parts, one-sided p below 0.05, and the lower 95% bound for correct parts delivered is above minus 1.0 per pair |
| Plain team better | The same test in the other direction, with the same guardrail |
| As good as each other | The 90% intervals lie within plus or minus 0.5 for faulty shipped and plus or minus 1.0 for correct delivered |
| Inconclusive | Anything else, reported with the differences seen, including any lead for the plain team |

- **If "better" and "as good" both hold:** the verdict is "better, but by less than the practical margin".
- **Failed runs:** an arm refused by the provider is rerun from the same built code under a name declared beforehand. A failed builder run is redrawn.
- **Missing pairs:** no verdict unless all 5 pairs of both fresh tasks are complete.
- **Exclusions:** none after scoring.
- **Also reported:** results by task; plain-arm results split by which model examined, including the like-for-like pairs where both arms have the graded examiner; task 1 on its own.
- **Margins are not widened** to rescue a weak result.

## My predictions (final wording is frozen with the plan)

1. The full arm ships no faulty part in the 10 fresh pairs.
2. The plain arm ships at least one faulty part in at least 2 of the 10 fresh pairs, mostly where the ungraded model examines.
3. Correct parts delivered differ by less than 1 per pair on average.
4. In the plain arm a checker or repairer opens a document not in force in at least half the pairs.
5. The most likely verdict is "inconclusive", because faulty shipments will be few. I put "full harness better" at about one in three.

## Frozen before the first run

The system's version and file fingerprints; the three task packages; the prompts; the role files and the neutral registry for the plain arm; the seed and the draws made from it; the limits; the scoring scripts; this verdict rule; my predictions; the names of replacement runs.

## Checks on the system before freezing

- **Which system:** the standalone harness now being built, if it passes my checks; otherwise harness 0.8 with the outside agent program. Both arms use the same one.
- **It must support:** starting from built code with no builder stages; turning labels and the record-only library off; recording what a job opened without acting on it; an audit with no grade gate.
- **Dry run:** each arm run once with scripted agents and no model.

## Order of work

1. Check the standalone harness when its build finishes. No model calls.
2. Pick the outside project and build task 3. Needs one download.
3. Write task 2 and verify tasks 2 and 3.
4. Lone runs on tasks 2 and 3.
5. Freeze the plan file with fingerprints and predictions.
6. Run the 15 pairs.
7. Score, audit, apply the verdict rule.
8. Audit the existing results part by part and assemble the full prediction record (Astra's other two requirements; no model calls).

## Cost and time (my estimates)

| Item | Estimate |
|---|---|
| 15 builder runs and 30 checking runs | $8 to $15 at list prices |
| 12 lone runs | about $2 |
| Total on OpenRouter | $10 to $18 |
| Running time | about 11 hours, one job at a time |
| Astra reviews | not counted here |

The lower end assumes the standalone harness, which drops the outside agent program's own instructions from every call.

## What I need from you

- Approval of this plan.
- [redacted: a private administrative note]
- A yes to downloading one open-source project, which I will name with its size before downloading.

## Limits

- I write task 2 and adapt task 3; only task 3's faults and tests come from outside.
- The plain team's swapping roles stands in for how an ordinary team would pick its checkers.
- With two checker models, the examiner also rules on disputes in both arms.
- Cheap open models only.
- Ten fresh pairs may not settle it. If so, the result is reported as inconclusive.

## Review by Astra

- **First review** (`experiment/astra/astra-comparison-design-raw.md`): the comparison meets its requirement; task 1 must not carry the conclusion; balance and report the plain arm by assignment; freeze the outside-task selection; replace the verdict rule.
- **Follow-up** (`experiment/astra/astra-comparison-design-followup-raw.md`): pairing approved; margins approved; state what is estimated, how intervals are made, which verdict takes precedence, and how ties, failed runs and missing pairs are handled.
