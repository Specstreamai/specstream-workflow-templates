# SpecStream for dbt

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This dbt macro package stages SpecStream CSV exports, EU DORA subprocessor registers, and live web search tables cleanly across Snowflake, BigQuery, DuckDB, and Databricks warehouses.

## Included macros

1. **`specstream_stage_subprocessors`**: normalizes domain keys, timestamps, and direct `source_url` provenance from SpecStream EU DORA subprocessor tables (`GET https://api.specstream.ai/v1/data/dora/subprocessors`, covering `B_05.01` and `B_05.02`).
2. **`specstream_join_crm_accounts`**: joins internal CRM account models against staged SpecStream vendor stack and live web search outputs (`GET https://api.specstream.ai/v1/web-search`, $1 per 1,000 calls on `speed=fast`).
3. **Buyable datasets** (`POST https://api.specstream.ai/v1/agent/lists`): ingest purchased CSV datasets directly into your raw landing schema via API key or x402 machine payments.

## Quick setup in dbt

1. Copy `specstream_source_macro.sql` into your dbt project `macros/` folder.
2. Load any purchased SpecStream CSV or API output into your `specstream_raw` warehouse schema. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Declare `specstream_raw` in `models/sources.yml` and call `specstream_stage_subprocessors` inside a staging SQL model.
4. Run `dbt run` and `dbt test` to publish verified source URLs into downstream BI marts.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
