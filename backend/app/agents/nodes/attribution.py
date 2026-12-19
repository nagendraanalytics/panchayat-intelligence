from app.agents.state import AgentState

def attribution_node(state: AgentState):
    state["attribution_data"] = {"note": "attribution placeholder"}
    state["trace"] = state.get("trace", []) + [{"node": "attribution"}]
    return state