from __future__ import annotations


def strip_markdown_fences(text: str) -> str:
    """Remove wrapping ```markdown ... ``` if LLM added them."""
    stripped = text.strip()
    if stripped.startswith("```"):
        first_nl = stripped.index("\n")
        stripped = stripped[first_nl + 1 :]
    if stripped.endswith("```"):
        stripped = stripped[: -3]
    return stripped.strip()
