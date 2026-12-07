"""SpecStream AutoGen Function Tools.

Async-ready function tools for Microsoft AutoGen (autogen-agentchat / autogen-core)
connecting multi-agent teams to SpecStream live web search, EU DORA registers,
and programmatic dataset orders.

Endpoints:
  GET  https://api.specstream.ai/v1/web-search
  GET  https://api.specstream.ai/v1/data/dora/subprocessors
  POST https://api.specstream.ai/v1/agent/lists

Pricing & API keys: https://specstream.ai/pricing
x402 discovery: https://specstream.ai/.well-known/x402.json
"""

from __future__ import annotations

import asyncio
import json
import os
import urllib.parse
import urllib.request
from typing import Annotated, Any

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _sync_call(
    method: str,
    path: str,
    params: dict[str, Any] | None = None,
    body: dict[str, Any] | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-autogen-tool/1.0",
    }
    key = os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    url = f"{API_BASE}{path}"
    if params:
        q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        if q:
            url = f"{url}?{q}"
    raw_body = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        raw_body = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=raw_body, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


async def specstream_web_search(
    query: Annotated[str, "Plain text search query"],
    speed: Annotated[str, "Search speed mode: fast or standard"] = "fast",
    limit: Annotated[int, "Maximum results to return"] = 10,
) -> dict[str, Any]:
    """Query SpecStream live web search asynchronously for AutoGen agents."""
    return await asyncio.to_thread(
        _sync_call, "GET", "/v1/web-search", {"q": query, "speed": speed, "limit": limit}
    )


async def specstream_dora_subprocessors(
    vendor: Annotated[str, "SaaS vendor name to look up"],
    limit: Annotated[int, "Maximum subprocessor rows"] = 100,
) -> dict[str, Any]:
    """Fetch verified EU DORA subprocessor rows asynchronously for AutoGen agents."""
    return await asyncio.to_thread(
        _sync_call, "GET", "/v1/data/dora/subprocessors", {"vendor": vendor, "limit": limit}
    )


async def specstream_order_dataset(
    prompt: Annotated[str, "Dataset request in plain words"],
    format_type: Annotated[str, "Output format: csv or json"] = "csv",
    payment_signature: Annotated[str | None, "Optional x402 PAYMENT-SIGNATURE header"] = None,
) -> dict[str, Any]:
    """Order a structured dataset from POST /v1/agent/lists via API key or x402."""
    return await asyncio.to_thread(
        _sync_call,
        "POST",
        "/v1/agent/lists",
        None,
        {"prompt": prompt, "format": format_type},
        payment_signature,
    )


def get_specstream_autogen_tools() -> list[Any]:
    """Return AutoGen-compatible async tool callables."""
    return [specstream_web_search, specstream_dora_subprocessors, specstream_order_dataset]
