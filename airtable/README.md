# SpecStream for Airtable

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Airtable Scripting Extension enriches vendor and company records with live SpecStream web search answers, source URLs, and EU DORA subprocessor rows.

## Included calls

1. **Web Search Enrichment** (`GET https://api.specstream.ai/v1/web-search`): runs a fast web search ($1 per 1,000 calls on `speed=fast`) and writes the top snippet and source URL into your Airtable fields.
2. **Subprocessor and DORA Lookup** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): fetches published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`) with GLEIF LEI identifiers.
3. **Buyable List Request** (`POST https://api.specstream.ai/v1/agent/lists`): request custom structured datasets with per call pricing via API key or x402 machine payments.

## Quick setup in Airtable

1. Open your Airtable base and add the **Scripting** extension from the Extensions menu.
2. Paste the contents of `specstream_airtable_script.js` into the script editor.
3. Click **Settings** in the extension sidebar, enter your SpecStream API key, and map your input and output columns. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
4. Click **Run** to enrich up to 50 records per batch with live web evidence and subprocessor data.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
