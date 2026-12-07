# SpecStream for LangGraph

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This LangGraph Python toolbelt exposes live SpecStream web search, EU DORA subprocessor registers, and autonomous dataset orders as LangChain and LangGraph `@tool` functions.

## Included tools

1. **`specstream_web_search`**: runs `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream_dora_subprocessors`**: queries `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`specstream_order_dataset`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Install dependencies with `pip install langgraph langchain-core`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_langgraph_tool.py` into your agent project.
4. Pass `get_specstream_langgraph_tools()` into your LangGraph `ToolNode` or `create_react_agent` workflow.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
