from __future__ import annotations

from langchain_openai import ChatOpenAI


def build_default_llm(model: str = "gpt-4o-mini", temperature: float = 0.2) -> ChatOpenAI:
    """Build the default LangChain chat model for all agents."""

    return ChatOpenAI(model=model, temperature=temperature)
