# SpecStream for BigQuery

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This BigQuery SQL remote function template enriches warehouse tables with live SpecStream web search results and EU DORA subprocessor records through a lightweight Cloud Run HTTP bridge.

## Included remote functions

1. **`specstream.web_search`** (bridged to `GET https://api.specstream.ai/v1/web-search`): enriches BigQuery rows with live web snippets and verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`specstream.dora_subprocessors`** (bridged to `GET https://api.specstream.ai/v1/data/dora/subprocessors`): joins vendor tables against published subprocessor lists and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **Buyable datasets** (`POST https://api.specstream.ai/v1/agent/lists`): order structured CSV and JSON datasets directly into Cloud Storage or BigQuery via API key or x402 machine payments.

## Quick setup in BigQuery

1. Create a BigQuery Cloud Resource connection (`bq mk --connection --connection_type=CLOUD_RESOURCE`) and grant the connection service account `roles/run.invoker`.
2. Deploy a minimal Cloud Run service that forwards BigQuery `calls` batches to `https://api.specstream.ai` using your `SPECSTREAM_API_KEY` secret. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Replace `your_project` and the Cloud Run endpoint in `specstream_remote_function.sql`, then run the DDL in the BigQuery SQL workspace.
4. Query `specstream.web_search` and `specstream.dora_subprocessors` directly in standard SQL `SELECT` statements.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
