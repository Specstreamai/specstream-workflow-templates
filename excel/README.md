# SpecStream for Microsoft Excel Power Query

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Microsoft Excel Power Query M connector pulls live SpecStream JSON web search results and EU DORA subprocessor CSV tables directly into Excel worksheets.

## Included M functions

1. `SpecStreamWebSearch(query, maxResults)`: calls `https://api.specstream.ai/v1/web-search` with `speed=fast` ($1 per 1,000 searches) and returns an expanded Excel table with Title, URL, Snippet, Site, and ReadAt columns.
2. `SpecStreamSubprocessorsCsv(domain)`: calls `https://api.specstream.ai/v1/data/dora/subprocessors?format=roi_csv` and loads DORA Register of Information rows directly into Power Query.

## Quick setup in Excel

1. Open Excel and select **Data** then **Get Data** then **From Other Sources** then **Blank Query**.
2. Open **Advanced Editor** in the Power Query window and paste `specstream_power_query.pq`.
3. Replace `YOUR_SPECSTREAM_API_KEY` with your key from [SpecStream Pricing](https://specstream.ai/pricing) ($2 free credit on signup, no card required).
4. Click **Done** then **Close & Load** to materialize the table in your workbook. Refresh anytime via **Data** then **Refresh All**.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
