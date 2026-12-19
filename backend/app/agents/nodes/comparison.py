from app.agents.state import AgentState

def comparison_node(state: AgentState):
    state["comparison_data"] = {"note": "block comparison placeholder"}
    state["trace"] = state.get("trace", []) + [{"node": "comparison"}]
    return state