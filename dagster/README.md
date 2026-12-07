# SpecStream for Dagster

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Dagster Python module exposes live SpecStream web search, EU DORA subprocessor registers, and autonomous dataset orders as Dagster `@asset` definitions.

## Included assets

1. **`specstream_web_search_asset`**: materializes `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream_dora_subprocessors_asset`**: materializes `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`specstream_ordered_dataset_asset`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Install dependencies with `pip install dagster`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_dagster_asset.py` into your Dagster project.
4. Launch `dagster dev -f specstream_dagster_asset.py` and materialize the `specstream` asset group.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
