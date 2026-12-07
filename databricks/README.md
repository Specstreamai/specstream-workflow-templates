# SpecStream for Databricks

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Databricks PySpark UDF module enriches Unity Catalog and Delta Lake tables with live SpecStream web search snippets and EU DORA subprocessor registers directly inside Spark SQL and Python notebooks.

## Included Spark functions

1. **`specstream_web_search`** (`GET https://api.specstream.ai/v1/web-search`): enriches Delta rows with live web snippets and verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream_dora_subprocessors`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): joins vendor tables against published subprocessor disclosures and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **`order_buyable_dataset`** (`POST https://api.specstream.ai/v1/agent/lists`): orders structured CSV datasets for Databricks Auto Loader ingestion via API key or x402 machine payments.

## Quick setup in Databricks

1. Store your API key in Databricks Secrets (`dbutils.secrets.get("specstream", "api_key")`). New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
2. Upload `specstream_spark_udf.py` to your workspace repo or cluster library.
3. Call `register_specstream_udfs(spark, api_key=...)` at the top of your notebook or job.
4. Run `enrich_delta_accounts(spark, "main.crm.accounts")` or invoke `specstream_web_search` in Spark SQL.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
