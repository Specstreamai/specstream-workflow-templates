// SpecStream Power Query M Connector for Microsoft Excel
// Docs: https://specstream.ai/docs
// Data catalog: https://specstream.ai/data
// Pricing: https://specstream.ai/pricing
// x402 discovery: https://specstream.ai/.well-known/x402.json

let
    SpecStreamApiKey = "YOUR_SPECSTREAM_API_KEY",
    BaseUrl = "https://api.specstream.ai",

    SpecStreamWebSearch = (query as text, optional maxResults as number) as table =>
        let
            NumValue = if maxResults = null then 10 else maxResults,
            Response = Web.Contents(
                BaseUrl,
                [
                    RelativePath = "v1/web-search",
                    Query = [
                        q = query,
                        speed = "fast",
                        num = Number.ToText(NumValue)
                    ],
                    Headers = [
                        Authorization = "Bearer " & SpecStreamApiKey,
                        Accept = "application/json"
                    ]
                ]
            ),
            JsonDoc = Json.Document(Response),
            Sources = JsonDoc[data][sources],
            SourceTable = Table.FromList(Sources, Splitter.SplitByNothing(), null, null, ExtraValues.Error),
            Expanded = Table.ExpandRecordColumn(
                SourceTable,
                "Column1",
                {"title", "url", "snippet", "site", "read_at"},
                {"Title", "URL", "Snippet", "Site", "ReadAt"}
            )
        in
            Expanded,

    SpecStreamSubprocessorsCsv = (domain as text) as table =>
        let
            Response = Web.Contents(
                BaseUrl,
                [
                    RelativePath = "v1/data/dora/subprocessors",
                    Query = [
                        domain = domain,
                        format = "roi_csv"
                    ],
                    Headers = [
                        Authorization = "Bearer " & SpecStreamApiKey,
                        Accept = "text/csv"
                    ]
                ]
            ),
            ParsedCsv = Csv.Document(Response, [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
            Promoted = Table.PromoteHeaders(ParsedCsv, [PromoteAllScalars = true])
        in
            Promoted,

    DefaultOutput = SpecStreamWebSearch("Stripe EU DORA compliance", 10)
in
    DefaultOutput
