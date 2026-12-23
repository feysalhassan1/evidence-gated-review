# Evidence bundle for *Evidence-Gated Review of AI-Generated Code*

This folder holds the evidence for the paper *Evidence-Gated Review of AI-Generated Code: A Twelve-Round Study of Independent Checking, Document Controls and Release Decisions* by Feysal Hassan. The paper itself is not included here. From this folder alone, a reader can rebuild Tables 2 to 6 of the paper, except the column of Table 6 that quotes the task documents, along with those figures in its text that come from stored records.

**Licences:** the records and documents written for this study are under CC BY 4.0, its Python files under the MIT licence, and everything taken from the pychord project, code and documents alike, under pychord's own MIT licence. See "Licences" below and `LICENSE`.

## What the study is

The study tests a checking system for code written by AI models. A builder model writes the code. An examiner model writes test cases from the task's documents without seeing the code. A second checker, of a different model family, reads the finished code against the documents. A part is shipped only when the exam and the second check agree, and a faulty part gets a repair and a fresh check.

Twelve rounds were run. Most used small Python libraries written for the study, with faults planted on purpose, and every part was scored afterwards by hidden checks; round 8 instead put questions about one task's documents to small models. Rounds 1 to 10 developed the system, round 11 tested it on a task written after it was frozen, and round 12 compared two versions of it pair by pair, with five further pairs on a real library, pychord.

**Names in the records.** In round 12, `full` is the full system. `plain` is the same system with two of its controls switched off: the grade registry and the document controls. Both versions have the blind exam, the second checker of a different model family, the repair with a fresh check and the coded release rule. `plain` is a label kept from the plan; it does not mean a team without the method.

**Who has reviewed this.** The reviews of this evidence so far were made by AI models (GPT-6.3 Astra and Claude Opus 5.6). As of 23 December 2026 no person outside the project has checked it.

## Run it

Python 3 with the standard library only (tested with Python 3.12.10 on Windows). No model is called, nothing is downloaded, and nothing outside this folder is read.

```
python -B -I replay.py                  # everything; round 12 is re-scored from code (about 2 minutes on the test machine)
python -B -I replay.py --records-only   # Table 2 and rounds 1 to 11 only (seconds)
python -B -I replay.py --out my-run.txt # also save what it prints
```

For each table cell or figure it prints the value in the paper, the value it computed, and `match` or `DIFFER`. The last line counts the matches; the exit code is 0 only if every cell matches. The values it compares against are in `expected.json`. `replay-output.txt` is the output of a run from a clean copy of this folder, made outside the project: 108 of 108 cells matched.

**Before you run it.** The replay runs Python code stored in this folder. That includes code written by AI models and code with faults planted on purpose. Run it on a machine or in an environment you can throw away. The `-I` option keeps Python from loading other code; it is not a sandbox. The separate scoring kit is not needed for the replay.

## What the replay does

