# SpecStream for n8n

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This importable n8n workflow monitors vendor subprocessor disclosures through the SpecStream EU DORA API and discovers live x402 buyable list endpoints on a daily schedule.

## What this workflow does

1. Triggers every 24 hours via `Daily Schedule Trigger`.
2. Calls `GET https://api.specstream.ai/v1/data/dora/subprocessors` with an idempotency key so retries are never billed twice.
3. Normalizes `B_05.01` subprocessor rows into individual n8n items ready for Slack, HubSpot, Postgres, or Google Sheets.
4. Queries `https://specstream.ai/.well-known/x402.json` and `https://api.specstream.ai/v1/agent/lists` for automated machine payment list discovery.

## Import into n8n

1. Open your n8n workspace and select **Import from File**.
2. Choose `specstream_subprocessor_monitor_workflow.json`.
3. Set the `SPECSTREAM_API_KEY` environment variable in n8n (new accounts start with $2 of credit at [SpecStream Pricing](https://specstream.ai/pricing)).
4. Update the target domain in **Set Target Vendors** and click **Test Workflow**.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
