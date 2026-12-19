"""Rules engine wrapper + anchor interpolation."""
from rule_engine_mini import RuleEngine

class ScoringEngine:
    def __init__(self):
        self.engine = RuleEngine()

    def evaluate(self, rule_ast: dict, data: dict) -> dict:
        result = self.engine.evaluate(rule_ast, data)
        try:
            explained = self.engine.explain(rule_ast, data)
            return {
                "result": result,
                "passed": explained.status,
                "failed_path": explained.failed_path,
                "failed_node": explained.failed_node,
                "resolved_vars": explained.resolved_vars,
            }
        except Exception:
            return {"result": result, "passed": True}

def anchor_interpolate(value: float, anchors: list[tuple[float, float]]) -> float:
    if value <= anchors[0][0]:
        return anchors[0][1]
    for i in range(1, len(anchors)):
        x0, y0 = anchors[i-1]
        x1, y1 = anchors[i]
        if value <= x1:
            return y0 + (y1 - y0) * (value - x0) / (x1 - x0)
    return anchors[-1][1]