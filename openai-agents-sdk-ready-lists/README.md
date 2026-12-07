# SpecStream OpenAI Agents SDK Ready Lists

Connects OpenAI Agents SDK Ready Lists directly to SpecStream live catalog search across 52,491,242+ structured CSV and Excel datasets and the zero charge read only MCP tool `find_ready_list`.

## Endpoints

* Keyless federated catalog search: `GET https://specstream.ai/v1/data/lists/search?q=trucking+fleets&limit=5`
* Live MCP JSON RPC endpoint: `POST https://specstream.ai/mcp` (tool `find_ready_list`)
* Optional keyed web search: `GET https://api.specstream.ai/v1/web-search` with `SPECSTREAM_API_KEY`

## Pricing

Discovery via `/v1/data/lists/search` and MCP `find_ready_list` is free and requires no API key. Instant guest Stripe Checkout runs from $15 to $99 per dataset, or $49/mo for the Monthly Pro Pass (5,000 rows per month across all datasets). See [SpecStream Data Catalog](https://specstream.ai/data) and [SpecStream Pricing](https://specstream.ai/pricing).

## Quick start

```bash
python3 openai-agents-sdk-ready-lists/specstream_openai_agents_tool.py
```
