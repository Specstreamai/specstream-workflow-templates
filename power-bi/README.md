# SpecStream for Power BI

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Power Query M script loads live SpecStream web search results and EU DORA subprocessor registers directly into Power BI Desktop and Power BI Service semantic models.

## Included queries

1. **Live Web Search** (`GET https://api.specstream.ai/v1/web-search`): pulls live web snippets and verified source URLs into Power BI tables ($1 per 1,000 calls on `speed=fast`).
2. **EU DORA Subprocessors** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): loads published vendor subprocessor registers (`B_05.01` and `B_05.02`) for third party risk reporting.
3. **Buyable datasets** (`POST https://api.specstream.ai/v1/agent/lists`): order structured CSV and Excel exports for direct Power BI import via API key or x402 machine payments.

## Quick setup in Power BI

1. Open Power BI Desktop, choose **Get Data**, select **Blank Query**, and open the **Advanced Editor**.
2. Paste `specstream_power_query.pq` and replace `REPLACE_WITH_YOUR_SPECSTREAM_API_KEY` with your key. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Switch `EndpointMode` between `web_search` and `dora_subprocessors`, then set `QueryText`.
4. Click **Close & Apply** to load verified SpecStream rows and source URLs into your Power BI model.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
