-- SpecStream BigQuery Remote Function + Cloud Run Bridge Reference
--
-- Calls SpecStream live web search and EU DORA subprocessor lookups directly
-- from BigQuery SQL queries via a Cloud Run HTTP bridge.
--
-- SpecStream endpoints bridged by Cloud Run:
--   GET https://api.specstream.ai/v1/web-search
--   GET https://api.specstream.ai/v1/data/dora/subprocessors
--   POST https://api.specstream.ai/v1/agent/lists
--
-- Pricing & API keys: https://specstream.ai/pricing
-- x402 discovery: https://specstream.ai/.well-known/x402.json

-- 1. Create the BigQuery Remote Function for live web search enrichment
CREATE OR REPLACE FUNCTION `your_project.specstream.web_search`(query STRING)
RETURNS JSON
REMOTE WITH CONNECTION `your_project.us.specstream_cloud_run_conn`
OPTIONS (
  endpoint = 'https://specstream-bq-bridge-YOUR_HASH-uc.a.run.app/v1/web-search',
  max_batching_rows = 20
);

-- 2. Create the BigQuery Remote Function for EU DORA subprocessor lookups
CREATE OR REPLACE FUNCTION `your_project.specstream.dora_subprocessors`(vendor STRING)
RETURNS JSON
REMOTE WITH CONNECTION `your_project.us.specstream_cloud_run_conn`
OPTIONS (
  endpoint = 'https://specstream-bq-bridge-YOUR_HASH-uc.a.run.app/v1/data/dora/subprocessors',
  max_batching_rows = 20
);

-- 3. Example enrichment query joining warehouse accounts with live SpecStream data
SELECT
  a.account_id,
  a.company_name,
  a.domain,
  JSON_VALUE(`your_project.specstream.web_search`(CONCAT(a.domain, ' enterprise pricing')), '$.results[0].snippet') AS live_snippet,
  JSON_VALUE(`your_project.specstream.web_search`(CONCAT(a.domain, ' enterprise pricing')), '$.results[0].url') AS source_url,
  `your_project.specstream.dora_subprocessors`(a.company_name) AS dora_subprocessors_json
FROM `your_project.crm.accounts` AS a
WHERE a.domain IS NOT NULL
LIMIT 100;
