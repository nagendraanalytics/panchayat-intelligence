# Architecture
User -> FastAPI -> Tenant middleware (RLS) -> LangGraph supervisor
  +-- assessment agent (SQL + rules engine)
  +-- trend agent (SQL)
  +-- comparison agent (SQL)
  +-- attribution agent (SQL)
  +-- rag agent (pgvector + tsvector + RRF)
  -> Qwen synthesizer -> answer + citations + rule_trace