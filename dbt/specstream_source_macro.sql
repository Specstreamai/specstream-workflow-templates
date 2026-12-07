-- SpecStream dbt Source Macro & Staging Model Template
--
-- Standardizes SpecStream live web search exports, EU DORA subprocessor CSVs,
-- and buyable dataset tables inside dbt projects across Snowflake, BigQuery,
-- DuckDB, and Databricks.
--
-- SpecStream endpoints feeding dbt sources:
--   GET  https://api.specstream.ai/v1/web-search
--   GET  https://api.specstream.ai/v1/data/dora/subprocessors
--   POST https://api.specstream.ai/v1/agent/lists
--
-- Pricing & API keys: https://specstream.ai/pricing
-- x402 discovery: https://specstream.ai/.well-known/x402.json

{% macro specstream_stage_subprocessors(source_name, table_name) %}
SELECT
    LOWER(TRIM(CAST(company_domain AS VARCHAR))) AS company_domain,
    TRIM(CAST(company_name AS VARCHAR)) AS company_name,
    TRIM(CAST(subprocessor_name AS VARCHAR)) AS subprocessor_name,
    TRIM(CAST(service_scope AS VARCHAR)) AS service_scope,
    TRIM(CAST(source_url AS VARCHAR)) AS source_url,
    CAST(first_seen_at AS TIMESTAMP) AS first_seen_at,
    CAST(last_seen_at AS TIMESTAMP) AS last_seen_at
FROM {{ source(source_name, table_name) }}
WHERE source_url IS NOT NULL
{% endmacro %}

{% macro specstream_join_crm_accounts(accounts_ref, subprocessors_ref, domain_column='domain') %}
SELECT
    a.*,
    s.subprocessor_name,
    s.service_scope,
    s.source_url AS specstream_source_url,
    s.last_seen_at AS specstream_verified_at
FROM {{ ref(accounts_ref) }} AS a
LEFT JOIN {{ ref(subprocessors_ref) }} AS s
    ON LOWER(TRIM(a.{{ domain_column }})) = s.company_domain
{% endmacro %}

-- Example dbt staging model usage:
-- {{ specstream_stage_subprocessors('specstream_raw', 'dora_subprocessors') }}
