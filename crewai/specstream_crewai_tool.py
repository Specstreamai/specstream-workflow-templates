"""SpecStream CrewAI Toolset.

Provides CrewAI BaseTool classes for live web search, EU DORA subprocessor lookup,
and structured dataset ordering via API key or x402 machine payments.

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
from typing import Any

try:
    from crewai.tools import BaseTool
except ImportError:
    class BaseTool:  # type: ignore[no-redef]
        name: str = ""
        description: str = ""

        def run(self, *args: Any, **kwargs: Any) -> Any:
            return self._run(*args, **kwargs)

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _request_json(
    method: str,
    path: str,
    *,
    params: dict[str, Any] | None = None,
    payload: dict[str, Any] | None = None,
    payment_signature: str | None = None,
) -> str:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-crewai-tool/1.0",
    }
    key = os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    url = f"{API_BASE}{path}"
    if params:
        query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        if query:
            url = f"{url}?{query}"
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


class SpecStreamWebSearchTool(BaseTool):
    name: str = "specstream_web_search"
    description: str = "Search the live web with SpecStream and return ranked results with primary source URLs."

    def _run(self, query: str, speed: str = "fast", limit: int = 10) -> str:
        return _request_json("GET", "/v1/web-search", params={"q": query, "speed": speed, "limit": limit})


class SpecStreamDoraSubprocessorsTool(BaseTool):
    name: str = "specstream_dora_subprocessors"
    description: str = "Query verified vendor subprocessor disclosures and EU DORA register rows."

    def _run(self, vendor: str, limit: int = 100) -> str:
        return _request_json("GET", "/v1/data/dora/subprocessors", params={"vendor": vendor, "limit": limit})


class SpecStreamAgentListsTool(BaseTool):
    name: str = "specstream_order_dataset"
    description: str = "Order a structured dataset via POST /v1/agent/lists using API key or x402 payment."

    def _run(self, prompt: str, format_type: str = "csv", payment_signature: str | None = None) -> str:
        return _request_json(
            "POST",
            "/v1/agent/lists",
            payload={"prompt": prompt, "format": format_type},
            payment_signature=payment_signature,
        )


def get_specstream_crewai_tools() -> list[BaseTool]:
    """Return instantiated CrewAI tools for Agent(tools=...)."""
    return [
        SpecStreamWebSearchTool(),
        SpecStreamDoraSubprocessorsTool(),
        SpecStreamAgentListsTool(),
    ]
