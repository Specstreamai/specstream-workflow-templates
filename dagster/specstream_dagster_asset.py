"""SpecStream Dagster Software-Defined Assets.

Provides Dagster @asset definitions backed by SpecStream live web search,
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
    from dagster import Definitions, asset
except ImportError:
    def asset(fn=None, **_kwargs):  # type: ignore[misc]
        return fn if fn is not None else (lambda f: f)

    class Definitions:  # type: ignore[no-redef]
        def __init__(self, assets: list[Any] | None = None) -> None:
            self.assets = assets or []


API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-dagster-asset/1.0",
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


@asset(group_name="specstream")
def specstream_web_search_asset() -> dict[str, Any]:
    """Materialize live SpecStream web search results with primary source URLs."""
    query = os.environ.get("SPECSTREAM_QUERY", "EU DORA ICT subprocessor compliance")
    return _get_json("/v1/web-search", {"q": query, "speed": "fast", "limit": 10})


@asset(group_name="specstream")
def specstream_dora_subprocessors_asset() -> dict[str, Any]:
    """Materialize verified EU DORA vendor subprocessor rows."""
    vendor = os.environ.get("SPECSTREAM_VENDOR", "Stripe")
    return _get_json("/v1/data/dora/subprocessors", {"vendor": vendor, "limit": 100})


@asset(group_name="specstream")
def specstream_ordered_dataset_asset() -> dict[str, Any]:
    """Materialize an autonomous dataset order from POST /v1/agent/lists."""
    prompt = os.environ.get("SPECSTREAM_LIST_PROMPT", "Active US FMCSA trucking fleets in Texas")
    payment_sig = os.environ.get("SPECSTREAM_PAYMENT_SIGNATURE") or None
    headers = _headers(payment_signature=payment_sig)
    headers["Content-Type"] = "application/json"
    body = json.dumps({"prompt": prompt, "format": "csv"}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


defs = Definitions(
    assets=[
        specstream_web_search_asset,
        specstream_dora_subprocessors_asset,
        specstream_ordered_dataset_asset,
    ]
)
