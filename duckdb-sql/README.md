# SpecStream for DuckDB SQL

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This DuckDB SQL `httpfs` template queries SpecStream CSV datasets, x402 discovery manifests, and live API exports directly from the DuckDB CLI or embedded analytics apps with zero ETL infrastructure.

## Included SQL workflows

1. **x402 manifest discovery**: inspects `https://specstream.ai/.well-known/x402.json` directly via `read_json_auto`.
2. **CSV and Parquet ingestion**: loads purchased SpecStream datasets (`POST https://api.specstream.ai/v1/agent/lists`) and EU DORA subprocessor registers (`GET https://api.specstream.ai/v1/data/dora/subprocessors`) with `read_csv_auto`.
3. **CRM domain joins and Parquet export**: joins local accounts with live web search (`GET https://api.specstream.ai/v1/web-search`, $1 per 1,000 calls on `speed=fast`) and writes compressed Parquet files.

## Quick setup in DuckDB

1. Install DuckDB (`brew install duckdb` or download the binary).
2. Download any SpecStream CSV dataset or claim $2 of free API credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Run `duckdb < specstream_httpfs_queries.sql` or paste individual blocks into your DuckDB session.
4. Export the joined output to Parquet or CSV for downstream dashboards and notebooks.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
