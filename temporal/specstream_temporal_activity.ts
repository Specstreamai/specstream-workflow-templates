/**
 * SpecStream Temporal TypeScript Activities
 *
 * Durable workflow activities backed by SpecStream live web search,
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

export interface SpecStreamAuth {
  apiKey?: string;
  paymentSignature?: string;
}

function buildHeaders(auth?: SpecStreamAuth): Record<string, string> {
  const headers: Record<string, string> = {
    Accept: "application/json",
    "User-Agent": "specstream-temporal-activity/1.0",
  };
  const token = auth?.apiKey || process.env.SPECSTREAM_API_KEY || "";
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }
  if (auth?.paymentSignature) {
    headers["PAYMENT-SIGNATURE"] = auth.paymentSignature;
  }
  return headers;
}

export async function specstreamWebSearchActivity(
  query: string,
  speed: "fast" | "standard" = "fast",
  limit = 10,
  auth?: SpecStreamAuth,
): Promise<unknown> {
  const params = new URLSearchParams({ q: query, speed, limit: String(limit) });
  const res = await fetch(`${SPECSTREAM_API_BASE}/v1/web-search?${params.toString()}`, {
    headers: buildHeaders(auth),
  });
  if (!res.ok) {
    throw new Error(`SpecStream web search failed: ${res.status}`);
  }
  return res.json();
}

export async function specstreamDoraSubprocessorsActivity(
  vendor: string,
  limit = 100,
  auth?: SpecStreamAuth,
): Promise<unknown> {
  const params = new URLSearchParams({ vendor, limit: String(limit) });
  const res = await fetch(`${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${params.toString()}`, {
    headers: buildHeaders(auth),
  });
  if (!res.ok) {
    throw new Error(`SpecStream DORA lookup failed: ${res.status}`);
  }
  return res.json();
}

export async function specstreamOrderDatasetActivity(
  prompt: string,
  format: "csv" | "json" = "csv",
  auth?: SpecStreamAuth,
): Promise<unknown> {
  const headers = buildHeaders(auth);
  headers["Content-Type"] = "application/json";
  const res = await fetch(`${SPECSTREAM_API_BASE}/v1/agent/lists`, {
    method: "POST",
    headers,
    body: JSON.stringify({ prompt, format }),
  });
  if (!res.ok) {
    throw new Error(`SpecStream dataset order failed: ${res.status}`);
  }
  return res.json();
}

export const specstreamTemporalActivities = {
  specstreamWebSearchActivity,
  specstreamDoraSubprocessorsActivity,
  specstreamOrderDatasetActivity,
};
