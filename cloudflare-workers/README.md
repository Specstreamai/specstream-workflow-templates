# SpecStream for Cloudflare Workers

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Cloudflare Worker runs at the edge to serve SpecStream live web search, EU DORA subprocessor registers, and autonomous dataset orders with API keys or x402 payment headers.

## Included routes

1. **`GET /search`**: proxies `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`GET /dora`**: proxies `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`POST /order`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or `PAYMENT-SIGNATURE` x402 header.

## Quick setup

1. Copy `specstream_worker.ts` into your Cloudflare Workers project.
2. Set your secret with `wrangler secret put SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Deploy globally with `wrangler deploy`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
