# SpecStream for Zapier

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Zapier Webhooks recipe connects any Zap trigger to SpecStream live web search, subprocessor lookups, and structured list endpoints with no custom server required.

## Included steps

1. **Catch Hook**: receives `domain`, `query`, and `list_request` from your CRM, form, or spreadsheet trigger.
2. **Custom Request (Web Search)**: posts to `https://api.specstream.ai/v1/web-search` using `speed=fast` ($1 per 1,000 searches) and extracts `data.answer.value` and `data.sources[0].url`.
3. **GET Request (Subprocessors)**: queries `https://api.specstream.ai/v1/data/dora/subprocessors` for published vendor subprocessors and GLEIF LEI rows.
4. **POST Request (Structured Lists)**: submits `https://api.specstream.ai/v1/agent/lists` to preview or launch a structured dataset run.

## Quick setup in Zapier

1. Create a new Zap and choose **Webhooks by Zapier** as your trigger or action.
2. Copy the URL, method, headers, and JSON body from `specstream_webhooks_recipe.json`.
3. Replace `{{SPECSTREAM_API_KEY}}` with your API key from [SpecStream Pricing](https://specstream.ai/pricing) ($2 free credit on signup, no card required).
4. Map the returned JSON fields into Google Sheets, HubSpot, Salesforce, Slack, or Notion.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
