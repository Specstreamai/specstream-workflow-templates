# SpecStream for Google Sheets

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This ready to paste Google Apps Script adds live `=SPECSTREAM_SEARCH()` and `=SPECSTREAM_SUBPROCESSORS()` custom formulas directly to any Google Sheet.

## Included custom functions

1. `=SPECSTREAM_SEARCH(query, maxResults)`: runs a fast live web search against `https://api.specstream.ai/v1/web-search` ($1 per 1,000 searches) and spills Title, URL, Snippet, and Read At columns.
2. `=SPECSTREAM_SUBPROCESSORS(domain)`: queries `https://api.specstream.ai/v1/data/dora/subprocessors` and spills Subprocessor, LEI, Country, and Service columns.

## Quick setup in Google Sheets

1. Open your Google Sheet and click **Extensions** then **Apps Script**.
2. Paste the contents of `specstream_apps_script.gs` into `Code.gs` and click **Save**.
3. Reload the spreadsheet, open the new **SpecStream** menu, and click **Set API Key**. New accounts start with $2 of credit at [SpecStream Pricing](https://specstream.ai/pricing).
4. Enter `=SPECSTREAM_SEARCH("Stripe EU DORA trust center", 5)` or `=SPECSTREAM_SUBPROCESSORS("stripe.com")` in any cell.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
