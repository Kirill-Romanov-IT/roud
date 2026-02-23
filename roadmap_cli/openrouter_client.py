from __future__ import annotations

import requests


OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def openrouter_chat(*, api_key: str, model: str, messages: list[dict]) -> str:
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost",
        "X-Title": "roadmap-cli",
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.4,
    }

    r = requests.post(OPENROUTER_URL, headers=headers, json=payload, timeout=120)
    r.raise_for_status()
    data = r.json()

    try:
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        raise RuntimeError(f"Unexpected OpenRouter response format: {data}") from e
