from functools import lru_cache

from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from cityguideai.core.config import settings


@lru_cache(maxsize=3)
def get_llm(provider: str | None = None):

    provider = (
        provider or settings.LLM_PROVIDER
    ).lower().strip()

    if provider == "groq":

        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing")

        return ChatGroq(
            model=settings.GROQ_MODEL,
            temperature=0.2,
            api_key=settings.GROQ_API_KEY
        )

    elif provider == "gemini":

        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is missing")

        return ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            temperature=0.2,
            google_api_key=settings.GEMINI_API_KEY
        )

    elif provider == "ollama":

        return ChatOllama(
            model=settings.OLLAMA_MODEL,
            temperature=0.2,
            base_url=settings.OLLAMA_BASE_URL
        )

    else:

        raise ValueError(
            f"Unsupported LLM provider: {provider}. "
            "Choose groq, gemini, or ollama."
        )