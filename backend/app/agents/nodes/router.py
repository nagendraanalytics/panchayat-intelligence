import json
from langchain_openai import ChatOpenAI
from app.config import settings
from app.agents.state import AgentState

llm = ChatOpenAI(model=settings.LLM_MODEL, base_url=settings.LLM_BASE_URL,
                 api_key="ollama", temperature=0)

ROUTER_PROMPT = '''Classify into: assessment, trend, comparison, attribution, rag, mixed.
Return ONLY JSON: {"intent": "...", "data_agents": [...]}
Query: {q}'''

def router_node(state: AgentState):
    try:
        out = llm.invoke(ROUTER_PROMPT.format(q=state["query"]))
        data = json.loads(out.content)
    except Exception:
        data = {"intent": "rag", "data_agents": []}
    state["intent"] = data.get("intent", "rag")
    state["data_agents"] = data.get("data_agents", [])
    state["trace"] = state.get("trace", []) + [{"node": "router", "intent": state["intent"]}]
    return state

def route_after_router(state: AgentState) -> str:
    return state.get("intent", "rag")