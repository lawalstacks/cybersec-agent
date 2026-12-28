"""Core shared utilities for cybersec-agent."""

from src.core.llm_factory import get_llm, is_external, is_local

__all__ = ["get_llm", "is_external", "is_local"]
