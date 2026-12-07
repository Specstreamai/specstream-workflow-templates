/**
 * SpecStream Airtable Scripting Extension
 *
 * Enriches Airtable records with live web search answers and EU DORA
 * subprocessor rows from the SpecStream API.
 *
 * Endpoints:
 *   GET https://api.specstream.ai/v1/web-search
 *   GET https://api.specstream.ai/v1/data/dora/subprocessors
 *   POST https://api.specstream.ai/v1/agent/lists
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

const SPECSTREAM_BASE = "https://api.specstream.ai";

const config = input.config({
  title: "SpecStream Live Web Enrichment",
  description: "Pull live web search answers and EU DORA subprocessor rows into your Airtable base.",
  items: [
    input.config.text("apiKey", {
      label: "SpecStream API Key",
      description: "Bearer token from https://specstream.ai/pricing ($2 free credit, no card).",
    }),
    input.config.table("targetTable", {
      label: "Target Table",
      description: "Table containing vendor or company rows to enrich.",
    }),
    input.config.field("queryField", {
      label: "Company or Domain Field",
      parentTable: "targetTable",
    }),
    input.config.field("answerField", {
      label: "Output Answer Field",
      parentTable: "targetTable",
    }),
    input.config.field("sourceUrlField", {
      label: "Output Source URL Field",
      parentTable: "targetTable",
    }),
    input.config.field("subprocessorsField", {
      label: "Output Subprocessors JSON Field",
      parentTable: "targetTable",
    }),
  ],
});

async function specstreamSearch(query, apiKey) {
  const url = `${SPECSTREAM_BASE}/v1/web-search?q=${encodeURIComponent(query)}&speed=fast&limit=5`;
  const resp = await fetch(url, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      Accept: "application/json",
    },
  });
  if (!resp.ok) {
    throw new Error(`SpecStream web search failed (${resp.status}): ${await resp.text()}`);
  }
  return await resp.json();
}

async function specstreamSubprocessors(vendor, apiKey) {
  const url = `${SPECSTREAM_BASE}/v1/data/dora/subprocessors?vendor=${encodeURIComponent(vendor)}&limit=50`;
  const resp = await fetch(url, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      Accept: "application/json",
    },
  });
  if (!resp.ok) {
    throw new Error(`SpecStream subprocessor lookup failed (${resp.status}): ${await resp.text()}`);
  }
  return await resp.json();
}

async function run() {
  const table = config.targetTable;
  const queryResult = await table.selectRecordsAsync({
    fields: [config.queryField.id, config.answerField.id],
  });

  const updates = [];
  for (const record of queryResult.records) {
    const rawValue = record.getCellValueAsString(config.queryField.id).trim();
    if (!rawValue) {
      continue;
    }

    const searchData = await specstreamSearch(`${rawValue} official website pricing headquarters`, config.apiKey);
    const topResult = (searchData.results && searchData.results[0]) || {};

    const doraData = await specstreamSubprocessors(rawValue, config.apiKey);
    const subRows = doraData.rows || doraData.data || [];

    updates.push({
      id: record.id,
      fields: {
        [config.answerField.id]: topResult.snippet || searchData.answer || "",
        [config.sourceUrlField.id]: topResult.url || "",
        [config.subprocessorsField.id]: JSON.stringify(subRows.slice(0, 25)),
      },
    });

    if (updates.length >= 50) {
      await table.updateRecordsAsync(updates.splice(0, 50));
    }
  }

  if (updates.length > 0) {
    await table.updateRecordsAsync(updates);
  }

  output.markdown(`### SpecStream enrichment complete\nProcessed **${queryResult.records.length}** records.`);
}

await run();
