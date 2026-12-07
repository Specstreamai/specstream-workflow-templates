# SpecStream for HubSpot

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This HubSpot Operations Hub custom coded workflow action enriches Company records automatically with live SpecStream web search summaries, verified source URLs, and EU DORA subprocessor counts.

## Included endpoints

1. **Web Search Enrichment** (`GET https://api.specstream.ai/v1/web-search`): retrieves live company positioning, pricing, and compliance signals ($1 per 1,000 calls on `speed=fast`).
2. **Subprocessor and DORA Lookup** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): returns published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **Buyable List Request** (`POST https://api.specstream.ai/v1/agent/lists`): order structured lead and vendor datasets via API key or x402 machine payments.

## Quick setup in HubSpot

1. Open **Automation**, then **Workflows**, and create a Company based workflow.
2. Add a **Custom code** action using the Node.js 20 runtime.
3. Add a workflow secret named `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
4. Map input properties `companyName` (`name`) and `companyDomain` (`domain`), paste `specstream_hubspot_workflow.js`, and copy output fields into your CRM properties.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
