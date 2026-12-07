# SpecStream for Activepieces

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Activepieces TypeScript action connects open source automation flows to SpecStream live web search, EU DORA subprocessor registers, and autonomous dataset orders.

## Supported operations

1. **`web_search`**: runs `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`dora_subprocessors`**: queries `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`order_dataset`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Copy `specstream_activepieces_action.ts` into your Activepieces custom piece or Code step.
2. Set `SPECSTREAM_API_KEY` in your connection secret. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Invoke `runSpecStreamActivepiecesAction` with `web_search`, `dora_subprocessors`, or `order_dataset`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
