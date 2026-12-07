/**
 * SpecStream Cloudflare Worker
 *
 * Edge serverless proxy and enrichment worker backed by SpecStream live web search,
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

export interface Env {
  SPECSTREAM_API_KEY?: string;
}

function buildHeaders(env: Env, paymentSignature?: string | null): Record<string, string> {
  const headers: Record<string, string> = {
    Accept: "application/json",
    "User-Agent": "specstream-cloudflare-worker/1.0",
  };
  if (env.SPECSTREAM_API_KEY) {
    headers.Authorization = `Bearer ${env.SPECSTREAM_API_KEY}`;
  }
  if (paymentSignature) {
    headers["PAYMENT-SIGNATURE"] = paymentSignature;
  }
  return headers;
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    const paymentSig = request.headers.get("PAYMENT-SIGNATURE");

    if (url.pathname === "/search") {
      const q = url.searchParams.get("q") || "";
      const speed = url.searchParams.get("speed") || "fast";
      const limit = url.searchParams.get("limit") || "10";
      const upstream = `${SPECSTREAM_API_BASE}/v1/web-search?${new URLSearchParams({ q, speed, limit })}`;
      const res = await fetch(upstream, { headers: buildHeaders(env, paymentSig) });
      return new Response(res.body, { status: res.status, headers: { "Content-Type": "application/json" } });
    }

    if (url.pathname === "/dora") {
      const vendor = url.searchParams.get("vendor") || "";
      const limit = url.searchParams.get("limit") || "100";
      const upstream = `${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${new URLSearchParams({ vendor, limit })}`;
      const res = await fetch(upstream, { headers: buildHeaders(env, paymentSig) });
      return new Response(res.body, { status: res.status, headers: { "Content-Type": "application/json" } });
    }

    if (url.pathname === "/order" && request.method === "POST") {
      const headers = buildHeaders(env, paymentSig);
      headers["Content-Type"] = "application/json";
      const body = await request.text();
      const res = await fetch(`${SPECSTREAM_API_BASE}/v1/agent/lists`, {
        method: "POST",
        headers,
        body,
      });
      return new Response(res.body, { status: res.status, headers: { "Content-Type": "application/json" } });
    }

    return new Response(
      JSON.stringify({
        service: "specstream-cloudflare-worker",
        routes: ["/search?q=...", "/dora?vendor=...", "POST /order"],
        x402Discovery: SPECSTREAM_X402_DISCOVERY,
      }),
      { status: 200, headers: { "Content-Type": "application/json" } },
    );
  },
};
