from langchain_groq import ChatGroq
from app.core.config import get_settings

settings = get_settings()

def get_llm(streaming: bool = False):
    return ChatGroq(
        model=settings.groq_model,
        api_key=settings.groq_api_key,
        temperature=0,
        streaming=streaming,
        max_tokens=4096
    )

