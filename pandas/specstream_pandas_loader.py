"""SpecStream Pandas Loader.

Loads live SpecStream web search results, EU DORA subprocessor disclosures,
and buyable CSV/JSON datasets directly into Pandas DataFrames.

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

import pandas as pd

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-pandas-loader/1.0",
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


def web_search_frame(
    query: str,
    *,
    speed: str = "fast",
    limit: int = 10,
    api_key: str | None = None,
) -> pd.DataFrame:
    """Return live SpecStream web search rows as a Pandas DataFrame."""
    payload = _get_json(
        "/v1/web-search",
        {"q": query, "speed": speed, "limit": limit},
        api_key=api_key,
    )
    rows = payload.get("results") or payload.get("items") or []
    return pd.DataFrame(rows)


def dora_subprocessors_frame(
    vendor: str,
    *,
    limit: int = 100,
    api_key: str | None = None,
) -> pd.DataFrame:
    """Return published vendor subprocessors and EU DORA rows as a Pandas DataFrame."""
    payload = _get_json(
        "/v1/data/dora/subprocessors",
        {"vendor": vendor, "limit": limit},
        api_key=api_key,
    )
    rows = payload.get("results") or payload.get("subprocessors") or payload.get("rows") or []
    return pd.DataFrame(rows)


def enrich_accounts_df(
    accounts: pd.DataFrame,
    *,
    domain_col: str = "domain",
    suffix: str = "enterprise pricing",
    api_key: str | None = None,
) -> pd.DataFrame:
    """Enrich an existing Pandas account DataFrame with live web snippets and source URLs."""
    snippets: list[str] = []
    source_urls: list[str] = []
    for domain in accounts[domain_col].fillna("").astype(str):
        if not domain.strip():
            snippets.append("")
            source_urls.append("")
            continue
        res = web_search_frame(f"{domain} {suffix}", speed="fast", limit=1, api_key=api_key)
        if res.empty:
            snippets.append("")
            source_urls.append("")
        else:
            row = res.iloc[0]
            snippets.append(str(row.get("snippet", "")))
            source_urls.append(str(row.get("url", "")))
    out = accounts.copy()
    out["specstream_snippet"] = snippets
    out["specstream_source_url"] = source_urls
    return out


def order_dataset(
    prompt: str,
    *,
    format_type: str = "csv",
    api_key: str | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    """Order a structured dataset via POST /v1/agent/lists using API key or x402."""
    headers = _headers(api_key=api_key, payment_signature=payment_signature)
    headers["Content-Type"] = "application/json"
    body = json.dumps({"prompt": prompt, "format": format_type}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def read_specstream_csv(csv_url: str) -> pd.DataFrame:
    """Load any purchased SpecStream CSV export directly into Pandas."""
    return pd.read_csv(csv_url)


if __name__ == "__main__":
    frame = web_search_frame("Stripe EU DORA subprocessors", speed="fast", limit=5)
    print(frame.head())
