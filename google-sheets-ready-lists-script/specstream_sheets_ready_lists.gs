/**
 * Query SpecStream live verified B2B datasets directly from Google Sheets.
 * Usage: =SPECSTREAM_LISTS("private equity funds", 5)
 *
 * @param {string} query Search phrase for SpecStream 107,380,702+ live datasets.
 * @param {number} limit Optional maximum rows to return (default 5).
 * @return {Array<Array<string>>} Table of title, url, markdown_url, and buy_url.
 * @customfunction
 */
function SPECSTREAM_LISTS(query, limit) {
  var q = encodeURIComponent(String(query || "private equity funds"));
  var n = Number(limit || 5);
  var endpoint = "https://specstream.ai/v1/data/lists/search?q=" + q + "&limit=" + n;
  var resp = UrlFetchApp.fetch(endpoint, { muteHttpExceptions: true });
  if (resp.getResponseCode() !== 200) {
    throw new Error("SpecStream search failed with HTTP " + resp.getResponseCode());
  }
  var payload = JSON.parse(resp.getContentText());
  var items = payload.results || payload.lists || [];
  var rows = [["Title", "Dataset URL", "Markdown URL", "Instant Checkout URL"]];
  for (var i = 0; i < items.length; i++) {
    var it = items[i];
    rows.push([it.title || "", it.url || "", it.markdown_url || "", it.buy_url || ""]);
  }
  return rows;
}
