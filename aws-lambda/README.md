# SpecStream for AWS Lambda

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This zero dependency Python AWS Lambda handler runs SpecStream live web search, EU DORA subprocessor registers, and autonomous dataset orders behind API Gateway or EventBridge.

## Supported operations

1. **`web_search`**: runs `GET https://api.specstream.ai/v1/web-search` with verified source URLs ($1 per 1,000 calls on `speed=fast`).
2. **`dora_subprocessors`**: queries `GET https://api.specstream.ai/v1/data/dora/subprocessors` for EU DORA `B_05.01` and `B_05.02` vendor rows.
3. **`order_dataset`**: submits `POST https://api.specstream.ai/v1/agent/lists` using an API key or x402 machine payment.

## Quick setup

1. Upload `specstream_lambda_handler.py` to an AWS Lambda Python 3.12 function with handler `specstream_lambda_handler.lambda_handler`.
2. Add `SPECSTREAM_API_KEY` as a Lambda environment variable. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Invoke with `{"operation": "dora_subprocessors", "vendor": "Stripe", "limit": 50}`.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
