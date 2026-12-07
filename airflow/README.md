# SpecStream for Apache Airflow

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Apache Airflow operator runs live SpecStream web search, EU DORA subprocessor registers, and autonomous dataset orders directly inside scheduled DAGs.

## Supported operations

1. **`web_search`**: executes `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`dora_subprocessors`**: executes `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`order_dataset`**: executes `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Install Apache Airflow with `pip install apache-airflow`.
2. Store your API key in `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_airflow_operator.py` into your Airflow `plugins/` or `dags/` directory.
4. Instantiate `SpecStreamOperator(task_id="fetch_dora", operation="dora_subprocessors", vendor="Stripe")` inside any DAG.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
