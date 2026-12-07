# SpecStream for PydanticAI

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This PydanticAI Python connector injects `SpecStreamDeps` and registers typed agent tools for live web search, EU DORA subprocessor registers, and autonomous dataset orders.

## Included tools

1. **`specstream_web_search`**: queries `GET https://api.specstream.ai/v1/web-search` with verified primary source URLs.
2. **`specstream_dora_subprocessors`**: loads `GET https://api.specstream.ai/v1/data/dora/subprocessors` compliance tables.
3. **`specstream_order_dataset`**: orders structured CSV or JSON files at `POST https://api.specstream.ai/v1/agent/lists` via API key or x402.

## Quick setup

1. Install dependencies with `pip install pydantic-ai`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_pydantic_ai_tool.py` into your agent project.
4. Call `register_specstream_tools(agent)` and pass `deps=SpecStreamDeps()` when running your PydanticAI agent.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
