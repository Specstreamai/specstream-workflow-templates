/**
 * SpecStream Pipedream Component Action
 *
 * Ready-to-run Pipedream ESM action exposing SpecStream live web search,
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

export default {
  name: "SpecStream Live Web Data Action",
  description: "Query SpecStream live web search, EU DORA subprocessors, or order a structured dataset.",
  key: "specstream_live_web_data_action",
  version: "0.1.0",
  type: "action",
  props: {
    operation: {
      type: "string",
      label: "Operation",
      options: ["web_search", "dora_subprocessors", "order_dataset"],
      default: "web_search",
    },
    query: {
      type: "string",
      label: "Search Query",
      optional: true,
    },
    vendor: {
      type: "string",
      label: "Vendor Name",
      optional: true,
    },
    prompt: {
      type: "string",
      label: "Dataset Prompt",
      optional: true,
    },
    limit: {
      type: "integer",
      label: "Row Limit",
      default: 25,
    },
    apiKey: {
      type: "string",
      label: "SpecStream API Key",
      secret: true,
      optional: true,
    },
    paymentSignature: {
      type: "string",
      label: "x402 Payment Signature",
      optional: true,
    },
  },
  async run({ $ }) {
    const headers = {
      Accept: "application/json",
      "User-Agent": "specstream-pipedream-action/1.0",
    };
    const token = this.apiKey || process.env.SPECSTREAM_API_KEY || "";
    if (token) {
      headers.Authorization = `Bearer ${token}`;
    }
    if (this.paymentSignature) {
      headers["PAYMENT-SIGNATURE"] = this.paymentSignature;
    }

    let url = "";
    let init = { method: "GET", headers };

    if (this.operation === "web_search") {
      const params = new URLSearchParams({ q: this.query || "", speed: "fast", limit: String(this.limit) });
      url = `${SPECSTREAM_API_BASE}/v1/web-search?${params.toString()}`;
    } else if (this.operation === "dora_subprocessors") {
      const params = new URLSearchParams({ vendor: this.vendor || "", limit: String(this.limit) });
      url = `${SPECSTREAM_API_BASE}/v1/data/dora/subprocessors?${params.toString()}`;
    } else if (this.operation === "order_dataset") {
      url = `${SPECSTREAM_API_BASE}/v1/agent/lists`;
      init = {
        method: "POST",
        headers: { ...headers, "Content-Type": "application/json" },
        body: JSON.stringify({ prompt: this.prompt || "", format: "csv" }),
      };
    } else {
      throw new Error(`Unsupported SpecStream operation: ${this.operation}`);
    }

    const res = await fetch(url, init);
    if (!res.ok) {
      throw new Error(`SpecStream API request failed: ${res.status}`);
    }
    const data = await res.json();
    $.export("$summary", `Completed SpecStream ${this.operation}`);
    return data;
  },
};
