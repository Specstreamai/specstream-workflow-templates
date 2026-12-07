/**
 * SpecStream Vercel AI SDK Ready Lists Connector.
 *
 * Searches 52,491,242+ live structured CSV and Excel datasets across 297+ families
 * and 66 languages with zero API key required, plus live MCP find_ready_list calls.
 */

export const SPECSTREAM_CATALOG_SEARCH_URL = "https://specstream.ai/v1/data/lists/search";
export const SPECSTREAM_MCP_URL = "https://specstream.ai/mcp";

export interface ReadyListItem {
  family: string;
  title: string;
  page: string;
  rows: number;
  price_usd?: number;
}

export async function searchReadyLists(query: string, limit = 5): Promise<{ lists: ReadyListItem[] }> {
  const url = `${SPECSTREAM_CATALOG_SEARCH_URL}?q=${encodeURIComponent(query)}&limit=${limit}`;
  const resp = await fetch(url, {
    headers: {
      Accept: "application/json",
      "User-Agent": "specstream-vercel-ai-sdk-ready-lists/1.0",
    },
  });
  if (!resp.ok) {
    throw new Error(`SpecStream catalog search failed: ${resp.status}`);
  }
  return resp.json();
}

export async function mcpFindReadyList(query: string): Promise<Record<string, unknown>> {
  const resp = await fetch(SPECSTREAM_MCP_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
      "User-Agent": "specstream-vercel-ai-sdk-ready-lists/1.0",
    },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "tools/call",
      params: {
        name: "find_ready_list",
        arguments: { query },
      },
    }),
  });
  if (!resp.ok) {
    throw new Error(`SpecStream MCP call failed: ${resp.status}`);
  }
  return resp.json();
}

export const specstreamReadyListsTool = {
  name: "find_ready_list",
  description:
    "Search 52,491,242+ live structured CSV and Excel datasets on SpecStream and return matching lists with Markdown URLs and guest Stripe Checkout links.",
  parameters: {
    type: "object",
    properties: {
      query: { type: "string", description: "Dataset query in plain words" },
    },
    required: ["query"],
  },
  execute: async ({ query }: { query: string }) => mcpFindReadyList(query),
};
