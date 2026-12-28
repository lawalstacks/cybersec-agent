"""Reusable LLM factory for local (Ollama), cloud (OpenAI), and external
OpenAI-compatible providers.

Reads configuration from environment variables so any module can get a
configured LangChain LLM without duplicating if/else logic.

Environment variables:
    USE_LOCAL_LLM          - "true" to use a local Ollama model (default: "false")
    LOCAL_MODEL            - Ollama model name (default: "qwen2.5:3b")
    OLLAMA_BASE_URL        - Ollama OpenAI-compatible endpoint (default: http://localhost:11434/v1)
    OPENAI_BASE_URL        - External OpenAI-compatible endpoint (e.g. https://brewkeg.dev/v1)
    OPENAI_API_KEY         - API key for cloud or external provider models
    OPENAI_MODEL           - Cloud/external model name (default: "gpt-5.6-sol")
    LLM_TEMPERATURE        - Sampling temperature (default: 0.2)
"""

import os
from typing import Any

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def get_llm(
    model: str | None = None,
    temperature: float | None = None,
    base_url: str | None = None,
    api_key: str | None = None,
    **kwargs: Any,
) -> ChatOpenAI:
    """Return a configured ChatOpenAI LLM.

    Priority: explicit arguments > environment variables > defaults.

    Modes:
      1. USE_LOCAL_LLM=true  -> local Ollama (OLLAMA_BASE_URL / LOCAL_MODEL)
      2. OPENAI_BASE_URL set -> external OpenAI-compatible provider
      3. default             -> OpenAI cloud (requires OPENAI_API_KEY)

    Extra keyword arguments are passed through to ChatOpenAI (e.g. timeout).
    """
    load_dotenv()

    use_local = os.getenv("USE_LOCAL_LLM", "false").lower() == "true"
    openai_base_url = base_url or os.getenv("OPENAI_BASE_URL")
    resolved_temperature = temperature if temperature is not None else 0.2

    if use_local:
        resolved_model = model or os.getenv("LOCAL_MODEL", "qwen2.5:3b")
        resolved_base_url = openai_base_url or os.getenv(
            "OLLAMA_BASE_URL", "http://localhost:11434/v1"
        )
        resolved_api_key = api_key if api_key is not None else None

        return ChatOpenAI(
            model=resolved_model,
            temperature=resolved_temperature,
            base_url=resolved_base_url,
            api_key=resolved_api_key,
            **kwargs,
        )

    # External provider or cloud OpenAI
    resolved_api_key = api_key or os.getenv("OPENAI_API_KEY")
    if not resolved_api_key:
        raise ValueError(
            "OPENAI_API_KEY not found in environment variables. "
            "Set USE_LOCAL_LLM=true for local Ollama, or provide OPENAI_API_KEY."
        )

    resolved_model = model or os.getenv("OPENAI_MODEL", "gpt-5.6-sol")

    return ChatOpenAI(
        model=resolved_model,
        temperature=resolved_temperature,
        base_url=openai_base_url,
        api_key=resolved_api_key,
        **kwargs,
    )


def is_local() -> bool:
    """Return True if USE_LOCAL_LLM is set to true."""
    return os.getenv("USE_LOCAL_LLM", "false").lower() == "true"


def is_external() -> bool:
    """Return True if an external OPENAI_BASE_URL is configured."""
    return bool(os.getenv("OPENAI_BASE_URL"))
