# SpecStream for Salesforce

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Salesforce Apex HTTP callout client connects Account records, Flows, and Lightning Web Components to SpecStream live web search and EU DORA subprocessor lookups.

## Included methods

1. **`SpecStreamClient.webSearch`** (`GET https://api.specstream.ai/v1/web-search`): queries the live web ($1 per 1,000 calls on `speed=fast`) and returns title, source URL, and snippet.
2. **`SpecStreamClient.lookupSubprocessors`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): retrieves published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **`SpecStreamClient.invokeWebSearch`**: an `@InvocableMethod` ready for Salesforce Flow Builder automation.

## Quick setup in Salesforce

1. In Salesforce Setup, open **Remote Site Settings** and add `https://api.specstream.ai` (or configure a Named Credential).
2. Deploy `SpecStreamClient.cls` to your org via Salesforce CLI or Developer Console.
3. Create a SpecStream API key with $2 of free credit and no card required at [SpecStream Pricing](https://specstream.ai/pricing).
4. Call `SpecStreamClient.webSearch` from Apex or select **SpecStream Live Web Search** inside Flow Builder.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
