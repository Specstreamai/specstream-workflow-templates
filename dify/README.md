# SpecStream for Dify

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Dify OpenAPI 3.1 custom tool schema connects Dify Chatflows and Workflows directly to SpecStream live web search, EU DORA subprocessor registers, and x402 dataset orders.

## Included tools

1. **`specstreamWebSearch`**: queries `GET https://api.specstream.ai/v1/web-search` ($1 per 1,000 calls on `speed=fast`).
2. **`specstreamDoraSubprocessors`**: fetches `GET https://api.specstream.ai/v1/data/dora/subprocessors` EU DORA vendor disclosures.
3. **`specstreamOrderDataset`**: submits `POST https://api.specstream.ai/v1/agent/lists` with bearer auth or optional x402 payment header.

## Quick setup

1. Install dependencies with `Import specstream_dify_openapi.yaml in Dify Studio under Tools > Custom > Create Custom Tool`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_dify_openapi.yaml` into your agent project.
4. Paste your `SPECSTREAM_API_KEY` as Bearer authentication in Dify and add the SpecStream actions to any agent node.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
