from app.agents.state import AgentState

def rag_node(state: AgentState):
    state["rag_docs"] = []
    state["answer"] = "RAG placeholder — implement hybrid search"
    state["trace"] = state.get("trace", []) + [{"node": "rag"}]
    return state