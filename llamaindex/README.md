# SpecStream for LlamaIndex

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This LlamaIndex `BaseToolSpec` connects LlamaIndex agents and RAG pipelines to live SpecStream web search, EU DORA subprocessor registers, and pay once dataset orders.

## Included tools

1. **`web_search`**: queries `GET https://api.specstream.ai/v1/web-search` and returns clean ranked results with source URLs.
2. **`dora_subprocessors`**: retrieves `GET https://api.specstream.ai/v1/data/dora/subprocessors` vendor disclosures for RAG compliance checks.
3. **`order_dataset`**: triggers `POST https://api.specstream.ai/v1/agent/lists` using bearer auth or x402 machine payments.

## Quick setup

1. Install dependencies with `pip install llama-index-core`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_llamaindex_tool.py` into your agent project.
4. Instantiate `SpecStreamToolSpec().to_tool_list()` and pass the tools to your LlamaIndex `FunctionAgent` or `ReActAgent`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
