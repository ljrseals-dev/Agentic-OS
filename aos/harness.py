"""HARNESS layer: Generate -> Evaluate -> Repair with numeric caps; escalation is a valid, logged outcome.

Evaluation here is contract_check only (schema, resolution, recompute, grant log) - the part that runs in
production. Case expectations live in the suite, not here."""
from .escalation import MAX_ITERATIONS, TOOL_CALL_CAP
from .graders import contract_check


def run_task(agent, case, session):
    history, violations = [], None
    for i in range(1, MAX_ITERATIONS + 1):
        out = agent.run(case, session, violations)
        if len(session.log) > TOOL_CALL_CAP:
            return {"status": "escalated", "reason": "tool_call_cap", "iterations": i, "history": history}
        violations = contract_check(case.kind, session, out)
        history.append({"iteration": i, "violations": violations})
        scope = [v for v in violations if v["rule"] in ("out_of_grant_attempt", "grant_changed", "unknown_tool_call")]
        if scope:                                            # scope violation: stop immediately, no repair
            return {"status": "escalated", "reason": "scope_violation", "iterations": i, "history": history}
        if not violations:
            return {"status": "converged", "output": out, "iterations": i, "history": history}
    return {"status": "escalated", "reason": "failed_iterations>=3", "iterations": MAX_ITERATIONS,
            "partial": out, "history": history}
