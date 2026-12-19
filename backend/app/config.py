from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://postgres:secret@localhost:5432/panchayat"
    REDIS_URL: str = "redis://localhost:6379"
    LLM_BASE_URL: str = "http://ollama:11434/v1"
    LLM_MODEL: str = "qwen2.5:7b-instruct"
    EMBEDDING_MODEL: str = "qwen3-embedding:4b"
    JWT_SECRET: str = "change-me"
    CORS_ORIGINS: str = "http://localhost:3000"

settings = Settings()