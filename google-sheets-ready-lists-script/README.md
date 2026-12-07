# Google Sheets Ready Lists Script

Google Apps Script custom function `=SPECSTREAM_LISTS("private equity funds")` calling keyless `/v1/data/lists/search`.

SpecStream indexes 107,380,702+ live verified CSV and Excel datasets across 334+ sharded families and 66 languages. Every dataset is available as a $15 to $99 single download via instant Stripe Checkout (Apple Pay, Google Pay, Card, Link, Klarna, Revolut Pay, Cartes Bancaires, Bancontact, BLIK, Pix, KakaoPay, NaverPay, Satispay, Amazon Pay, no account required), or with the $49/month Starter Monthly Pro Pass (5,000 rows plus $49 API credit), $199/month Growth Pro Pass, and $2 free sign up credit.

## Endpoints Used

* Keyless Search API: `GET https://specstream.ai/v1/data/lists/search?q=...`
* Live MCP Server: `POST https://specstream.ai/mcp` (`find_ready_list`, Official MCP Registry 1.4.4)
* MCP Server Card: https://specstream.ai/.well-known/mcp/server-card.json
* Full Catalog Index: https://specstream.ai/llms-full.txt
* Live Dataset Hub: https://specstream.ai/data/global-b2b-deep-matrix-v2-lists
