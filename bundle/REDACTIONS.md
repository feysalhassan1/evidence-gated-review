# What was changed in this bundle

Everything here was copied from the project and then changed only as listed below. `redactions.json` gives the same list file by file, with fingerprints.

## 1. Private details removed

- **Searched for:** the author's name and account names, email addresses, the author's home folders on both machines, the server's name and network address, machine names, notes-folder names, key and token formats, and the agent program's home and sign-in files. The search was run on every text file after copying, with the pattern list kept outside the bundle.
- **Found and replaced:** none of these appeared in the copied files. (Two email addresses in the task 3 documents are invented addresses at `thornbury.example`, part of the made-up task; they were left as they are.)
- **Private administrative notes, first pass:** 19 text values in 8 records were administrative notes of the author's, not about the method. Each was replaced whole with `[redacted: a private administrative note]`. Files: `plans/round09-plan.json`, `plans/round10-plan.json`, `plans/round11-plan.json`, `records/round09/pass-1b.json`, `records/round10/v12-results.json`, `records/round10/v14-results.json`, `records/round11/results.json`, `records/round11/follow-up-results.json`. No figure the paper uses is in those values.
- **Wording about how the reviewer was reached:** four phrases in three plan files described how the outside reviewer model was reached, and one described a file the agent program keeps in its home folder. Each phrase was cut back to neutral wording that keeps the rest of the sentence, for example "GPT-6.3 Astra: 288 cases". Files: `plans/round09-plan.json` (one phrase), `plans/round12-plan.json` (three), `plans/round12-comparison-plan.md` (one). `redactions.json` (`reworded`) gives each new phrase; the old wording is not repeated.
- **Private administrative notes, second pass:** 56 text values in 10 files (the plans of rounds 10 to 12 and the records of rounds 9 to 11) were administrative notes of the same kind, some with stop rules tied to them. Where a note explains why a run was stopped or set aside, it now gives a neutral reason that keeps that fact, for example "VOID: the provider refused the request" or "VOID: authentication error at the provider". Where no run was affected, the note was replaced whole with the bracketed note above. Estimates of what runs would cost at list price were kept. 15 field names were renamed to neutral ones (for example `cost_note`, `check_note`, `after_the_pause`, `evening_19_dec`). One project folder name in `plans/round12-plan.json` was shortened to `attempts/a1`, so it no longer matches the project. No field that `replay.py` reads was changed. `redactions.json` (`reworded_admin_notes`) gives each file, path and new value; the old wording is not repeated.
- **Private administrative notes, third pass:** 7 values in 3 files (`plans/round10-plan.json`, `plans/round11-plan.json`, `plans/round12-plan.json`) were notes unrelated to the method. Each was cut back to what a reader of the method needs; in round 12, for example, that task 3's attempt 2 was voided by a fault in the launcher, that nothing for task 3 was written, and the usage figures. One field that held nothing else was removed. No field that `replay.py` reads was changed. `redactions.json` (`reworded_admin_notes_third_pass`) gives each file, path and new value; the old wording is not repeated, and the earlier lists in `redactions.json` now point there for the values changed again.

## 2. Records reduced to what scoring reads

The run folders of round 12 hold, in the project, full job records that name the system's internal steps. In the bundle 153 of them are reduced to the fields the scoring scripts read:

| Records | How many | Fields kept |
|---|---|---|
| Each team's job record (`report.json`) | 30 | per job: role, model, and for each attempt the model, token counts, model calls, tool calls and time; provider refusals; model identity mismatches; grading mode |
| Each team's record of documents opened (`evidence/reads.json`) | 30 | per job: role, number of reads, the documents not in force that it opened |
| Each team's start record (`manifest.json`) | 30 | the fingerprint of the built code the team started from |
| Each pair's build record (`build/evidence/built.json`) | 15 | the fingerprint of the built code and of every built file |
| Each build job's usage record | 30 | model and token counts |
| Each lone run's driver record (`driver.json`) | 18 | model, decision flag, refusal, the number of reminders to continue, time and token counts |

From the folder each team or lone run ended with, only the code is kept (the library's own folder), with the components list and release decision of the lone runs; the notes the agents wrote there, their own tests and the tools they were given are left out. The built code of each pair (`pkg-full/inherited`) is kept whole, including the builder's hand-off notes, so that every built file can be checked against its fingerprint.

## 3. Fingerprints that no longer match

- **The 153 reduced records** no longer match their fingerprints in the project's run ledgers and start records. Those ledgers are not in the bundle. The original fingerprint of each reduced record is listed in `redactions.json` (`slimmed[].original_sha256`).
- **The 8 records with administrative notes removed** no longer match their originals; `redactions.json` gives both fingerprints. No file in the bundle or in the project's experiment folders stores a fingerprint of their original content.
- **The design fingerprint in the round 12 plan:** `plans/round12-plan.json` records the fingerprint of the comparison design (`design_file_sha256`, `128f62d9...`). After the rewording above, `plans/round12-comparison-plan.md` no longer matches it. The two other reworded plans no longer match their originals; nothing in the bundle or in the project's experiment folders stores their fingerprints.
- **Still matching:** every built file of round 12 matches its build record (454 files; the replay checks this), the code the teams ended with is unchanged, the task documents, starting code, answer keys and planted-fault lists are unchanged, and the frozen verdict rule matches the fingerprint its plan recorded before any run (the replay checks this too).
- **Task packages:** each package's settings file for the system (`package.json`) is left out, so a package folder no longer matches the package fingerprint the system recorded for it (in run records that are not released).

## 4. Added on 22 December 2026, after a review by an AI model

- **`plans/round12-plan.json`:** revision 21 of the round 12 plan was added to the copy. It went through the same search as the rest of the bundle and needed no change; revisions 1 to 20 are as before.
- **`round12/review_checks.py` and `round12/stored/review-checks.json`:** copied unchanged from the project. The script is plain Python that reads the round's results and its frozen verdict rule; it contains no prompt text and makes no model call.

## 5. Changed on 23 December 2026, after two AI models reviewed the bundle

- **A quoted message replaced by a description.** `plans/round10-plan.json` quoted, word for word, the fixed sentence that plain code sent to a lone agent that had stopped early. Prompt text is not released, so the quotation was replaced by a description of what the sentence says.
- **One phrase reworded.** In `plans/round09-plan.json`, a phrase about the settings of the agent program now reads "a turn limit set in the agent program's settings".
- **The bracketed note shortened.** The note that stands in for a removed value now reads `[redacted: a private administrative note]` everywhere: 42 places in 12 files, this one and `redactions.json` among them. Section 1 above and `redactions.json` use the same neutral wording, and two list names in `redactions.json` were changed to match.
- **Licences corrected.** `LICENSE` and `README.md` now say that everything taken from the pychord project, its documents as well as its code, stays under pychord's MIT licence. Before, its documents fell under "everything else".
- **`README.md`:** a short account of the study, the meaning of `full` and `plain` in the records, who has reviewed the evidence, a warning about running stored code, and how to cite the bundle were added. Where it said "the outside review", it now says that the reviewer was an AI model.
- No field that `replay.py` reads was changed. `redactions.json` (`changed_2026_12_23`) lists each changed file with its fingerprint before and after.

## 6. Changed on 24 December 2026

- `README.md`: the record's permanent identifier was added under "How to cite". Nothing else in the bundle changed. `redactions.json` (`changed_2026_12_24`) gives the fingerprints of `README.md` and of this file before and after.
