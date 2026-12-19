from app.db.connection import tenant_cursor
from app.agents.state import AgentState

def trend_node(state: AgentState):
    gp = state.get("gp_code", "")
    if not gp:
        state["trend_data"] = {"error": "no gp_code"}
        return state
    with tenant_cursor(state["tenant_id"]) as cur:
        cur.execute("""
            SELECT cycle_year, performance_composite FROM gp_score
            WHERE gp_code = %s ORDER BY cycle_year ASC
        """, (gp,))
        rows = cur.fetchall()
    state["trend_data"] = {"series": rows}
    state["trace"] = state.get("trace", []) + [{"node": "trend"}]
    return state