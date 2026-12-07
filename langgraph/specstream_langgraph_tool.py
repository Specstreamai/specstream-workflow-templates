"""SpecStream LangGraph Toolbelt.

Provides LangChain / LangGraph @tool functions backed by SpecStream live web search,
EU DORA subprocessor registers, and autonomous buyable list orders (API key or x402).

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
    from langchain_core.tools import tool
except ImportError:
    def tool(fn):  # type: ignore[misc]
        return fn

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-langgraph-tool/1.0",
    }
    key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    return headers


def _get_json(path: str, params: dict[str, Any], api_key: str | None = None) -> dict[str, Any]:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    url = f"{API_BASE}{path}?{query}" if query else f"{API_BASE}{path}"
    req = urllib.request.Request(url, headers=_headers(api_key))
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


@tool
def specstream_web_search(query: str, speed: str = "fast", limit: int = 10) -> dict[str, Any]:
    """Run live SpecStream web search with verified source URLs ($1 per 1,000 fast calls)."""
    return _get_json("/v1/web-search", {"q": query, "speed": speed, "limit": limit})


@tool
def specstream_dora_subprocessors(vendor: str, limit: int = 100) -> dict[str, Any]:
    """Fetch published vendor subprocessors and EU DORA Register of Information rows."""
    return _get_json("/v1/data/dora/subprocessors", {"vendor": vendor, "limit": limit})


@tool
def specstream_order_dataset(
    prompt: str,
    format_type: str = "csv",
    payment_signature: str | None = None,
) -> dict[str, Any]:
    """Request a structured dataset from POST /v1/agent/lists via API key or x402 payment."""
    headers = _headers(payment_signature=payment_signature)
    headers["Content-Type"] = "application/json"
    body = json.dumps({"prompt": prompt, "format": format_type}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_specstream_langgraph_tools() -> list[Any]:
    """Return all SpecStream tools ready for LangGraph ToolNode registration."""
    return [specstream_web_search, specstream_dora_subprocessors, specstream_order_dataset]


if __name__ == "__main__":
    print(specstream_web_search("Anthropic subprocessor list", speed="fast", limit=5))
