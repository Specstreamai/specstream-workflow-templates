/**
 * SpecStream Activepieces Action
 *
 * Open-source automation action connecting Activepieces flows to SpecStream live web search,
 * EU DORA subprocessor registers, and autonomous buyable list orders (API key or x402).
 *
 * Endpoints:
 *   GET  https://api.specstream.ai/v1/web-search
 *   GET  https://api.specstream.ai/v1/data/dora/subprocessors
 *   POST https://api.specstream.ai/v1/agent/lists
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

export const SPECSTREAM_API_BASE = "https://api.specstream.ai";
export const SPECSTREAM_X402_DISCOVERY = "https://specstream.ai/.well-known/x402.json";

export interface ActivepiecesSpecStreamInput {
  operation: "web_search" | "dora_subprocessors" | "order_dataset";
  query?: string;
  vendor?: string;
  prompt?: string;
  limit?: number;
  apiKey?: string;
  paymentSignature?: string;
}

export async function runSpecStreamActivepiecesAction(
  input: ActivepiecesSpecStreamInput,
): Promise<unknown> {
  const headers: Record<string, string> = {
    Accept: "application/json",
    "User-Agent": "specstream-activepieces-action/1.0",
  };
  const token = input.apiKey || process.env.SPECSTREAM_API_KEY || "";
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }
  if (input.paymentSignature) {
    headers["PAYMENT-SIGNATURE"] = input.paymentSignature;
  }

  const limit = String(input.limit ?? 25);

  if (input.operation === "web_search") {
    const params = new URLSearchParams({ q: input.query || "", speed: "fast", limit });
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/web-search?${params.toString()}`, { headers });
    if (!res.ok) {
      throw new Error(`SpecStream web search failed: ${res.status}`);
    }
    return res.json();
  }

  if (input.operation === "dora_subprocessors") {
    const params = new URLSearchParams({ vendor: input.vendor || "", limit });
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${params.toString()}`, { headers });
    if (!res.ok) {
      throw new Error(`SpecStream DORA lookup failed: ${res.status}`);
    }
    return res.json();
  }

  if (input.operation === "order_dataset") {
    headers["Content-Type"] = "application/json";
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/agent/lists`, {
      method: "POST",
      headers,
      body: JSON.stringify({ prompt: input.prompt || "", format: "csv" }),
    });
    if (!res.ok) {
      throw new Error(`SpecStream dataset order failed: ${res.status}`);
    }
    return res.json();
  }

  throw new Error(`Unsupported SpecStream operation: ${String(input.operation)}`);
}

export const specstreamActivepiecesAction = {
  name: "specstream_live_web_data",
  displayName: "SpecStream Live Web Data",
  description: "Search the live web, query EU DORA subprocessors, or order a structured dataset.",
  run: runSpecStreamActivepiecesAction,
};
