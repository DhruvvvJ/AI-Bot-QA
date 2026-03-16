from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env")
    
    groq_api_key: str
    groq_model: str = "llama-3.3-70b-versatile"#"llama3-70b-8192"#"llama-3.1-8b-instant"
    chunk_size: int = 1000
    chunk_overlap: int = 200
    max_retrieval_docs: int = 4


@lru_cache
def get_settings() -> Settings:
    return Settings()