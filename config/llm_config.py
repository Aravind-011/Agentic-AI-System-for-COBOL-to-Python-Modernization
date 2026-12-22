"""Simple OpenAI model configuration."""
from __future__ import annotations

import os

from langchain_openai import ChatOpenAI


def create_llm(model_name: str | None = None) -> ChatOpenAI:
    """Create the configured OpenAI chat model."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Add it to your environment before using online mode.")

    return ChatOpenAI(
        api_key=api_key,
        model=model_name or os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0,
    )
