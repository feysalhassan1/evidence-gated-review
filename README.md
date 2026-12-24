# Checking AI-written code at every hand-off: evidence and replay

**A second AI checker read 72 parts of code already cleared at the exam stage, where the exam is written from the source documents. It found 23 of them faulty and made no wrong finding.**

That is one result from twelve rounds of tests of a checking system for code written by AI agents. This repository holds the evidence behind the paper, not the paper itself, and lets you rebuild its tables on your own machine in about two minutes, with no model call and no network.

- **Paper:** *Evidence-Gated Review of AI-Generated Code: A Twelve-Round Study of Independent Checking, Document Controls and Release Decisions*, by Feysal Hassan. The paper is not public yet. To ask for a copy, open an issue here.
- **Archived copy:** version 1.0 of these files is archived on Zenodo under a permanent identifier: https://doi.org/10.5281/zenodo.25600252

## The idea

When AI agents pass work along a chain, a mistake made early can survive every later step. The method grades each hand-off instead of trusting the chain. It starts from seven rules drawn from the author's study of isnad, the grading of chains of transmission in early Islamic hadith scholarship: know who handled the work, how they received it, and whether an independent source agrees.

Over twelve rounds the rules were developed into a checking and repair system:

- a **blind exam**, written from the source documents by a model that never sees the code;
- **compulsory agreement from a second checker** of a different model family;
- **no agent checks its own work**;
- **fingerprints** on every hand-off;
- a **hold** when checkers disagree;
- a **repair followed by a fresh check**;
- a **grade registry** that assigns checker roles;
- **controlled access to labelled documents in force**.

## What happened

| Test | Result |
|---|---|
| A task written after the system was frozen (round 11) | Six team runs shipped 58 parts, all correct, and held 38, all faulty. 32 of the 58 came from two runs whose builder had every part right when working alone |
| The same faulty starter code, models working alone | Four models shipped 37 faulty parts over seven runs and held none |
| The second checker in that round | Read 72 parts cleared at the exam stage, found 23 faulty, no wrong finding. That round had no run without the second checker, so this result is uncontrolled |
| Final paired test (round 12, 10 pairs, two made-up tasks) | The full system against the same system with two rules switched off (the grade registry and the document controls). Neither shipped a part that fails a hidden check. No difference was detected; that is not evidence that the two are equivalent |
| A real open-source library with four past bug fixes undone | The full and reduced systems shipped 9 and 5 of 15 faulty parts. Neither showed reliable protection |

## Where it fell short

- **The real library.** Both versions shipped faulty parts, including parts whose intended behaviour the library's own documents state.
- **The hidden checks are not complete.** On one made-up task, six shipped parts in each version pass the hidden checks but break a stated input rule those checks do not cover. "No faulty part shipped" means none that fails a hidden check.
- **The final test had little power.** Each checker model could solve those two tasks alone, so the two extra rules had nothing to prevent.
- **Cost.** A team run cost about five times its builder alone at list price with one builder, and roughly 90 times with a much cheaper one.
- **Held work.** The system stops parts it cannot clear. Some held parts were correct.
- **Scale.** A few models, small Python libraries, faults planted by the author in most rounds.

## Run the replay

Python 3, standard library only.

```
cd bundle
python -B -I replay.py                  # everything, about 2 minutes
python -B -I replay.py --records-only   # stored records only, seconds
```

The replay runs Python code stored in this repository, including code written by AI models and code with faults planted on purpose. Run it on a machine or in an environment you can throw away; `-I` is not a sandbox.

For each table cell it prints the paper's value, the value it computed, and `match` or `DIFFER`. From a clean copy it matched all 108 cells it checks. `bundle/README.md` explains what is recomputed, what is recounted from stored records, and what is not rebuilt.

## What is here, and what is not

- **Here:** the task packages with their planted faults, hidden checks and reference code; the stored records of every round; the plans, with each prediction written down before its round and each later correction; the verdict rule fixed before the final test; the scoring scripts; and `scorekit/`, a small tool for scoring a checking pipeline in four outcomes and comparing two set-ups pair by pair.
- **Not here:** the system's own code and its prompts. They are private for now. The paper describes the method in prose. The replay confirms the reported numbers against the stored records; it does not re-run the experiments.

## Who did what

The method, the seven rules and the question for each round are the author's. The author did the work by directing AI tools: a coding assistant wrote the tasks, the system's code and the scoring scripts to the author's instructions and ran the experiments, and the agents under test were AI models by design. Whether a part is faulty is decided by hidden test cases run by a script, not by any model's opinion. The paper's section on the author's contribution and use of AI tools gives the detail.

The reviews of this evidence so far were made by AI models. As of 23 December 2026 no person outside the project has checked it.

## Found a mistake?

Open an issue. Criticism is welcome, most of all where a number here does not match what the replay prints, or where a conclusion in the paper says more than the records show.

## Cite

```
Feysal Hassan. Evidence bundle and scoring kit for "Evidence-Gated Review of AI-Generated Code: A Twelve-Round Study of Independent Checking, Document Controls and Release Decisions". Version 1.0. Zenodo, 2026. https://doi.org/10.5281/zenodo.25600252
```

## Licence

Records and documents: CC BY 4.0. Python files, `scorekit/` included: MIT. Everything taken from the real library, its code and its documents, keeps that library's own MIT licence. See `LICENSE`.
