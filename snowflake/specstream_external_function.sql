-- SpecStream Snowflake External Access & Python UDF Reference
--
-- Calls SpecStream live web search and EU DORA subprocessor endpoints directly
-- from Snowflake SQL using External Access Integrations.
--
-- SpecStream endpoints:
--   GET  https://api.specstream.ai/v1/web-search
--   GET  https://api.specstream.ai/v1/data/dora/subprocessors
--   POST https://api.specstream.ai/v1/agent/lists
--
-- Pricing & API keys: https://specstream.ai/pricing
-- x402 discovery: https://specstream.ai/.well-known/x402.json

CREATE OR REPLACE NETWORK RULE specstream_api_network_rule
  MODE = EGRESS
  TYPE = HOST_PORT
  VALUE_LIST = ('api.specstream.ai:443');

CREATE OR REPLACE SECRET specstream_api_key_secret
  TYPE = GENERIC_STRING
  SECRET_STRING = 'REPLACE_WITH_YOUR_SPECSTREAM_API_KEY';

CREATE OR REPLACE EXTERNAL ACCESS INTEGRATION specstream_access_int
  ALLOWED_NETWORK_RULES = (specstream_api_network_rule)
  ALLOWED_AUTHENTICATION_SECRETS = (specstream_api_key_secret)
  ENABLED = TRUE;

CREATE OR REPLACE FUNCTION specstream_web_search(query VARCHAR)
RETURNS VARIANT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.11'
HANDLER = 'run_search'
EXTERNAL_ACCESS_INTEGRATIONS = (specstream_access_int)
SECRETS = ('api_key' = specstream_api_key_secret)
PACKAGES = ('requests')
AS
$$
import _snowflake
import requests

def run_search(query: str):
    key = _snowflake.get_generic_secret_string('api_key')
    resp = requests.get(
        'https://api.specstream.ai/v1/web-search',
        params={'q': query, 'speed': 'fast', 'limit': 3},
        headers={'Authorization': f'Bearer {key}'},
        timeout=20,
    )
    resp.raise_for_status()
    return resp.json()
$$;

CREATE OR REPLACE FUNCTION specstream_dora_subprocessors(vendor VARCHAR)
RETURNS VARIANT
LANGUAGE PYTHON
RUNTIME_VERSION = '3.11'
HANDLER = 'lookup_vendor'
EXTERNAL_ACCESS_INTEGRATIONS = (specstream_access_int)
SECRETS = ('api_key' = specstream_api_key_secret)
PACKAGES = ('requests')
AS
$$
import _snowflake
import requests

def lookup_vendor(vendor: str):
    key = _snowflake.get_generic_secret_string('api_key')
    resp = requests.get(
        'https://api.specstream.ai/v1/data/dora/subprocessors',
        params={'vendor': vendor, 'limit': 50},
        headers={'Authorization': f'Bearer {key}'},
        timeout=20,
    )
    resp.raise_for_status()
    return resp.json()
$$;

-- Example enrichment query in Snowflake SQL
SELECT
  a.account_id,
  a.company_name,
  a.domain,
  specstream_web_search(a.domain || ' enterprise pricing'):results[0]:snippet::STRING AS live_snippet,
  specstream_web_search(a.domain || ' enterprise pricing'):results[0]:url::STRING AS source_url,
  specstream_dora_subprocessors(a.company_name) AS dora_subprocessors_json
FROM crm.accounts AS a
WHERE a.domain IS NOT NULL
LIMIT 100;
