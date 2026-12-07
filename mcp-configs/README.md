# SpecStream MCP Configs

[![SpecStream Datasets](https://api.specstream.ai/v1/badge/dataset?family=all)](https://specstream.ai/data)

The live web data engine. One platform to build, search, extract, enrich, map, and monitor data across the entire web.

Ready to copy MCP configuration files for 8 AI editors and agent clients, all connected to the live SpecStream MCP server at `https://api.specstream.ai/mcp`.

## Included configurations

1. **Claude Desktop** (`claude-desktop.json`): copy into `claude_desktop_config.json` to connect Claude to live web search, page reading, research reports, and structured datasets.
2. **Cursor** (`cursor.json`): copy into `.cursor/mcp.json` or `~/.cursor/mcp.json`.
3. **Windsurf** (`windsurf.json`): copy into `~/.codeium/windsurf/mcp_config.json`.
4. **Cline** (`cline.json`): copy into your Cline `cline_mcp_settings.json` file.
5. **VS Code** (`vscode.json`): copy into `.vscode/mcp.json` for GitHub Copilot and VS Code MCP support.
6. **Zed** (`zed.json`): merge into `~/.config/zed/settings.json` under `context_servers`.
7. **Goose** (`goose.yaml`): merge into `~/.config/goose/config.yaml` under `extensions`.
8. **Continue** (`continue.json`): merge into `~/.continue/config.json` under `experimental`.

## Quick setup

1. Create a free SpecStream account ($2 of credit on signup, no card required) at [SpecStream Pricing](https://specstream.ai/pricing) and generate an API key.
2. Copy the configuration file for your editor and replace `YOUR_SPECSTREAM_API_KEY` with your key.
3. Restart your editor and ask your assistant to search the live web, inspect EU DORA subprocessors, or extract structured rows with verified source URLs.
4. Optional: pay per call with no API key using x402 machine payments documented at [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json).

## Pricing and resources

* Ready to download datasets: [https://specstream.ai/data](https://specstream.ai/data)
* Pricing and API keys: [https://specstream.ai/pricing](https://specstream.ai/pricing)
* Full API documentation: [https://specstream.ai/docs](https://specstream.ai/docs)
* Machine payment x402 discovery: [https://specstream.ai/.well-known/x402.json](https://specstream.ai/.well-known/x402.json)
