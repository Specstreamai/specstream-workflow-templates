# SpecStream for Temporal

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

These Temporal TypeScript activities connect durable workflows to SpecStream live web search, EU DORA subprocessor registers, and autonomous dataset orders.

## Included activities

1. **`specstreamWebSearchActivity`**: runs `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstreamDoraSubprocessorsActivity`**: queries `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`specstreamOrderDatasetActivity`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Install Temporal TypeScript SDK with `npm install @temporalio/worker @temporalio/workflow`.
2. Set `SPECSTREAM_API_KEY` in your worker environment. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_temporal_activity.ts` into your activities folder.
4. Register `specstreamTemporalActivities` on your Temporal worker and invoke via `proxyActivities`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
