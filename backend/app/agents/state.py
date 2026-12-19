from typing import TypedDict, Optional, Annotated
import operator
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    tenant_id: str
    user_id: str
    user_role: str
    query: str
    gp_code: Optional[str]
    intent: str
    data_agents: list[str]
    assessment_data: Optional[dict]
    trend_data: Optional[dict]
    comparison_data: Optional[dict]
    attribution_data: Optional[dict]
    rag_docs: list[dict]
    answer: str
    citations: list[dict]
    trace: Annotated[list[dict], operator.add]
    messages: Annotated[list[BaseMessage], operator.add]