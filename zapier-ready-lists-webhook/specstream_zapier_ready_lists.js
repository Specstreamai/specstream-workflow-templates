// Zapier Code by Zapier (JavaScript) action for SpecStream Ready Lists
// Queries 107,380,702+ verified CSV and Excel datasets keyless via /v1/data/lists/search
const query = (inputData && inputData.query) ? String(inputData.query) : "private equity funds";
const limit = (inputData && inputData.limit) ? Number(inputData.limit) : 5;

const searchUrl = `https://specstream.ai/v1/data/lists/search?q=${encodeURIComponent(query)}&limit=${limit}`;
const response = await fetch(searchUrl, { headers: { Accept: "application/json" } });
if (!response.ok) {
  throw new Error(`SpecStream search failed: ${response.status}`);
}
const payload = await response.json();
const results = payload.results || payload.lists || [];
output = results.map((item) => ({
  title: item.title || "",
  url: item.url || "",
  markdown_url: item.markdown_url || "",
  buy_url: item.buy_url || "",
  family: item.family || "",
}));
