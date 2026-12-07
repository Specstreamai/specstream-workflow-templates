"""SpecStream AWS Lambda Handler.

Zero-dependency Python AWS Lambda handler exposing SpecStream live web search,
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
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _headers(api_key: str | None = None, payment_signature: str | None = None) -> dict[str, str]:
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-aws-lambda/1.0",
    }
    key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    return headers


def _call_specstream(
    operation: str,
    payload: dict[str, Any],
    api_key: str | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    if operation == "web_search":
        params = urllib.parse.urlencode(
            {
                "q": payload.get("query", ""),
                "speed": payload.get("speed", "fast"),
                "limit": payload.get("limit", 10),
            }
        )
        req = urllib.request.Request(f"{API_BASE}/v1/web-search?{params}", headers=_headers(api_key))
    elif operation == "dora_subprocessors":
        params = urllib.parse.urlencode(
            {
                "vendor": payload.get("vendor", ""),
                "limit": payload.get("limit", 100),
            }
        )
        req = urllib.request.Request(
            f"{API_BASE}/v1/data/dora/subprocessors?{params}",
            headers=_headers(api_key),
        )
    elif operation == "order_dataset":
        headers = _headers(api_key, payment_signature)
        headers["Content-Type"] = "application/json"
        body = json.dumps(
            {
                "prompt": payload.get("prompt", ""),
                "format": payload.get("format", "csv"),
            }
        ).encode("utf-8")
        req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=body, headers=headers, method="POST")
    else:
        raise ValueError(f"Unsupported operation: {operation}")

    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def lambda_handler(event: dict[str, Any], _context: Any = None) -> dict[str, Any]:
    """AWS Lambda entrypoint supporting direct invoke and API Gateway proxy events."""
    raw_body = event.get("body")
    payload = json.loads(raw_body) if isinstance(raw_body, str) else (raw_body or event)
    operation = str(payload.get("operation", "web_search"))
    payment_sig = payload.get("payment_signature")
    try:
        data = _call_specstream(operation, payload, payment_signature=payment_sig)
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(data),
        }
    except urllib.error.HTTPError as exc:
        return {
            "statusCode": exc.code,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": str(exc)}),
        }
    except ValueError as exc:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"error": str(exc)}),
        }
