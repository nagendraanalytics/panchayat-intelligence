from app.db.connection import tenant_cursor
from app.agents.state import AgentState

def assessment_node(state: AgentState):
    gp = state.get("gp_code", "")
    if not gp:
        state["assessment_data"] = {"error": "no gp_code"}
        return state
    with tenant_cursor(state["tenant_id"]) as cur:
        cur.execute("""
            SELECT cycle_year, status_composite, performance_composite, class_band, quadrant
            FROM gp_score WHERE gp_code = %s ORDER BY cycle_year DESC LIMIT 1
        """, (gp,))
        row = cur.fetchone()
    state["assessment_data"] = {"score": row}
    state["trace"] = state.get("trace", []) + [{"node": "assessment"}]
    return state