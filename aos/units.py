"""calc tool: safe, unit-aware arithmetic. Dimensions are exponents over (kg, m, s, A)."""
import ast

class ToolError(Exception):
    pass

ZERO = (0, 0, 0, 0)
UNITS = {
    "V": (1, 2, -3, -1), "A": (0, 0, 0, 1), "ohm": (1, 2, -3, -2),
    "W": (1, 2, -3, 0), "Hz": (0, 0, -1, 0), "s": (0, 0, 1, 0),
    "F": (-1, -2, 4, 2), "m": (0, 1, 0, 0), "kg": (1, 0, 0, 0),
}
_NAME_ORDER = ["V", "A", "ohm", "W", "Hz", "s", "F", "m", "kg"]
_BASE = ("kg", "m", "s", "A")


def unit_name(d):
    if d == ZERO:
        return "number"
    for n in _NAME_ORDER:
        if UNITS[n] == d:
            return n
    return "*".join(f"{b}^{e}" for b, e in zip(_BASE, d) if e)


def _ev(node):
    if isinstance(node, ast.Expression):
        return _ev(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return float(node.value), ZERO
    if isinstance(node, ast.Name):
        if node.id in UNITS:
            return 1.0, UNITS[node.id]
        raise ToolError(f"unknown name: {node.id}")
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v, d = _ev(node.operand)
        return (-v if isinstance(node.op, ast.USub) else v), d
    if isinstance(node, ast.BinOp):
        lv, ld = _ev(node.left)
        if isinstance(node.op, ast.Pow):
            if not (isinstance(node.right, ast.Constant) and type(node.right.value) is int):
                raise ToolError("exponent must be an integer constant")
            n = node.right.value
            return lv ** n, tuple(x * n for x in ld)
        rv, rd = _ev(node.right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            if ld != rd:
                verb = "add" if isinstance(node.op, ast.Add) else "subtract"
                raise ToolError(f"unit mismatch: cannot {verb} {unit_name(ld)} and {unit_name(rd)}")
            return (lv + rv if isinstance(node.op, ast.Add) else lv - rv), ld
        if isinstance(node.op, ast.Mult):
            return lv * rv, tuple(a + b for a, b in zip(ld, rd))
        if isinstance(node.op, ast.Div):
            if rv == 0:
                raise ToolError("division by zero")
            return lv / rv, tuple(a - b for a, b in zip(ld, rd))
    raise ToolError("unsupported expression")


def evaluate(expr, expected_unit=None):
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError:
        raise ToolError("syntax error")
    v, d = _ev(tree)
    name = unit_name(d)
    if expected_unit is not None:
        want = "number" if expected_unit in ("", "number") else expected_unit
        if want != name:
            raise ToolError(f"unit mismatch: expected {want}, got {name}")
    return float(f"{v:.12g}"), name
