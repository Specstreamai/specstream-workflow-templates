/**
 * SpecStream Vercel AI SDK Tools
 *
 * Ready-to-register `tool()` definitions for `generateText` and `streamText`
 * using SpecStream live web search, EU DORA subprocessor registers, and x402 orders.
 *
 * Endpoints:
 *   GET  https://api.specstream.ai/v1/web-search
 *   GET  https://api.specstream.ai/v1/data/dora/subprocessors
 *   POST https://api.specstream.ai/v1/agent/lists
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

import { tool } from "ai";
import { z } from "zod";

export const SPECSTREAM_API_BASE = "https://api.specstream.ai";
export const SPECSTREAM_X402_DISCOVERY = "https://specstream.ai/.well-known/x402.json";

function buildHeaders(apiKey?: string, paymentSignature?: string): Record<string, string> {
  const headers: Record<string, string> = {
    Accept: "application/json",
    "User-Agent": "specstream-vercel-ai-sdk/1.0",
  };
  const token = apiKey || process.env.SPECSTREAM_API_KEY || "";
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }
  if (paymentSignature) {
    headers["PAYMENT-SIGNATURE"] = paymentSignature;
  }
  return headers;
}

export function createSpecStreamTools(apiKey?: string) {
  return {
    specstreamWebSearch: tool({
      description: "Search the live web via SpecStream and return ranked results with verified source URLs.",
      parameters: z.object({
        query: z.string().describe("Plain text search query"),
        speed: z.enum(["fast", "standard"]).default("fast"),
        limit: z.number().int().min(1).max(25).default(10),
      }),
      execute: async ({ query, speed, limit }) => {
        const params = new URLSearchParams({ q: query, speed, limit: String(limit) });
        const res = await fetch(`${SPECSTREAM_API_BASE}/v1/web-search?${params.toString()}`, {
          headers: buildHeaders(apiKey),
        });
        if (!res.ok) {
          throw new Error(`SpecStream web search failed: ${res.status}`);
        }
        return res.json();
      },
    }),

    specstreamDoraSubprocessors: tool({
      description: "Fetch verified vendor subprocessor disclosures and EU DORA register rows.",
      parameters: z.object({
        vendor: z.string().describe("SaaS vendor name"),
        limit: z.number().int().min(1).max(500).default(100),
      }),
      execute: async ({ vendor, limit }) => {
        const params = new URLSearchParams({ vendor, limit: String(limit) });
        const res = await fetch(`${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${params.toString()}`, {
          headers: buildHeaders(apiKey),
        });
        if (!res.ok) {
          throw new Error(`SpecStream DORA lookup failed: ${res.status}`);
        }
        return res.json();
      },
    }),

    specstreamOrderDataset: tool({
      description: "Order a structured dataset from POST /v1/agent/lists via API key or x402 payment.",
      parameters: z.object({
        prompt: z.string().describe("Dataset request in plain words"),
        format: z.enum(["csv", "json"]).default("csv"),
        paymentSignature: z.string().optional(),
      }),
      execute: async ({ prompt, format, paymentSignature }) => {
        const headers = buildHeaders(apiKey, paymentSignature);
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
      },
    }),
  };
}
