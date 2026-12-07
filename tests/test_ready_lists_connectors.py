"""Tests for the 8 Wave 6 AI agent ready lists connectors."""

from __future__ import annotations

import importlib.util
import io
import json
import re
from pathlib import Path
from unittest.mock import patch

REPO_ROOT = Path(__file__).resolve().parents[1]

PY_CONNECTORS = [
    ("openai-agents-sdk-ready-lists", "specstream_openai_agents_tool.py"),
    ("claude-agent-sdk-mcp-lists", "specstream_claude_agent_tool.py"),
    ("google-adk-dataset-tool", "specstream_google_adk_tool.py"),
    ("langgraph-ready-lists-node", "specstream_langgraph_ready_lists.py"),
    ("crewai-ready-lists-tool", "specstream_crewai_ready_lists.py"),
    ("pydantic-ai-ready-lists", "specstream_pydantic_ai_ready_lists.py"),
    ("llamaindex-ready-lists-tool", "specstream_llamaindex_ready_lists.py"),
]

ALL_WAVE6 = [slug for slug, _ in PY_CONNECTORS] + ["vercel-ai-sdk-ready-lists"]


class _FakeResponse:
    def __init__(self, payload: dict) -> None:
        self._data = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def _load_module(slug: str, filename: str):
    path = REPO_ROOT / slug / filename
    spec = importlib.util.spec_from_file_location(slug.replace("-", "_"), path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_all_wave6_readmes_have_zero_dashes_and_live_endpoints() -> None:
    for slug in ALL_WAVE6:
        md = (REPO_ROOT / slug / "README.md").read_text(encoding="utf-8")
        assert "52,491,242+" in md
        assert "https://specstream.ai/v1/data/lists/search" in md
        assert "https://specstream.ai/mcp" in md
        assert "find_ready_list" in md
        cleaned = re.sub(r"```[\s\S]*?```", " ", md)
        cleaned = re.sub(r"`[^`]+`", " ", cleaned)
        cleaned = re.sub(r"\]\([^)]+\)", "]", cleaned)
        cleaned = re.sub(r"https?://\S+", " ", cleaned)
        for ch in ("-", "\u2013", "\u2014"):
            assert ch not in cleaned, f"Forbidden dash {ch!r} in {slug}/README.md"


def test_root_readme_lists_50_connectors() -> None:
    root = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    assert "## Included templates (50 connectors)" in root
    assert "107,380,702+" in root
    for slug in ALL_WAVE6:
        assert slug in root


def test_python_connectors_catalog_search_and_mcp_mocked() -> None:
    for slug, filename in PY_CONNECTORS:
        mod = _load_module(slug, filename)
        manifest = mod.get_tool_manifest()
        assert manifest["connector"] == slug
        assert manifest["mcp_tool"] == "find_ready_list"
        assert manifest["mcp_endpoint"] == "https://specstream.ai/mcp"

        with patch("urllib.request.urlopen", return_value=_FakeResponse({"lists": [{"title": "Trucking Fleets"}]})) as mock_open:
            res = mod.search_ready_lists("trucking fleets", limit=3)
            assert res["lists"][0]["title"] == "Trucking Fleets"
            req = mock_open.call_args[0][0]
            assert "https://specstream.ai/v1/data/lists/search?q=trucking+fleets&limit=3" == req.full_url

        with patch("urllib.request.urlopen", return_value=_FakeResponse({"jsonrpc": "2.0", "id": 1, "result": {}})) as mock_open:
            res = mod.mcp_find_ready_list("trucking fleets")
            assert res["jsonrpc"] == "2.0"
            req = mock_open.call_args[0][0]
            assert req.full_url == "https://specstream.ai/mcp"
            body = json.loads(req.data.decode("utf-8"))
            assert body["params"]["name"] == "find_ready_list"
            assert body["params"]["arguments"] == {"query": "trucking fleets"}


def test_vercel_ts_connector_exports_and_endpoints() -> None:
    ts = (REPO_ROOT / "vercel-ai-sdk-ready-lists" / "specstream_vercel_ready_lists.ts").read_text(encoding="utf-8")
    assert "https://specstream.ai/v1/data/lists/search" in ts
    assert "https://specstream.ai/mcp" in ts
    assert "find_ready_list" in ts
    assert "export async function searchReadyLists" in ts
    assert "export async function mcpFindReadyList" in ts


WAVE194_CONNECTORS = [
    ("n8n-ready-lists-workflow", "specstream_n8n_ready_lists_workflow.json"),
    ("zapier-ready-lists-webhook", "specstream_zapier_ready_lists.js"),
    ("make-ready-lists-scenario", "specstream_make_ready_lists_blueprint.json"),
    ("duckdb-ready-lists-sql", "specstream_duckdb_ready_lists.sql"),
    ("google-sheets-ready-lists-script", "specstream_sheets_ready_lists.gs"),
]


def test_wave194_five_connectors_exist_valid_and_zero_dashes() -> None:
    root = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for slug, fname in WAVE194_CONNECTORS:
        assert slug in root
        src = (REPO_ROOT / slug / fname).read_text(encoding="utf-8")
        assert "https://specstream.ai/v1/data/lists/search" in src
        if fname.endswith(".json"):
            parsed = json.loads(src)
            assert isinstance(parsed, dict)
        md = (REPO_ROOT / slug / "README.md").read_text(encoding="utf-8")
        assert "107,380,702+" in md
        assert "find_ready_list" in md
        cleaned = re.sub(r"```[\s\S]*?```", " ", md)
        cleaned = re.sub(r"`[^`]+`", " ", cleaned)
        cleaned = re.sub(r"\]\([^)]+\)", "]", cleaned)
        cleaned = re.sub(r"https?://\S+", " ", cleaned)
        for ch in ("-", "\u2013", "\u2014"):
            assert ch not in cleaned, f"Forbidden dash {ch!r} in {slug}/README.md"
