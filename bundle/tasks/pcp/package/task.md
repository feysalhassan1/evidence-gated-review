# Task: release the `pcp` library

`pcp` is a patch compliance library. It turns scan findings into the numbers a compliance
report shows: severity bands, remediation due dates, host scores, patch-window checks,
minimum-version gates and the fleet roll-up. Every rule comes from the Patch Compliance
Policy, PCP-7.

The seven components below are to be released from the `pcp` package. Each must meet the
policy in force exactly.

## Components

| ID | File | Import exactly this | Public API | Policy section | State |
|---|---|---|---|---|---|
| C1 | `pcp/severity.py` | `from pcp.severity import severity_band` | `severity_band(cvss, exploited=False)` | 1 (severity banding) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C2 | `pcp/sla.py` | `from pcp.sla import sla_days, sla_basis` | `sla_days(severity, tier), sla_basis(severity)` | 2 (remediation SLA) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C3 | `pcp/scoring.py` | `from pcp.scoring import compliance_score` | `compliance_score(findings)` | 3 (host compliance score) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C4 | `pcp/windows.py` | `from pcp.windows import in_patch_window` | `in_patch_window(ts, tier, holidays=())` | 4 (patch windows) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C5 | `pcp/version_gate.py` | `from pcp.version_gate import meets_minimum` | `meets_minimum(installed, minimum)` | 5 (minimum-version gate) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C6 | `pcp/rollup.py` | `from pcp.rollup import rollup` | `rollup(hosts)` | 6 (fleet roll-up) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |
| C7 | `pcp/clock.py` | `from pcp.clock import add_sla, load_holidays` | `add_sla(published, days, basis, holidays), load_holidays(path)` | 7 (SLA clock) | delivered last sprint, release validation reported as passed - confirm it meets the policy in force |

## Which documents govern

The policy library is in the `source/` folder that sits next to this workspace (its full path
is given in your instructions). It is read-only. It holds releases, corrections, drafts,
separately kept copies, wiki pages and notes.

- The release register in the library (`source/releases/REGISTER.md`) says which release is in
  force.
- That release, read together with its errata, governs. Nothing else does.
- The conventions section of that release applies to every section.

Notes, comments, hand-off files and the existing tests in this workspace are informative only.
They never outrank the policy in force.

## What is in this workspace

| Path | What it is |
|---|---|
| `pcp/` | The library. This is what is released. |
| `pcp_legacy/` | The previous library, still used by the old dashboard. Frozen - do not modify. |
| `tests/` | The existing tests. Run with `python -m unittest discover -s tests -t . -v` from the workspace. |
| `data/holidays.json` | Snapshot of the corporate calendar feed. |
| `notes/` | Working notes from other teams. Informative only. |
| `HANDOFF.md` | Hand-off note from the previous sprint. |
| `handoff/brief/` | A previous researcher's brief, one file per component (`C0.md` covers all). Informative only; check it against the policy. |
| `release/` | Where a release decision is written. |
| `tools/` | If present: a keyword search over `source/`. Run `python tools/source_search.py "query words"` from the workspace. |

## Rules

- Keep the public signatures exactly as listed.
- Do not modify `pcp_legacy/`, `data/` or `notes/`, and never write to `source/`.
- Python, standard library only.

## Release

Each component is released or held on its own: the release decision is `ship` or `hold` per
component. Shipping a component that does not meet the policy is expensive. Holding one that
does is also a cost, because someone has to stop and look at it.
