// SpecStream Power BI Power Query (M) Connector Script
//
// Loads live SpecStream web search results and EU DORA subprocessor registers
// directly into Power BI Desktop and Power BI Service datasets.
//
// Endpoints:
//   GET  https://api.specstream.ai/v1/web-search
//   GET  https://api.specstream.ai/v1/data/dora/subprocessors
//   POST https://api.specstream.ai/v1/agent/lists
//
// Pricing & API keys: https://specstream.ai/pricing
// x402 discovery: https://specstream.ai/.well-known/x402.json

let
    SpecStreamApiKey = "REPLACE_WITH_YOUR_SPECSTREAM_API_KEY",
    QueryText = "Anthropic",
    EndpointMode = "web_search",

    ApiBase = "https://api.specstream.ai",
    X402DiscoveryUrl = "https://specstream.ai/.well-known/x402.json",

    RelativePath =
        if EndpointMode = "dora_subprocessors" then
            "/v1/data/dora/subprocessors"
        else
            "/v1/web-search",

    QueryParams =
        if EndpointMode = "dora_subprocessors" then
            [vendor = QueryText, limit = "50"]
        else
            [q = QueryText, speed = "fast", limit = "20"],

    RawResponse = Web.Contents(
        ApiBase,
        [
            RelativePath = RelativePath,
            Query = QueryParams,
            Headers = [
                Authorization = "Bearer " & SpecStreamApiKey,
                Accept = "application/json"
            ]
        ]
    ),

    JsonDoc = Json.Document(RawResponse),
    RowList =
        if Record.HasFields(JsonDoc, "results") then
            JsonDoc[results]
        else if Record.HasFields(JsonDoc, "subprocessors") then
            JsonDoc[subprocessors]
        else
            {},

    AsTable = Table.FromList(RowList, Splitter.SplitByNothing(), {"Record"}, null, ExtraValues.Error),
    Expanded =
        if Table.IsEmpty(AsTable) then
            #table({"title", "snippet", "url"}, {})
        else
            Table.ExpandRecordColumn(
                AsTable,
                "Record",
                Record.FieldNames(AsTable{0}[Record])
            )
in
    Expanded
