# SpecStream for Polars

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Polars Python loader streams live SpecStream web search results, EU DORA subprocessor registers, and purchased CSV exports straight into Polars DataFrames and LazyFrames with zero extra client dependencies.

## Included helpers

1. **`web_search_df`** (`GET https://api.specstream.ai/v1/web-search`): loads live web search snippets and verified source URLs directly into a Polars DataFrame ($1 per 1,000 calls on `speed=fast`).
2. **`dora_subprocessors_df`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): loads published vendor subprocessor disclosures and EU DORA Register of Information rows (`B_05.01` and `B_05.02`) into Polars for fast joins.
3. **`request_buyable_list`** (`POST https://api.specstream.ai/v1/agent/lists`) and **`scan_specstream_csv`**: orders structured datasets via API key or x402 machine payments and scans exported CSV files lazily.

## Quick setup in Python

1. Install Polars with `pip install polars`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_polars_loader.py` into your analytics repository.
4. Call `web_search_df("your query")` or `dora_subprocessors_df("Anthropic")` to build typed Polars tables immediately.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
