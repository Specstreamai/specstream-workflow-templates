# SpecStream for CrewAI

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

This CrewAI Python toolset provides `BaseTool` wrappers for live SpecStream web search, EU DORA subprocessor disclosures, and structured dataset orders across multi agent crews.

## Included tools

1. **`SpecStreamWebSearchTool`**: queries `GET https://api.specstream.ai/v1/web-search` for ranked live results with primary source URLs.
2. **`SpecStreamDoraSubprocessorsTool`**: fetches `GET https://api.specstream.ai/v1/data/dora/subprocessors` vendor trust center records.
3. **`SpecStreamAgentListsTool`**: calls `POST https://api.specstream.ai/v1/agent/lists` via API key or x402 payment header.

## Quick setup

1. Install dependencies with `pip install crewai`.
2. Export your API key as `SPECSTREAM_API_KEY`. New accounts receive $2 of credit with no card at [SpecStream Pricing](https://specstream.ai/pricing).
3. Copy `specstream_crewai_tool.py` into your agent project.
4. Pass `get_specstream_crewai_tools()` into `Agent(tools=...)` for research, compliance, or outbound crews.

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
