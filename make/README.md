# SpecStream for Make

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This importable Make blueprint accepts a company domain and search query via webhook, enriches the record with SpecStream Web Search and EU DORA subprocessor data, and returns structured JSON.

## Included modules

1. **Custom Webhook**: receives `domain` and `query` from any CRM, form, or internal tool.
2. **HTTP Request (Web Search)**: posts to `https://api.specstream.ai/v1/web-search` with `speed=fast` ($1 per 1,000 searches) and `passages=true`.
3. **HTTP Request (Subprocessors)**: queries `https://api.specstream.ai/v1/data/dora/subprocessors` for published vendor subprocessors and GLEIF LEI identifiers.
4. **Webhook Response**: returns both structured JSON payloads to the caller.

## Import into Make

1. Create a new scenario in Make and open the bottom toolbar menu (**More** then **Import Blueprint**).
2. Upload `specstream_make_blueprint.json`.
3. Replace `{{SPECSTREAM_API_KEY}}` in modules 2 and 3 with your API key from [SpecStream Pricing](https://specstream.ai/pricing) ($2 free credit on signup, no card required).
4. Click **Run once** and send a test POST payload with `domain` and `query`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
