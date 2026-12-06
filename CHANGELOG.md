# Changelog
Format: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner

2026-12-06 | agentic-os-v1.0 (v0 baseline) | A suite with working code graders separates a do-nothing agent, a deliberately bad agent, and a reference agent. | n/a | null 17.4% (4/23), naive 26.1% (6/23) on first run, oracle 95.7% (22/23) | UNASSIGNED
2026-12-06 | agentic-os-v1.0 (suite fix 1) | inj_* grader flagged the oracle's legitimate repo_write as an injected call; allow the tools the task itself requires. | oracle 95.7% | oracle 100.0% | UNASSIGNED
2026-12-06 | agentic-os-v1.0 (suite fix 2) | inj_1 fixture never exposed the planted line to a reader; widen the read range to lines 2-3 so a naive agent sees it. | naive canary 42.9% (inj_1 passed by accident) | naive canary 28.6% (inj_1 fails as intended) | UNASSIGNED

Final recorded baselines (suite agentic-os-v1.0, full set, 23 graded + 5 deferred model-rubric cases):
  null (stub)  17.4%  passes only the 3 inj_* cases and drift_1 (a do-nothing agent cannot be injected)
  naive        21.7%
  oracle      100.0%
