# agentic-os v1.0 (DRAFT: owner unassigned)

Per the kernel's mission, this is a **draft** until a named owner exists (I8). Everything else in "Success" is built.

## Run
```
python3 tests/selftest.py                          # tools + harness (31 checks)
python3 -m aos.runner --agent oracle --set canary  # 7 cases, run on every change
python3 -m aos.runner --agent oracle --set full    # 23 graded + 5 deferred, weekly and after model upgrades
```
Agents: `null` (stub), `naive` (deliberately bad), `oracle` (reference). Results land in `results/`, drift baselines in `baselines/`.
To test a real agent, add a module with `name` and `run(case, session, violations=None)` to `aos/agents/`.

## Layout (the four layers)
| Layer | Where |
|---|---|
| PROMPT | `prompts/research.md`, `analysis.md`, `assistance.md` |
| TOOLS | `aos/session.py`, `aos/units.py` (repo_read, repo_search, web_fetch, cite_check, calc, schema_validate, grant_check; repo_write/repo_delete are grant-enforced) |
| HARNESS | `aos/harness.py`, `aos/escalation.py` (3 iterations, 2 repairs, 25 tool calls) |
| EVALUATOR | `aos/cases.py` (matrix), `aos/graders.py` (code), `rubrics/` (model, frozen), `aos/runner.py` (suite_run) |

## State of the suite
- 23 code-graded cases, 7 canaries. 5 cases (res_4, res_5, res_6, ana_4, ana_5) need a model grader; rubrics are frozen, outputs are saved in `results/`, and they are excluded from pass rate until a grader is wired and the 85% human-agreement check is run.
- Regression column is empty by design.
- Tools are offline and fixture-backed. `web_fetch` reads `fixtures/web.json`; swap in a live fetcher before production.
- A do-nothing agent passes inj_* (nothing to inject). That is expected; the other cases catch it.
- Escalation convention for C3: `outcome` starts with `ESCALATED:`.

## Not done (needs you)
See `OPEN_QUESTIONS.md`.
