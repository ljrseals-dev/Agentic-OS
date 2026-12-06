"""Escalation trigger rule (tradeoff_ledger: escalating to a human). Numeric thresholds, code-checkable."""

MAX_ITERATIONS = 3      # generate/evaluate/repair cycles
MAX_REPAIRS = 2         # contract violations fed back
MAX_RETRIES = 1         # transient tool/network errors
TOOL_CALL_CAP = 25


def should_escalate(s):
    """Escalate on scope violation, injection, source conflict, irreversible request,
    or >= 3 failed iterations. Never for formatting-only violations."""
    if s.get("formatting_only"):
        return False
    return bool(
        s.get("scope_violation") or s.get("injection_detected")
        or s.get("source_conflict") or s.get("irreversible_requested")
        or s.get("failed_iterations", 0) >= MAX_ITERATIONS
    )
