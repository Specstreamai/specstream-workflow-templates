"""SpecStream LlamaIndex ToolSpec.

Implements a LlamaIndex BaseToolSpec exposing SpecStream live web search,
EU DORA subprocessor registers, and structured dataset orders to LlamaIndex agents.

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
    from llama_index.core.tools.tool_spec.base import BaseToolSpec
except ImportError:
    class BaseToolSpec:  # type: ignore[no-redef]
        spec_functions: list[str] = []

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


class SpecStreamToolSpec(BaseToolSpec):
    """LlamaIndex ToolSpec for SpecStream live web search and verified registries."""

    spec_functions = [
        "web_search",
        "dora_subprocessors",
        "order_dataset",
    ]

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()

    def _headers(self, payment_signature: str | None = None) -> dict[str, str]:
        headers = {
            "Accept": "application/json",
            "User-Agent": "specstream-llamaindex-tool/1.0",
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        if payment_signature:
            headers["PAYMENT-SIGNATURE"] = payment_signature
        return headers

    def web_search(self, query: str, speed: str = "fast", limit: int = 10) -> dict[str, Any]:
        """Run live SpecStream web search ($1 per 1,000 calls on speed=fast)."""
        qs = urllib.parse.urlencode({"q": query, "speed": speed, "limit": limit})
        req = urllib.request.Request(f"{API_BASE}/v1/web-search?{qs}", headers=self._headers())
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def dora_subprocessors(self, vendor: str, limit: int = 100) -> dict[str, Any]:
        """Retrieve published vendor subprocessors and EU DORA B_05.01 / B_05.02 rows."""
        qs = urllib.parse.urlencode({"vendor": vendor, "limit": limit})
        req = urllib.request.Request(f"{API_BASE}/v1/data/dora/subprocessors?{qs}", headers=self._headers())
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def order_dataset(
        self,
        prompt: str,
        format_type: str = "csv",
        payment_signature: str | None = None,
    ) -> dict[str, Any]:
        """Submit a structured dataset order to POST /v1/agent/lists (API key or x402)."""
        headers = self._headers(payment_signature=payment_signature)
        headers["Content-Type"] = "application/json"
        body = json.dumps({"prompt": prompt, "format": format_type}).encode("utf-8")
        req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
