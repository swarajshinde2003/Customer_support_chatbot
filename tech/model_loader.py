from langchain_openai import ChatOpenAI
from tech.config import OLLAMA_API_KEY, LLM_BASE_URL, LLM_MODEL, LLM_TEMPERATURE


def llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=LLM_MODEL,
        base_url=LLM_BASE_URL,
        api_key=OLLAMA_API_KEY,
        temperature=LLM_TEMPERATURE,
    )