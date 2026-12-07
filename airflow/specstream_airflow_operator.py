"""SpecStream Apache Airflow Operator.

Provides a lightweight BaseOperator subclass for live SpecStream web search,
EU DORA subprocessor lookups, and autonomous buyable list orders (API key or x402).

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
    from airflow.models import BaseOperator
except ImportError:
    class BaseOperator:  # type: ignore[no-redef]
        def __init__(self, task_id: str = "specstream_task", **_kwargs: Any) -> None:
            self.task_id = task_id


API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-airflow-operator/1.0",
    }
    key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    return headers


class SpecStreamOperator(BaseOperator):
    """Execute SpecStream web search, EU DORA subprocessor, or dataset order calls in Airflow."""

    template_fields = ("query", "vendor", "prompt")

    def __init__(
        self,
        *,
        operation: str = "web_search",
        query: str | None = None,
        vendor: str | None = None,
        prompt: str | None = None,
        speed: str = "fast",
        limit: int = 25,
        format_type: str = "csv",
        api_key: str | None = None,
        payment_signature: str | None = None,
        **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        self.operation = operation
        self.query = query
        self.vendor = vendor
        self.prompt = prompt
        self.speed = speed
        self.limit = limit
        self.format_type = format_type
        self.api_key = api_key
        self.payment_signature = payment_signature

    def execute(self, context: dict[str, Any] | None = None) -> dict[str, Any]:
        if self.operation == "web_search":
            params = urllib.parse.urlencode({"q": self.query or "", "speed": self.speed, "limit": self.limit})
            req = urllib.request.Request(f"{API_BASE}/v1/web-search?{params}", headers=_headers(self.api_key))
        elif self.operation == "dora_subprocessors":
            params = urllib.parse.urlencode({"vendor": self.vendor or "", "limit": self.limit})
            req = urllib.request.Request(
                f"{API_BASE}/v1/data/dora/subprocessors?{params}",
                headers=_headers(self.api_key),
            )
        elif self.operation == "order_dataset":
            headers = _headers(self.api_key, self.payment_signature)
            headers["Content-Type"] = "application/json"
            body = json.dumps({"prompt": self.prompt or "", "format": self.format_type}).encode("utf-8")
            req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
        else:
            raise ValueError(f"Unsupported SpecStream operation: {self.operation}")

        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
