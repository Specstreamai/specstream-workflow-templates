/**
 * SpecStream Supabase Deno Edge Function
 *
 * Securely proxies SpecStream live web search, EU DORA subprocessor lookups,
 * and x402 buyable dataset requests from Supabase apps without exposing your
 * SPECSTREAM_API_KEY to browser clients.
 *
 * Deploy:
 *   supabase secrets set SPECSTREAM_API_KEY=your_key
 *   supabase functions deploy specstream-proxy
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

const SPECSTREAM_BASE = "https://api.specstream.ai";
const X402_DISCOVERY_URL = "https://specstream.ai/.well-known/x402.json";

const CORS_HEADERS: Record<string, string> = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, payment-signature",
  "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
};

interface ProxyRequestBody {
  action?: "search" | "subprocessors" | "lists";
  q?: string;
  vendor?: string;
  prompt?: string;
  speed?: "fast" | "balanced" | "deep";
  limit?: number;
}

Deno.serve(async (req: Request): Promise<Response> => {
  if (req.method === "OPTIONS") {
    return new Response("ok", { headers: CORS_HEADERS });
  }

  const apiKey = Deno.env.get("SPECSTREAM_API_KEY") ?? "";
  const paymentSignature = req.headers.get("payment-signature") ?? "";

  if (!apiKey && !paymentSignature) {
    return new Response(
      JSON.stringify({
        error: "Missing SPECSTREAM_API_KEY secret or x402 payment-signature header.",
        x402_discovery: X402_DISCOVERY_URL,
      }),
      { status: 401, headers: { ...CORS_HEADERS, "Content-Type": "application/json" } },
    );
  }

  const body: ProxyRequestBody = req.method === "POST" ? await req.json() : {};
  const action = body.action ?? "search";
  const limit = Math.min(Math.max(Number(body.limit ?? 10), 1), 100);

  const upstreamHeaders: Record<string, string> = {
    Accept: "application/json",
    "Content-Type": "application/json",
  };
  if (apiKey) {
    upstreamHeaders["Authorization"] = `Bearer ${apiKey}`;
  }
  if (paymentSignature) {
    upstreamHeaders["PAYMENT-SIGNATURE"] = paymentSignature;
  }

  let upstreamUrl = "";
  let method = "GET";
  let payload: string | undefined = undefined;

  if (action === "subprocessors") {
    const vendor = encodeURIComponent(body.vendor ?? "");
    upstreamUrl = `${SPECSTREAM_BASE}/v1/data/dora/subprocessors?vendor=${vendor}&limit=${limit}`;
  } else if (action === "lists") {
    method = "POST";
    upstreamUrl = `${SPECSTREAM_BASE}/v1/agent/lists`;
    payload = JSON.stringify({ prompt: body.prompt ?? "", limit });
  } else {
    const q = encodeURIComponent(body.q ?? "");
    const speed = encodeURIComponent(body.speed ?? "fast");
    upstreamUrl = `${SPECSTREAM_BASE}/v1/web-search?q=${q}&speed=${speed}&limit=${limit}`;
  }

  const upstream = await fetch(upstreamUrl, {
    method,
    headers: upstreamHeaders,
    body: payload,
  });

  const text = await upstream.text();
  return new Response(text, {
    status: upstream.status,
    headers: {
      ...CORS_HEADERS,
      "Content-Type": upstream.headers.get("content-type") ?? "application/json",
      "X-SpecStream-X402": X402_DISCOVERY_URL,
    },
  });
});
