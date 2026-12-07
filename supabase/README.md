# SpecStream for Supabase

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This Supabase Deno Edge Function proxies SpecStream live web search, EU DORA subprocessor lookups, and x402 buyable dataset requests from your frontend or mobile app without exposing API keys in the browser.

## Included actions

1. **`search`** (`GET https://api.specstream.ai/v1/web-search`): runs a live web search ($1 per 1,000 calls on `speed=fast`) with verified source URLs and snippets.
2. **`subprocessors`** (`GET https://api.specstream.ai/v1/data/dora/subprocessors`): queries published vendor subprocessors and EU DORA Register of Information rows (`B_05.01` and `B_05.02`).
3. **`lists`** (`POST https://api.specstream.ai/v1/agent/lists`): submits a buyable list request using either `SPECSTREAM_API_KEY` or a forwarded `PAYMENT-SIGNATURE` x402 header.

## Quick setup in Supabase

1. Create a new Edge Function folder at `supabase/functions/specstream-proxy/index.ts` and copy `specstream_edge_function.ts` into it.
2. Store your SpecStream API key with `supabase secrets set SPECSTREAM_API_KEY=YOUR_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Deploy with `supabase functions deploy specstream-proxy`.
4. Invoke the function from your Supabase client with `{ action: "search", q: "your query", speed: "fast" }`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
