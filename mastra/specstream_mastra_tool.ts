/**
 * SpecStream Mastra Agent Tools
 *
 * Implements `createTool()` definitions for Mastra TypeScript agents connecting
 * to SpecStream live web search, EU DORA subprocessors, and x402 dataset orders.
 *
 * Endpoints:
 *   GET  https://api.specstream.ai/v1/web-search
 *   GET  https://api.specstream.ai/v1/data/dora/subprocessors
 *   POST https://api.specstream.ai/v1/agent/lists
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

import { createTool } from "@mastra/core/tools";
import { z } from "zod";

export const SPECSTREAM_API_BASE = "https://api.specstream.ai";
export const SPECSTREAM_X402_DISCOVERY = "https://specstream.ai/.well-known/x402.json";

function specstreamHeaders(paymentSignature?: string): Record<string, string> {
  const headers: Record<string, string> = {
    Accept: "application/json",
    "User-Agent": "specstream-mastra-tool/1.0",
  };
  const key = process.env.SPECSTREAM_API_KEY || "";
  if (key) {
    headers.Authorization = `Bearer ${key}`;
  }
  if (paymentSignature) {
    headers["PAYMENT-SIGNATURE"] = paymentSignature;
  }
  return headers;
}

export const specstreamWebSearchTool = createTool({
  id: "specstream-web-search",
  description: "Query live SpecStream web search with verified source URLs ($1 per 1,000 fast calls).",
  inputSchema: z.object({
    query: z.string(),
    speed: z.enum(["fast", "standard"]).default("fast"),
    limit: z.number().int().min(1).max(25).default(10),
  }),
  execute: async ({ context }) => {
    const qs = new URLSearchParams({
      q: context.query,
      speed: context.speed,
      limit: String(context.limit),
    });
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/web-search?${qs.toString()}`, {
      headers: specstreamHeaders(),
    });
    if (!res.ok) {
      throw new Error(`SpecStream web search HTTP ${res.status}`);
    }
    return res.json();
  },
});

export const specstreamDoraSubprocessorsTool = createTool({
  id: "specstream-dora-subprocessors",
  description: "Retrieve published vendor subprocessors and EU DORA register rows.",
  inputSchema: z.object({
    vendor: z.string(),
    limit: z.number().int().min(1).max(500).default(100),
  }),
  execute: async ({ context }) => {
    const qs = new URLSearchParams({
      vendor: context.vendor,
      limit: String(context.limit),
    });
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${qs.toString()}`, {
      headers: specstreamHeaders(),
    });
    if (!res.ok) {
      throw new Error(`SpecStream DORA lookup HTTP ${res.status}`);
    }
    return res.json();
  },
});

export const specstreamOrderDatasetTool = createTool({
  id: "specstream-order-dataset",
  description: "Order a structured dataset via POST /v1/agent/lists using API key or x402 payment.",
  inputSchema: z.object({
    prompt: z.string(),
    format: z.enum(["csv", "json"]).default("csv"),
    paymentSignature: z.string().optional(),
  }),
  execute: async ({ context }) => {
    const headers = specstreamHeaders(context.paymentSignature);
    headers["Content-Type"] = "application/json";
    const res = await fetch(`${SPECSTREAM_API_BASE}/v1/agent/lists`, {
      method: "POST",
      headers,
      body: JSON.stringify({ prompt: context.prompt, format: context.format }),
    });
    if (!res.ok) {
      throw new Error(`SpecStream dataset order HTTP ${res.status}`);
    }
    return res.json();
  },
});

export const specstreamMastraTools = {
  specstreamWebSearchTool,
  specstreamDoraSubprocessorsTool,
  specstreamOrderDatasetTool,
};
