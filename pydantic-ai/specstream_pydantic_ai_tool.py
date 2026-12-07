"""SpecStream PydanticAI Tool Registration.

Registers strongly typed SpecStream live web search, EU DORA subprocessor register,
and x402 buyable dataset tools onto any PydanticAI Agent instance.

Endpoints:
  GET  https://api.specstream.ai/v1/web-search
  GET  https://api.specstream.ai/v1/data/dora/subprocessors
  POST https://api.specstream.ai/v1/agent/lists

Pricing & API keys: https://specstream.ai/pricing
x402 discovery: https://specstream.ai/.well-known/x402.json
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


@dataclass(frozen=True, slots=True)
class SpecStreamDeps:
    """Dependency container injected via PydanticAI RunContext[SpecStreamDeps]."""

    api_key: str = ""
    api_base: str = API_BASE

    def resolve_key(self) -> str:
        return self.api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()


def _call_api(
    deps: SpecStreamDeps,
    method: str,
    path: str,
    *,
    params: dict[str, Any] | None = None,
    payload: dict[str, Any] | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-pydantic-ai-tool/1.0",
    }
    key = deps.resolve_key()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    url = f"{deps.api_base}{path}"
    if params:
        qs = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        if qs:
            url = f"{url}?{qs}"
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def register_specstream_tools(agent: Any) -> Any:
    """Attach SpecStream tools onto a PydanticAI Agent[SpecStreamDeps, ...]."""

    @agent.tool
    def specstream_web_search(ctx: Any, query: str, speed: str = "fast", limit: int = 10) -> dict[str, Any]:
        """Run live SpecStream web search with verified source URLs."""
        return _call_api(ctx.deps, "GET", "/v1/web-search", params={"q": query, "speed": speed, "limit": limit})

    @agent.tool
    def specstream_dora_subprocessors(ctx: Any, vendor: str, limit: int = 100) -> dict[str, Any]:
        """Fetch published vendor subprocessors and EU DORA register rows."""
        return _call_api(ctx.deps, "GET", "/v1/data/dora/subprocessors", params={"vendor": vendor, "limit": limit})

    @agent.tool
    def specstream_order_dataset(
        ctx: Any,
        prompt: str,
        format_type: str = "csv",
        payment_signature: str | None = None,
    ) -> dict[str, Any]:
        """Order a structured dataset from POST /v1/agent/lists via API key or x402."""
        return _call_api(
            ctx.deps,
            "POST",
            "/v1/agent/lists",
            payload={"prompt": prompt, "format": format_type},
            payment_signature=payment_signature,
        )

    return agent
