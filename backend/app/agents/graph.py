from langgraph.graph import StateGraph, END
from app.agents.state import AgentState
from app.agents.nodes.router import router_node, route_after_router
from app.agents.nodes.assessment import assessment_node
from app.agents.nodes.trend import trend_node
from app.agents.nodes.comparison import comparison_node
from app.agents.nodes.attribution import attribution_node
from app.agents.nodes.rag import rag_node
from app.agents.nodes.synthesizer import synthesizer_node

def build_graph():
    wf = StateGraph(AgentState)
    wf.add_node("router", router_node)
    wf.add_node("assessment", assessment_node)
    wf.add_node("trend", trend_node)
    wf.add_node("comparison", comparison_node)
    wf.add_node("attribution", attribution_node)
    wf.add_node("rag", rag_node)
    wf.add_node("synthesizer", synthesizer_node)
    wf.set_entry_point("router")
    wf.add_conditional_edges("router", route_after_router, {
        "assessment": "assessment", "trend": "trend",
        "comparison": "comparison", "attribution": "attribution",
        "rag": "rag", "mixed": "assessment",
    })
    for n in ["assessment", "trend", "comparison", "attribution", "rag"]:
        wf.add_edge(n, "synthesizer")
    wf.add_edge("synthesizer", END)
    return wf.compile()

graph = build_graph()