# SpecStream for Raycast

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Raycast Script Command searches the live web and 20M+ SpecStream structured datasets directly from macOS Raycast with a single shortcut.

## Included modes

1. **Web Search** (`GET https://api.specstream.ai/v1/web-search`): runs a fast live web search ($1 per 1,000 calls on `speed=fast`) and prints titles, verified source URLs, and snippets.
2. **EU DORA Subprocessors** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): inspects published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).

## Quick setup in Raycast

1. Make the script executable with `chmod +x specstream_search.sh`.
2. Export `SPECSTREAM_API_KEY` in your shell profile. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Open Raycast Settings, select **Extensions**, click **Script Commands**, and add the folder containing `specstream_search.sh`.
4. Trigger **SpecStream Live Web Search** from Raycast, type any query or vendor name, and view live cited results immediately.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
