# SpecStream for Pandas

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Pandas Python loader enriches notebooks and batch ETL pipelines with live SpecStream web search results, EU DORA subprocessor registers, and purchased CSV exports.

## Included helpers

1. **`web_search_frame`** (`GET https://api.specstream.ai/v1/web-search`): loads live web search results with verified source URLs into a Pandas DataFrame ($1 per 1,000 calls on `speed=fast`).
2. **`dora_subprocessors_frame`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): queries published vendor subprocessor disclosures and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **`enrich_accounts_df` and `order_dataset`** (`POST https://api.specstream.ai/v1/agent/lists`): appends live web snippets to CRM account tables or orders structured CSV files via API key or x402 machine payments.

## Quick setup in Python

1. Install Pandas with `pip install pandas`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Drop `specstream_pandas_loader.py` into your Jupyter notebook folder or ETL package.
4. Run `enrich_accounts_df(df)` or `read_specstream_csv(url)` to combine live SpecStream rows with internal tables.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
