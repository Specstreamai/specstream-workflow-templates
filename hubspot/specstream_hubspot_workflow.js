/**
 * SpecStream HubSpot Operations Hub Custom Coded Workflow Action
 *
 * Enriches HubSpot Company records on creation or update using SpecStream
 * live web search and EU DORA subprocessor intelligence.
 *
 * Required HubSpot Secret:
 *   SPECSTREAM_API_KEY (from https://specstream.ai/pricing)
 *
 * Required Input Properties:
 *   companyName (name)
 *   companyDomain (domain)
 */

const SPECSTREAM_BASE = "https://api.specstream.ai";

async function fetchJson(url, apiKey) {
  const response = await fetch(url, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${apiKey}`,
      Accept: "application/json",
      "User-Agent": "specstream-hubspot-workflow/1.0",
    },
  });
  if (!response.ok) {
    const body = await response.text();
    throw new Error(`SpecStream API error ${response.status}: ${body.slice(0, 300)}`);
  }
  return response.json();
}

exports.main = async (event, callback) => {
  const apiKey = process.env.SPECSTREAM_API_KEY;
  if (!apiKey) {
    throw new Error("Missing SPECSTREAM_API_KEY secret in HubSpot workflow action.");
  }

  const companyName = (event.inputFields.companyName || "").trim();
  const companyDomain = (event.inputFields.companyDomain || "").trim();
  const target = companyDomain || companyName;

  if (!target) {
    callback({
      outputFields: {
        specstream_status: "skipped_missing_target",
        specstream_summary: "",
        specstream_source_url: "",
        specstream_subprocessor_count: 0,
      },
    });
    return;
  }

  const searchUrl = `${SPECSTREAM_BASE}/v1/web-search?q=${encodeURIComponent(
    `${target} pricing enterprise customers compliance`
  )}&speed=fast&limit=5`;

  const doraUrl = `${SPECSTREAM_BASE}/v1/data/dora/subprocessors?vendor=${encodeURIComponent(
    companyName || companyDomain
  )}&limit=50`;

  const [searchPayload, doraPayload] = await Promise.all([
    fetchJson(searchUrl, apiKey),
    fetchJson(doraUrl, apiKey),
  ]);

  const top = (searchPayload.results && searchPayload.results[0]) || {};
  const subRows = doraPayload.rows || doraPayload.data || [];

  callback({
    outputFields: {
      specstream_status: "enriched",
      specstream_summary: top.snippet || searchPayload.answer || "",
      specstream_source_url: top.url || "",
      specstream_subprocessor_count: subRows.length,
      specstream_x402_discovery: "https://specstream.ai/.well-known/x402.json",
    },
  });
};
