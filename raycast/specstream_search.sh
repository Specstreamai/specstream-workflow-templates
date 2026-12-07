#!/usr/bin/env bash

# Required parameters:
# @raycast.schemaVersion 1
# @raycast.title SpecStream Live Web Search
# @raycast.mode fullOutput
#
# Optional parameters:
# @raycast.icon https://specstream.ai/favicon.ico
# @raycast.packageName SpecStream
# @raycast.argument1 { "type": "text", "placeholder": "Search live web or 20M+ datasets" }
# @raycast.argument2 { "type": "dropdown", "placeholder": "Mode", "optional": true, "data": [{"title": "Web Search ($1/1k fast)", "value": "search"}, {"title": "EU DORA Subprocessors", "value": "dora"}] }
#
# Documentation:
# @raycast.description Search SpecStream live web and 20M+ structured datasets from macOS Raycast.
# @raycast.author SpecStream
# @raycast.authorURL https://specstream.ai

set -euo pipefail

QUERY="${1:-}"
MODE="${2:-search}"
API_KEY="${SPECSTREAM_API_KEY:-}"
BASE_URL="https://api.specstream.ai"

if [[ -z "${QUERY}" ]]; then
  echo "Provide a query or vendor name."
  exit 1
fi

if [[ -z "${API_KEY}" ]]; then
  echo "Set SPECSTREAM_API_KEY in your shell environment."
  echo "Get $2 free credit (no card): https://specstream.ai/pricing"
  echo "Or pay per call via x402: https://specstream.ai/.well-known/x402.json"
  exit 1
fi

ENCODED_QUERY="$(python3 -c 'import sys, urllib.parse; print(urllib.parse.quote(sys.argv[1]))' "${QUERY}")"

if [[ "${MODE}" == "dora" ]]; then
  ENDPOINT="${BASE_URL}/v1/data/dora/subprocessors?vendor=${ENCODED_QUERY}&limit=20"
else
  ENDPOINT="${BASE_URL}/v1/web-search?q=${ENCODED_QUERY}&speed=fast&limit=5"
fi

RESPONSE="$(curl -fsSL -H "Authorization: Bearer ${API_KEY}" -H "Accept: application/json" "${ENDPOINT}")"

python3 - "${RESPONSE}" "${MODE}" <<'PY'
import json
import sys

payload = json.loads(sys.argv[1])
mode = sys.argv[2]

if mode == "dora":
    rows = payload.get("rows") or payload.get("data") or []
    print(f"Found {len(rows)} subprocessor rows:")
    for idx, row in enumerate(rows[:20], 1):
        name = row.get("subprocessor_name") or row.get("name") or "Unknown"
        country = row.get("country") or row.get("jurisdiction") or ""
        url = row.get("source_url") or row.get("url") or ""
        print(f"{idx}. {name} ({country}) {url}".strip())
else:
    results = payload.get("results") or []
    for idx, item in enumerate(results[:5], 1):
        title = item.get("title") or "Result"
        url = item.get("url") or ""
        snippet = (item.get("snippet") or "").replace("\n", " ")[:180]
        print(f"{idx}. {title}\n   {url}\n   {snippet}\n")
PY
