"""SpecStream Polars Loader.

Loads live SpecStream web search results, EU DORA subprocessor registers,
and buyable CSV/JSON datasets directly into Polars DataFrames and LazyFrames.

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

import polars as pl

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _auth_headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-polars-loader/1.0",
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
    req = urllib.request.Request(url, headers=_auth_headers(api_key))
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def web_search_df(
    query: str,
    *,
    speed: str = "fast",
    limit: int = 10,
    api_key: str | None = None,
) -> pl.DataFrame:
    """Query live SpecStream web search and return results as a Polars DataFrame."""
    payload = _get_json(
        "/v1/web-search",
        {"q": query, "speed": speed, "limit": limit},
        api_key=api_key,
    )
    rows = payload.get("results") or payload.get("items") or []
    return pl.DataFrame(rows)


def dora_subprocessors_df(
    vendor: str,
    *,
    limit: int = 100,
    api_key: str | None = None,
) -> pl.DataFrame:
    """Fetch published vendor subprocessors and EU DORA rows as a Polars DataFrame."""
    payload = _get_json(
        "/v1/data/dora/subprocessors",
        {"vendor": vendor, "limit": limit},
        api_key=api_key,
    )
    rows = payload.get("results") or payload.get("subprocessors") or payload.get("rows") or []
    return pl.DataFrame(rows)


def request_buyable_list(
    prompt: str,
    *,
    format_type: str = "csv",
    api_key: str | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    """Submit a structured dataset order to POST /v1/agent/lists (API key or x402)."""
    headers = _auth_headers(api_key=api_key, payment_signature=payment_signature)
    headers["Content-Type"] = "application/json"
    body = json.dumps({"prompt": prompt, "format": format_type}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def scan_specstream_csv(csv_url: str) -> pl.LazyFrame:
    """Stream any purchased SpecStream CSV export lazily into a Polars LazyFrame."""
    return pl.scan_csv(csv_url, ignore_errors=True)


if __name__ == "__main__":
    df = web_search_df("Anthropic subprocessor list", speed="fast", limit=5)
    print(df)
