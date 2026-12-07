-- SpecStream DuckDB HTTPFS Queries
--
-- Queries purchased SpecStream CSV and Parquet exports and live SpecStream
-- JSON API endpoints directly inside DuckDB SQL with zero Python glue.
--
-- SpecStream endpoints:
--   GET  https://api.specstream.ai/v1/web-search
--   GET  https://api.specstream.ai/v1/data/dora/subprocessors
--   POST https://api.specstream.ai/v1/agent/lists
--
-- Pricing & API keys: https://specstream.ai/pricing
-- x402 discovery: https://specstream.ai/.well-known/x402.json

INSTALL httpfs;
LOAD httpfs;

-- 1. Inspect the public SpecStream x402 machine payment discovery manifest
SELECT *
FROM read_json_auto('https://specstream.ai/.well-known/x402.json');

-- 2. Stream a purchased SpecStream CSV export directly from HTTPS or local disk
CREATE OR REPLACE TABLE specstream_subprocessors AS
SELECT *
FROM read_csv_auto(
  'specstream_export.csv',
  header = true,
  ignore_errors = true
);

-- 3. Join local CRM accounts against SpecStream subprocessor rows by domain
SELECT
  a.account_id,
  a.company_name,
  a.domain,
  s.subprocessor_name,
  s.source_url
FROM read_csv_auto('crm_accounts.csv', header = true) AS a
LEFT JOIN specstream_subprocessors AS s
  ON LOWER(TRIM(a.domain)) = LOWER(TRIM(s.company_domain))
WHERE a.domain IS NOT NULL
LIMIT 100;

-- 4. Export enriched segment directly to Parquet for BI or downstream notebooks
COPY (
  SELECT *
  FROM specstream_subprocessors
  WHERE source_url IS NOT NULL
) TO 'specstream_verified_segment.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
