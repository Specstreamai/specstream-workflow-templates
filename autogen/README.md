# SpecStream for AutoGen

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This AutoGen Python module provides async annotated function tools connecting Microsoft AutoGen agents to SpecStream live web search, EU DORA registers, and structured datasets.

## Included tools

1. **`specstream_web_search`**: executes async `GET https://api.specstream.ai/v1/web-search` calls with `$1` per `1,000` fast pricing.
2. **`specstream_dora_subprocessors`**: streams `GET https://api.specstream.ai/v1/data/dora/subprocessors` compliance rows asynchronously.
3. **`specstream_order_dataset`**: posts structured dataset orders to `POST https://api.specstream.ai/v1/agent/lists` with optional x402 payment.

## Quick setup

1. Install dependencies with `pip install autogen-agentchat`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_autogen_tool.py` into your agent project.
4. Register `get_specstream_autogen_tools()` on your AutoGen `AssistantAgent` to enable live web grounding.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
