# SpecStream for Clay

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This recipe connects Clay HTTP API enrichment columns directly to SpecStream for live web search, subprocessor lookups, and structured list requests.

## Included enrichments

1. **Web Search Enrichment** (`GET https://api.specstream.ai/v1/web-search`): runs a fast web search ($1 per 1,000 calls on `speed=fast`) and maps the top answer, source URL, snippet, and read time into Clay columns.
2. **Subprocessor and DORA Lookup** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): returns published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`) with GLEIF LEI identifiers.
3. **Buyable List Request** (`POST https://api.specstream.ai/v1/agent/lists`): submits a structured list request with per call pricing via API key or x402 machine payments.

## Quick setup in Clay

1. Open your Clay table and click **Add Enrichment** then **HTTP API**.
2. Copy the method, endpoint URL, query parameters, and headers from `specstream_http_enrichment.json`.
3. Add your SpecStream API key as `Authorization: Bearer YOUR_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
4. Map the JSONPath fields in `output_mapping` to new Clay columns and run on a sample of 5 rows before scaling to the full table.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
