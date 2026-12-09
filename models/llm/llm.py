from __future__ import annotations

import json
from typing import Any
from urllib.request import Request, urlopen

MALIBU_DEFAULT_BASE_URL = "https://api.malibu.tech/v1"


def invoke_malibu_chat(
    *,
    model: str,
    credentials: dict[str, str],
    messages: list[dict[str, Any]],
    temperature: float | None = None,
    max_tokens: int | None = None,
) -> dict[str, Any]:
    """Send an OpenAI-compatible chat completion request to Malibu."""
    api_key = (credentials.get("api_key") or "").strip()
    if not api_key:
        raise ValueError("Malibu API key is required.")
    base_url = (credentials.get("api_base") or MALIBU_DEFAULT_BASE_URL).rstrip("/")
    payload: dict[str, Any] = {
        "model": model,
        "messages": messages,
    }
    if temperature is not None:
        payload["temperature"] = temperature
    if max_tokens is not None:
        payload["max_tokens"] = max_tokens

    req = Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "dify-plugin-malibu/0.1.0",
        },
        method="POST",
    )
    with urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))
