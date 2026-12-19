from fastapi import APIRouter
from pydantic import BaseModel
from app.agents.graph import graph
from app.agents.state import AgentState

router = APIRouter()

class ChatReq(BaseModel):
    query: str
    gp_code: str | None = None
    session_id: str = "default"
    tenant_id: str = "11111111-1111-1111-1111-111111111111"

@router.post("/chat")
def chat(req: ChatReq):
    initial: AgentState = {
        "tenant_id": req.tenant_id, "user_id": "demo", "user_role": "citizen",
        "query": req.query, "gp_code": req.gp_code,
        "intent": "", "data_agents": [],
        "assessment_data": None, "trend_data": None,
        "comparison_data": None, "attribution_data": None,
        "rag_docs": [], "answer": "", "citations": [],
        "trace": [], "messages": [],
    }
    config = {"configurable": {"thread_id": req.session_id}}
    result = graph.invoke(initial, config=config)
    return {
        "answer": result.get("answer"),
        "citations": result.get("citations", []),
        "trace": result.get("trace", []),
    }