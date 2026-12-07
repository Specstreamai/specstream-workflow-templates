# SpecStream for Prefect

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Prefect Python flow exposes live SpecStream web search, EU DORA subprocessor registers, and autonomous dataset orders as retryable `@task` and `@flow` building blocks.

## Included tasks and flow

1. **`specstream_web_search_task`**: runs `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream_dora_subprocessors_task`**: queries `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`specstream_order_dataset_task`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.
4. **`specstream_vendor_intel_flow`**: orchestrates live search and subprocessor compliance lookups in a single scheduled flow.

## Quick setup

1. Install dependencies with `pip install prefect`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_prefect_flow.py` into your Prefect repository.
4. Run `python specstream_prefect_flow.py` or deploy `specstream_vendor_intel_flow` on a schedule.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
