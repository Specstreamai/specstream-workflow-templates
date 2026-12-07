# SpecStream for Vercel AI SDK

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This TypeScript module provides Zod typed `tool()` definitions for Vercel AI SDK `generateText` and `streamText` calls backed by SpecStream live web search and verified registries.

## Included tools

1. **`specstreamWebSearch`**: queries `GET https://api.specstream.ai/v1/web-search` with typed Zod inputs and source URLs.
2. **`specstreamDoraSubprocessors`**: fetches `GET https://api.specstream.ai/v1/data/dora/subprocessors` rows for vendor risk analysis.
3. **`specstreamOrderDataset`**: submits `POST https://api.specstream.ai/v1/agent/lists` using API key or x402 signature headers.

## Quick setup

1. Install dependencies with `npm install ai zod`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_vercel_tool.ts` into your agent project.
4. Pass `createSpecStreamTools()` into the `tools` option of `generateText()` or `streamText()` in Next.js or Node.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
