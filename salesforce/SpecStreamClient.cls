/**
 * SpecStream Salesforce Apex HTTP Callout Client
 *
 * Provides live web search and EU DORA subprocessor lookup directly from
 * Salesforce Apex triggers, Flow Invocable Actions, and Lightning Web Components.
 *
 * Named Credential recommended: SpecStreamAPI (https://api.specstream.ai)
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */
public with sharing class SpecStreamClient {
    public static final String BASE_URL = 'https://api.specstream.ai';
    public static final String X402_DISCOVERY_URL = 'https://specstream.ai/.well-known/x402.json';

    public class SpecStreamException extends Exception {}

    public class SearchResult {
        @AuraEnabled public String title;
        @AuraEnabled public String url;
        @AuraEnabled public String snippet;
        @AuraEnabled public String rawJson;
    }

    public class FlowRequest {
        @InvocableVariable(required=true label='Query or Vendor Name')
        public String query;
        @InvocableVariable(required=true label='SpecStream API Key')
        public String apiKey;
    }

    public static SearchResult webSearch(String query, String apiKey) {
        String endpoint = BASE_URL + '/v1/web-search?q='
            + EncodingUtil.urlEncode(query, 'UTF-8')
            + '&speed=fast&limit=5';

        HttpRequest req = new HttpRequest();
        req.setEndpoint(endpoint);
        req.setMethod('GET');
        req.setHeader('Authorization', 'Bearer ' + apiKey);
        req.setHeader('Accept', 'application/json');
        req.setTimeout(30000);

        Http http = new Http();
        HttpResponse res = http.send(req);
        if (res.getStatusCode() < 200 || res.getStatusCode() >= 300) {
            throw new SpecStreamException(
                'SpecStream web search failed with status ' + res.getStatusCode() + ': ' + res.getBody()
            );
        }

        Map<String, Object> parsed = (Map<String, Object>) JSON.deserializeUntyped(res.getBody());
        SearchResult out = new SearchResult();
        out.rawJson = res.getBody();

        List<Object> results = (List<Object>) parsed.get('results');
        if (results != null && !results.isEmpty()) {
            Map<String, Object> first = (Map<String, Object>) results[0];
            out.title = (String) first.get('title');
            out.url = (String) first.get('url');
            out.snippet = (String) first.get('snippet');
        }
        return out;
    }

    public static String lookupSubprocessors(String vendorName, String apiKey) {
        String endpoint = BASE_URL + '/v1/data/dora/subprocessors?vendor='
            + EncodingUtil.urlEncode(vendorName, 'UTF-8')
            + '&limit=50';

        HttpRequest req = new HttpRequest();
        req.setEndpoint(endpoint);
        req.setMethod('GET');
        req.setHeader('Authorization', 'Bearer ' + apiKey);
        req.setHeader('Accept', 'application/json');
        req.setTimeout(30000);

        Http http = new Http();
        HttpResponse res = http.send(req);
        if (res.getStatusCode() < 200 || res.getStatusCode() >= 300) {
            throw new SpecStreamException(
                'SpecStream subprocessor lookup failed with status ' + res.getStatusCode() + ': ' + res.getBody()
            );
        }
        return res.getBody();
    }

    @InvocableMethod(label='SpecStream Live Web Search' description='Search the live web with SpecStream API')
    public static List<String> invokeWebSearch(List<FlowRequest> requests) {
        List<String> outputs = new List<String>();
        for (FlowRequest r : requests) {
            SearchResult res = webSearch(r.query, r.apiKey);
            outputs.add(res.snippet != null ? res.snippet : res.rawJson);
        }
        return outputs;
    }
}
