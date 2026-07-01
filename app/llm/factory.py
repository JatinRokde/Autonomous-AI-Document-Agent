from app.config import settings

from app.llm.gemini import GeminiLLM
from app.llm.openai import OpenAILLM


def get_llm():

    if settings.LLM_PROVIDER.lower() == "openai":
        return OpenAILLM()

    if settings.LLM_PROVIDER.lower() == "gemini":
        return GeminiLLM()

    raise ValueError(
        f"Unsupported LLM provider: {settings.LLM_PROVIDER}"
    )