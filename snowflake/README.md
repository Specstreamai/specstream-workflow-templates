# SpecStream for Snowflake

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Snowflake External Access Integration template enriches warehouse tables directly in SQL with live SpecStream web search snippets and EU DORA subprocessor registers without standing up external middleware.

## Included Snowflake functions

1. **`specstream_web_search`** (`GET https://api.specstream.ai/v1/web-search`): enriches Snowflake rows with live web snippets and verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream_dora_subprocessors`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): joins vendor tables against published subprocessor disclosures and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **Buyable datasets** (`POST https://api.specstream.ai/v1/agent/lists`): order structured CSV and JSON datasets for `COPY INTO` staging via API key or x402 machine payments.

## Quick setup in Snowflake

1. Open a Snowsight SQL worksheet with a role permitted to create network rules and external access integrations.
2. Replace `REPLACE_WITH_YOUR_SPECSTREAM_API_KEY` in `specstream_external_function.sql` with your key. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Run the DDL statements to register `specstream_access_int` and both Python UDFs.
4. Query `specstream_web_search` and `specstream_dora_subprocessors` directly inside standard Snowflake `SELECT` statements.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
