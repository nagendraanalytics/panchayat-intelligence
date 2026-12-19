from langchain_openai import ChatOpenAI
from app.config import settings
from app.agents.state import AgentState

llm = ChatOpenAI(model=settings.LLM_MODEL, base_url=settings.LLM_BASE_URL,
                 api_key="ollama", temperature=0.2)

def synthesizer_node(state: AgentState):
    if state.get("answer"):
        return state
    prompt = f"Question: {state['query']}\nData: {state.get('assessment_data')}"
    try:
        state["answer"] = llm.invoke(prompt).content
    except Exception as e:
        state["answer"] = f"LLM unavailable: {e}"
    return state