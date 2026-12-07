# SpecStream for Mastra

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This TypeScript connector defines Mastra `createTool()` actions so Mastra agents and workflows can run SpecStream live web searches, EU DORA lookups, and x402 dataset orders.

## Included tools

1. **`specstreamWebSearchTool`**: calls `GET https://api.specstream.ai/v1/web-search` ($1 per 1,000 calls on `speed=fast`).
2. **`specstreamDoraSubprocessorsTool`**: reads `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA register rows.
3. **`specstreamOrderDatasetTool`**: submits `POST https://api.specstream.ai/v1/agent/lists` with bearer auth or x402 payment.

## Quick setup

1. Install dependencies with `npm install @mastra/core zod`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_mastra_tool.ts` into your agent project.
4. Attach `specstreamMastraTools` to your Mastra `Agent` definition to unlock verified web and registry data.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