| Paper table | How it is rebuilt |
|---|---|
| Table 2, tasks | Parts, planted faults and hidden checks are counted from the task packages and answer keys, and each hidden suite is run on its reference code |
| Table 3, rounds 1 to 11 | Recounted from the stored scored records in `records/`. The code of those runs is not in the bundle, so these rounds are not re-scored |
| Table 3 round 12, Tables 4, 5 and 6 | Re-computed: the hidden checks are run again on the code each run ended with and on the built code; every part is re-scored with the round's own scoring scripts (`round12/collect18.py`, `measure.py`, each task's `which_faults.py`); the frozen verdict rule (`round12/verdict.py`) is applied again; the cells are added up from the re-scored parts |
| Round 11 figures in the text | Recounted from `records/round11/` (lone runs by model, team runs by builder, the second checker's findings, the repairs discarded by the document rule, the list prices) |
| Round 12 figures in the text | `round12/review_checks.py`, the checks made after a review by an AI model (Claude Opus 5.6), is run again on the re-scored results: the frozen rule on made-up outcomes, the per-pair differences in correct parts delivered, and the parts faulty in every pair; its output is compared with the stored `round12/stored/review-checks.json` |

It also checks that every built file matches the fingerprint in its pair's build record, that both teams of each pair started from that built code, that the verdict rule's fingerprint matches the one the plan recorded before any run, and that the re-scored parts equal the stored scores in `round12/stored/results.json`.

**Not rebuilt.** Three things rest on material that is not computed here. Which held parts rest on checks the correct code also fails (the "holds on wrong checks" of the paper's sections 6 and 7) is read from exam and audit cases that are not released; the counts of wrong checks are in `round12/stored/extended.json`. The column of Table 6 that says what the documents in force state is read from the task documents themselves (`round12/chord/package/source/releases/pychord-1.4.3/`: `api-chord.md` lines 49 to 51, `api-analyzer.md` line 9, `api-quality.md` line 46). The second yardstick (the checks the examiners wrote, pooled) needs the system's own exam runner; its stored figures are in `round12/stored/extended.json` and `round12/stored/summary.json`. The replay prints these as not re-run. The cost ratios in the paper's section 5 are the author's arithmetic on the list prices that the replay recounts.

## Layout

| Folder | Contents |
|---|---|
| `replay.py`, `expected.json` | The replay tool and the paper's values |
| `tasks/pcp/` | The patch-compliance library of rounds 1 to 10: the round 10 package (documents and starting code), the hidden suite with its reference code, and round 10's planted-fault list |
| `tasks/billing/` | The round 11 task (the unseen task): package, hidden suite, reference code, planted-fault list |
| `round12/task2/`, `round12/task3/`, `round12/chord/` | The round 12 tasks: package, hidden checks, reference code, planted-fault list, and each task's scoring script |
| `round12/collect18.py`, `measure.py`, `verdict.py` | Round 12's scoring scripts and its frozen verdict rule |
| `round12/review_checks.py` | The checks made on 22 December 2026 after a review by an AI model (Claude Opus 5.6); plain Python, no model call. Run it as `python -B round12/review_checks.py round12/stored/results.json OUT.json` |
| `round12/runs/` | 15 pairs and 18 lone runs. For each pair: the build record and its fingerprints, the built code, and for each team its release decisions, a reduced job record (models, roles, token counts), its record of documents opened, and the code it ended with. For each lone run: its release decision, the code it ended with and its usage figures |
| `round12/stored/` | The stored results of round 12 (`results.json`, `summary.json`, `extended.json`) and the output of the checks made after that review (`review-checks.json`) |
| `records/` | The stored scored records of rounds 1 to 11 |
| `plans/` | The plans written down beforehand, with every prediction and revision, for rounds 6 to 12; private administrative notes were removed or reworded (see `REDACTIONS.md`). The round 12 plan runs to revision 21, which corrects a statement of revision 19 about the real library |
| `redactions.json`, `REDACTIONS.md` | What was changed or reduced, and which fingerprints no longer match |
| `LICENSE` | Which files are under which licence, and the MIT licence text |
| `MANIFEST.sha256` | The SHA-256 fingerprint of every other file in this folder |

## What is left out, and why

The system's code and all prompts stay private for now; the method is described in prose in the paper. So the bundle leaves out:

- the checking system's code (the orchestration program and the harness);
- role files, prompt templates, job files and request files that carry prompt text;
- agent transcripts and session logs;
- the tools given to agents (the document search tool), and each task package's settings file for the system (`package.json`);
- the cases the examiners and auditors wrote, and the audit records, which only the system's exam runner can run;
- the run ledgers and full job records (the reduced records keep the fields scoring reads; see `REDACTIONS.md`);
- the scripts that wrote the tasks (one of them imports the system's code) and the brief and session of the model that wrote task 3;
- the pychord project's own repository folder (`.git`) and the files of its repository not needed for the task.

## How to cite

Feysal Hassan. *Evidence bundle for "Evidence-Gated Review of AI-Generated Code: A Twelve-Round Study of Independent Checking, Document Controls and Release Decisions"*. Version 1.0, 2026. Until the bundle has a permanent identifier, give the address you obtained it from.

## Licences

Copyright (c) 2026 Feysal Hassan, except the material taken from the pychord project (see "Third-party material").

| Files | Licence |
|---|---|
| Every Python file (`.py`), other than those taken from the pychord project: `replay.py`, the round 12 scoring scripts (`round12/collect18.py`, `measure.py`, `verdict.py`, `review_checks.py`, each task's `which_faults.py` and `run_tests.py`), and the code of the made-up tasks and of the runs | MIT licence. The text is in `LICENSE` |
| Everything taken from the pychord project: its code, its tests, its READMEs and change log, and the API pages made from its code comments, with the changes made to them for this study | pychord's own MIT licence, unchanged (see "Third-party material") |
| Everything else: the records, plans, the task documents written for this study, data and text files | Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/ (legal code: https://creativecommons.org/licenses/by/4.0/legalcode). Reuse is allowed, including commercially, with credit |

## Third-party material

The real library is pychord v1.4.3, under the MIT licence. Its licence text is in `round12/chord/LICENSE-pychord`, and a copy travels with the starting code in `round12/chord/package/inherited/LICENSE` and in each real-library pair's `pkg-full/inherited/LICENSE`. The MIT licence allows use, copying, modification and redistribution, provided the copyright notice and the permission notice are included with all copies or substantial portions; it comes with no warranty. Material taken from pychord is in: `round12/chord/answer_key/ref/pychord/`, `round12/chord/answer_key/test/` (the project's own tests, used as the hidden checks), `round12/chord/package/` (the starting code, the visible tests and, under `source/`, pychord's READMEs and change log and API pages made from its code comments, for several releases; `task.md`, `components.json` and `source/releases/REGISTER.md` there were written for this study), and the `pychord/` folders under `round12/runs/tk-p*/` and `round12/runs/lone-*-tk-*/`. In those copies four of the project's past bug fixes were undone on purpose, and the AI models under test then changed the code. The licence text in `round12/chord/LICENSE-pychord` applies to every one of these copies, including those in run folders that carry no licence file of their own.

All other tasks are made-up and written for this study.
