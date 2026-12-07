"""SpecStream Databricks PySpark UDF & Delta Table Loader.

Registers reusable PySpark UDFs in Databricks notebooks and jobs to enrich
Delta Lake tables with live SpecStream web search results and EU DORA
subprocessor registers.

Endpoints:
  GET  https://api.specstream.ai/v1/web-search
  GET  https://api.specstream.ai/v1/data/dora/subprocessors
  POST https://api.specstream.ai/v1/agent/lists

Pricing & API keys: https://specstream.ai/pricing
x402 discovery: https://specstream.ai/.well-known/x402.json
"""

from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from typing import Any

from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import StringType

API_BASE = "https://api.specstream.ai"
X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json"


def _fetch_json(path: str, params: dict[str, Any], api_key: str) -> str:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    url = f"{API_BASE}{path}?{query}"
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "specstream-databricks-udf/1.0",
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def register_specstream_udfs(spark: SparkSession, api_key: str | None = None) -> None:
    """Register specstream_web_search and specstream_dora_subprocessors SQL UDFs."""
    resolved_key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()
    if not resolved_key:
        raise ValueError("Set SPECSTREAM_API_KEY or pass api_key from dbutils.secrets.get(...)")

    def _web_search(query: str | None) -> str:
        if not query or not query.strip():
            return "{}"
        return _fetch_json("/v1/web-search", {"q": query, "speed": "fast", "limit": 3}, resolved_key)

    def _dora_subprocessors(vendor: str | None) -> str:
        if not vendor or not vendor.strip():
            return "{}"
        return _fetch_json("/v1/data/dora/subprocessors", {"vendor": vendor, "limit": 50}, resolved_key)

    spark.udf.register("specstream_web_search", _web_search, StringType())
    spark.udf.register("specstream_dora_subprocessors", _dora_subprocessors, StringType())


def enrich_delta_accounts(spark: SparkSession, table_name: str, api_key: str | None = None) -> DataFrame:
    """Enrich a Databricks Unity Catalog / Delta table with live SpecStream data."""
    register_specstream_udfs(spark, api_key=api_key)
    df = spark.table(table_name)
    return (
        df.withColumn(
            "specstream_search_json",
            F.expr("specstream_web_search(concat(domain, ' enterprise pricing'))"),
        )
        .withColumn(
            "specstream_dora_json",
            F.expr("specstream_dora_subprocessors(company_name)"),
        )
    )


def order_buyable_dataset(
    prompt: str,
    *,
    api_key: str | None = None,
    payment_signature: str | None = None,
) -> dict[str, Any]:
    """Order a buyable CSV/JSON dataset via POST /v1/agent/lists for Auto Loader ingestion."""
    key = api_key or os.environ.get("SPECSTREAM_API_KEY", "").strip()
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    if payment_signature:
        headers["PAYMENT-SIGNATURE"] = payment_signature
    payload = json.dumps({"prompt": prompt, "format": "csv"}).encode("utf-8")
    req = urllib.request.Request(f"{API_BASE}/v1/agent/lists", data=payload, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))
