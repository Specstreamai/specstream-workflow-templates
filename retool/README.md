# SpecStream for Retool

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Retool REST API resource and query template connects Retool apps, workflows, and agents to SpecStream live web search, EU DORA subprocessor lookups, and buyable dataset endpoints.

## Included queries

1. **`specstreamWebSearch`** (`GET https://api.specstream.ai/v1/web-search`): queries the live web ($1 per 1,000 calls on `speed=fast`) and binds results directly into a Retool Table component.
2. **`specstreamDoraSubprocessors`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): fetches vendor subprocessor tables and EU DORA Register of Information rows (`B_05.01` and `B_05.02`) with GLEIF LEI identifiers.
3. **`specstreamOrderBuyableList`** (`POST https://api.specstream.ai/v1/agent/lists`): submits a structured list request with per call pricing via API key or x402 machine payments.

## Quick setup in Retool

1. In Retool, open **Resources**, choose **Create new**, and select **REST API**.
2. Set the Base URL to `https://api.specstream.ai` (or load `specstream-openapi.json` for full OpenAPI 3.0.3 actions) and configure **Bearer token** authentication.
3. Create your SpecStream API key with $2 of free credit and no card required at [SpecStream Pricing](https://specstream.ai/pricing).
4. Copy the query templates from `specstream_retool_query.json` into your Retool app or connect Retool Agents directly to the MCP server at `https://api.specstream.ai/mcp`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
