/**
 * SpecStream Google Sheets Custom Functions
 * Docs: https://specstream.ai/docs
 * Data catalog: https://specstream.ai/data
 * Pricing: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

const SPECSTREAM_BASE_URL = "https://api.specstream.ai";
const SPECSTREAM_KEY_PROP = "SPECSTREAM_API_KEY";

/**
 * Adds a SpecStream menu to Google Sheets for saving the API key.
 */
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu("SpecStream")
    .addItem("Set API Key", "setSpecStreamApiKey")
    .addToUi();
}

/**
 * Prompts the user to store their SpecStream API key in UserProperties.
 */
function setSpecStreamApiKey() {
  const ui = SpreadsheetApp.getUi();
  const response = ui.prompt(
    "SpecStream API Key",
    "Paste your SpecStream API key (from https://specstream.ai/workspace):",
    ui.ButtonSet.OK_CANCEL
  );
  if (response.getSelectedButton() === ui.Button.OK) {
    const key = response.getResponseText().trim();
    PropertiesService.getUserProperties().setProperty(SPECSTREAM_KEY_PROP, key);
    ui.alert("SpecStream API key saved.");
  }
}

/**
 * Retrieves the stored SpecStream API key.
 * @return {string}
 */
function getSpecStreamApiKey_() {
  const key = PropertiesService.getUserProperties().getProperty(SPECSTREAM_KEY_PROP);
  if (!key) {
    throw new Error("Missing SPECSTREAM_API_KEY. Open the SpecStream menu and choose Set API Key.");
  }
  return key;
}

/**
 * Runs a live SpecStream web search and returns ranked rows (Title, URL, Snippet, Read At).
 *
 * @param {string} query Search question in plain words.
 * @param {number} maxResults Optional number of results (1 to 20, default 5).
 * @return {Array<Array<string>>} Table of search results.
 * @customfunction
 */
function SPECSTREAM_SEARCH(query, maxResults) {
  if (!query || String(query).trim() === "") {
    return [["Provide a search query"]];
  }
  const num = Math.min(Math.max(Number(maxResults) || 5, 1), 20);
  const url =
    SPECSTREAM_BASE_URL +
    "/v1/web-search?q=" +
    encodeURIComponent(String(query).trim()) +
    "&speed=fast&num=" +
    num;

  const response = UrlFetchApp.fetch(url, {
    method: "get",
    headers: {
      Authorization: "Bearer " + getSpecStreamApiKey_(),
      Accept: "application/json"
    },
    muteHttpExceptions: true
  });

  const code = response.getResponseCode();
  const payload = JSON.parse(response.getContentText());
  if (code !== 200 || !payload.data) {
    const msg = (payload.error && payload.error.message) || ("HTTP " + code);
    throw new Error("SpecStream search failed: " + msg);
  }

  const sources = payload.data.sources || [];
  if (sources.length === 0) {
    return [["No results found"]];
  }

  const rows = [["Title", "URL", "Snippet", "Read At"]];
  for (let i = 0; i < sources.length; i++) {
    const s = sources[i];
    rows.push([
      s.title || "",
      s.url || "",
      s.snippet || "",
      s.read_at || ""
    ]);
  }
  return rows;
}

/**
 * Fetches published vendor subprocessors and EU DORA rows for a domain.
 *
 * @param {string} domain Vendor root domain such as "stripe.com".
 * @return {Array<Array<string>>} Table of subprocessors.
 * @customfunction
 */
function SPECSTREAM_SUBPROCESSORS(domain) {
  if (!domain || String(domain).trim() === "") {
    return [["Provide a domain such as stripe.com"]];
  }
  const cleanDomain = String(domain).trim().toLowerCase();
  const url =
    SPECSTREAM_BASE_URL +
    "/v1/data/dora/subprocessors?domain=" +
    encodeURIComponent(cleanDomain) +
    "&format=json";

  const response = UrlFetchApp.fetch(url, {
    method: "get",
    headers: {
      Authorization: "Bearer " + getSpecStreamApiKey_(),
      Accept: "application/json"
    },
    muteHttpExceptions: true
  });

  const code = response.getResponseCode();
  if (code === 404) {
    return [["No tracked subprocessor list found for " + cleanDomain]];
  }
  const payload = JSON.parse(response.getContentText());
  if (code !== 200) {
    const msg = (payload.error && payload.error.message) || ("HTTP " + code);
    throw new Error("SpecStream subprocessor lookup failed: " + msg);
  }

  const data = payload.data || payload;
  const list = data.b_05_01 || data.subprocessors || [];
  if (list.length === 0) {
    return [["No subprocessors listed for " + cleanDomain]];
  }

  const rows = [["Subprocessor", "LEI", "Country", "Service"]];
  for (let i = 0; i < list.length; i++) {
    const item = list[i];
    rows.push([
      item.provider_name || item.name || "",
      item.lei || item.provider_lei || "",
      item.country || item.jurisdiction || "",
      item.service || item.purpose || ""
    ]);
  }
  return rows;
}
