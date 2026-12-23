# scorekit

A small kit for scoring experiments on checking pipelines, such as a chain of AI agents that builds code and a set of checks that decides what ships. It does three things:

1. **Scores one run in four boxes.** Each part ends as shipped and correct, shipped and faulty (an escape), held and faulty, or held but correct. A part is faulty if it fails at least one of its hidden checks. Held work never counts as delivered.
2. **Fixes the verdict rule before any run.** You write the comparison plan as a JSON file and freeze it. Freezing records the plan's SHA-256 fingerprint and the time in `PLAN.json.lock.json`. The verdict command refuses to run if the plan was never frozen or has changed since.
3. **Compares two set-ups on paired results.** Each pair runs both set-ups on the same input. The kit gives:
   - the mean improvement on the primary measure (averaged within each stratum, then across strata);
   - a one-sided sign-flip test (exact up to 16 pairs, otherwise a seeded sample of sign patterns);
   - percentile intervals from resampling pairs within each stratum;
   - a guardrail measure that blocks a "better" verdict bought with too much lost work;
   - a verdict: "A better", "B better", "As good as each other" or "Inconclusive".

Python 3.8 or later, standard library only. No model calls and no network.

**What it is not.** It does not check code, run agents, or decide what ships. It scores decisions that something else made. It does not make software safe, and a verdict from it is a statement about one rule applied to one set of pairs.

## Use

```
python scorekit.py score  example/run.json
python scorekit.py freeze example/plan.json        # once, before any run
python scorekit.py verdict example/plan.json example/pairs.json
python -m unittest discover -s tests               # 15 tests
```

## Inputs

**One run** (`score`): the release decision for each part, and the result of each hidden check (`true` means passed).

```json
{"decisions": {"parser": "ship", "rounding": "hold"},
 "checks":    {"parser": [true, true], "rounding": [false, true]}}
```

**The plan** (`freeze`, then `verdict`):

| Field | Meaning |
|---|---|
| `arms` | The two set-ups, A then B. Positive numbers in the output mean A did better. |
| `strata`, `pairs_per_stratum` | For example tasks, and how many pairs each must have. A missing or extra pair gives no verdict. |
| `primary` | The measure that decides, its direction, and `margin`: the largest difference that still counts as "as good as each other". |
| `guardrail` | A second measure, with its own `margin`, and `max_loss`: A cannot be called better if the interval says it may lose more than this on the guardrail (and the same for B). |
| `alpha` | The level for the one-sided test |
| `equivalence_level` | The interval used for "as good as each other": both ends of the primary and guardrail intervals must lie at or inside their margins |
| `guardrail_level` | The interval used for the guardrail |
| `resamples`, `seed` | For the intervals (and for the test, above 16 pairs) |
| `max_exact_pairs` | Optional; default 16 |

**Pairs** (`verdict`): one entry per pair, with each arm's values for the measures the plan names.

```json
{"stratum": "task-x", "pair": 1,
 "two-checkers": {"shipped_faulty": 0, "delivered": 9},
 "one-checker":  {"shipped_faulty": 1, "delivered": 9}}
```

## The example

`example/` holds a made-up plan, a made-up run and eight made-up pairs. None of it comes from a real experiment. The plan was frozen once, and its lock file is included.

- `score example/run.json` gives 2 shipped and correct, 1 escape, 1 held and faulty, and 1 held but correct, so 2 delivered.
- `verdict` gives "two-checkers better": mean improvement 0.75 faulty parts a pair, one-sided p = 0.0312 (exact), 90% interval 0.375 to 1.125, and no change on the guardrail.

## How the verdict is decided

| Verdict | When |
|---|---|
| **A better** | The mean improvement on the primary measure favours A, the one-sided test is below `alpha`, and the lower end of the guardrail interval is above `-max_loss`. "B better" is the mirror image. |
| **..., but by less than the practical margin** | Added when one set-up is better and the two also meet the "as good as each other" test. |
| **As good as each other** | Both intervals (primary and guardrail, at `equivalence_level`) lie at or inside their margins. |
| **Inconclusive** | Anything else. |

With few pairs the intervals are rough. That is a reason to fix the margins and the number of pairs before the first run, not after.

## Licence

MIT licence; the text is in `LICENSE`. Copyright (c) 2026 Feysal Hassan.

## The paper

The kit goes with the paper *Evidence-Gated Review of AI-Generated Code: A Twelve-Round Study of Independent Checking, Document Controls and Release Decisions* by Feysal Hassan. The paper is not included here. The kit is distributed together with the paper's evidence bundle.
