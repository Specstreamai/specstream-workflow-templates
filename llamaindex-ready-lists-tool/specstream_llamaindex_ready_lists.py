"""SpecStream LlamaIndex Ready Lists Tool Connector (LlamaIndex (`FunctionTool.from_defaults` ready lists tool)).

Searches 52,491,242+ live structured CSV and Excel datasets across 297+ families
and 66 languages with zero API key required, plus live MCP find_ready_list calls.

Endpoints:
  GET  https://specstream.ai/v1/data/lists/search?q=<query>&limit=5
  POST https://specstream.ai/mcp  (tool: find_ready_list)
  GET  https://api.specstream.ai/v1/web-search (optional SPECSTREAM_API_KEY)
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any

SPECSTREAM_ORIGIN = "https://specstream.ai"
API_BASE = "https://api.specstream.ai"
MCP_URL = f"{SPECSTREAM_ORIGIN}/mcp"
CATALOG_SEARCH_URL = f"{SPECSTREAM_ORIGIN}/v1/data/lists/search"


def search_ready_lists(query: str, limit: int = 5) -> dict[str, Any]:
    """Keyless federated search across 52,491,242+ live SpecStream CSV and Excel datasets."""
    params = urllib.parse.urlencode({"q": query, "limit": max(1, min(limit, 25))})
    url = f"{CATALOG_SEARCH_URL}?{params}"
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "specstream-llamaindex-ready-lists-tool/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def mcp_find_ready_list(query: str) -> dict[str, Any]:
    """Call the zero charge read only MCP tool find_ready_list on https://specstream.ai/mcp."""
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "find_ready_list",
            "arguments": {"query": query},
        },
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "specstream-llamaindex-ready-lists-tool/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_keyed_web_search(query: str, limit: int = 5, api_key: str | None = None) -> dict[str, Any]:
    """Optional keyed live web search via https://api.specstream.ai/v1/web-search."""
    key = (api_key or os.environ.get("SPECSTREAM_API_KEY", "")).strip()
    headers = {
        "Accept": "application/json",
        "User-Agent": "specstream-llamaindex-ready-lists-tool/1.0",
    }
    if key:
        headers["Authorization"] = f"Bearer {key}"
    params = urllib.parse.urlencode({"q": query, "speed": "fast", "limit": limit})
    req = urllib.request.Request(f"{API_BASE}/v1/web-search?{params}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def get_tool_manifest() -> dict[str, Any]:
    """Return a framework agnostic descriptor for registration in LlamaIndex Ready Lists Tool."""
    return {
        "connector": "llamaindex-ready-lists-tool",
        "title": "LlamaIndex Ready Lists Tool",
        "mcp_endpoint": MCP_URL,
        "mcp_tool": "find_ready_list",
        "catalog_search_endpoint": CATALOG_SEARCH_URL,
        "functions": [search_ready_lists, mcp_find_ready_list, run_keyed_web_search],
    }


if __name__ == "__main__":
    print(json.dumps(search_ready_lists("trucking fleets", limit=3), indent=2))
