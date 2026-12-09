from __future__ import annotations

from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MALIBU_DEFAULT_BASE_URL = "https://api.malibu.tech/v1"


def validate_malibu_credentials(credentials: dict[str, str]) -> None:
    """Verify Malibu API key against GET /v1/models."""
    api_key = (credentials.get("api_key") or "").strip()
    if not api_key:
        raise ValueError(
            "Malibu API Key is required. Create one at https://malibu.tech/console/keys/?ref=ghdify"
        )
    base_url = (credentials.get("api_base") or MALIBU_DEFAULT_BASE_URL).rstrip("/")
    req = Request(
        f"{base_url}/models",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
            "User-Agent": "dify-plugin-malibu/0.1.0",
        },
        method="GET",
    )
    try:
        with urlopen(req, timeout=15) as resp:
            if resp.status >= 400:
                raise ValueError(f"Malibu credential check failed with HTTP {resp.status}")
    except HTTPError as exc:
        raise ValueError(f"Invalid Malibu API key or endpoint (HTTP {exc.code})") from exc
    except URLError as exc:
        raise ValueError(f"Unable to reach Malibu API at {base_url}: {exc.reason}") from exc
