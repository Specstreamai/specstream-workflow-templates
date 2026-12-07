# SpecStream for Looker Studio

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Looker Studio Community Connector streams live SpecStream web search results and EU DORA subprocessor registers straight into Google Looker Studio reports using Apps Script.

## Included data sources

1. **Live Web Search** (`GET https://api.specstream.ai/v1/web-search`): pulls live web snippets and verified source URLs into Looker Studio tables ($1 per 1,000 calls on `speed=fast`).
2. **EU DORA Subprocessors** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): visualizes published vendor subprocessor registers (`B_05.01` and `B_05.02`) alongside direct source links.
3. **Buyable datasets** (`POST https://api.specstream.ai/v1/agent/lists`): order full CSV datasets for BigQuery or Google Sheets backing tables via API key or x402 machine payments.

## Quick setup in Looker Studio

1. Open [Google Apps Script](https://script.google.com) and create a new project with `specstream_community_connector.gs`.
2. Deploy the project as a Looker Studio Community Connector and open the deployment link in Looker Studio.
3. Paste your `SPECSTREAM_API_KEY` when prompted for credentials. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
4. Pick either Live Web Search or EU DORA Subprocessors, enter your query or vendor name, and build charts directly on verified rows.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
