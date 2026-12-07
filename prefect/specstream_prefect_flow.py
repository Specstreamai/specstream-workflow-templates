"""SpecStream Prefect Flow and Tasks.

Provides Prefect @task and @flow primitives backed by SpecStream live web search,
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
    from prefect import flow, task
except ImportError:
    def task(fn=None, **_kwargs):  # type: ignore[misc]
        return fn if fn is not None else (lambda f: f)

    def flow(fn=None, **_kwargs):  # type: ignore[misc]
        return fn if fn is not None else (lambda f: f)


API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-prefect-flow/1.0",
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


@task(name="specstream-web-search", retries=2, retry_delay_seconds=5)
def specstream_web_search_task(
    query: str,
    speed: str = "fast",
    limit: int = 10,
    api_key: str | None = None,
) -> dict[str, Any]:
    """Run live SpecStream web search with verified source URLs."""
    return _get_json("/v1/web-search", {"q": query, "speed": speed, "limit": limit}, api_key=api_key)


@task(name="specstream-dora-subprocessors", retries=2, retry_delay_seconds=5)
def specstream_dora_subprocessors_task(
    vendor: str,
    limit: int = 100,
    api_key: str | None = None,
) -> dict[str, Any]:
    """Fetch EU DORA vendor subprocessor rows from SpecStream."""
    return _get_json("/v1/data/dora/subprocessors", {"vendor": vendor, "limit": limit}, api_key=api_key)


@task(name="specstream-order-dataset", retries=1)
def specstream_order_dataset_task(
    prompt: str,
    format_type: str = "csv",
    api_key: str | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    """Order a structured dataset from POST /v1/agent/lists via API key or x402 payment."""
    headers = _headers(api_key=api_key, payment_signature=payment_signature)
    headers["Content-Type"] = "application/json"
    body = json.dumps({"prompt": prompt, "format": format_type}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


@flow(name="specstream-vendor-intel-flow")
def specstream_vendor_intel_flow(
    vendor: str,
    query: str | None = None,
    limit: int = 25,
    api_key: str | None = None,
) -> dict[str, Any]:
    """Combine live web search and EU DORA subprocessor rows in one Prefect flow."""
    search_query = query or f"{vendor} trust center subprocessor list"
    search_result = specstream_web_search_task(search_query, speed="fast", limit=limit, api_key=api_key)
    dora_result = specstream_dora_subprocessors_task(vendor, limit=limit, api_key=api_key)
    return {"vendor": vendor, "web_search": search_result, "dora_subprocessors": dora_result}


if __name__ == "__main__":
    print(specstream_vendor_intel_flow("Stripe", limit=5))
