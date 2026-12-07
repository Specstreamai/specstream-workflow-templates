/**
 * SpecStream Looker Studio Community Connector (Google Apps Script)
 *
 * Connects Looker Studio dashboards directly to SpecStream live web search
 * and EU DORA subprocessor endpoints.
 *
 * Endpoints:
 *   GET  https://api.specstream.ai/v1/web-search
 *   GET  https://api.specstream.ai/v1/data/dora/subprocessors
 *   POST https://api.specstream.ai/v1/agent/lists
 *
 * Pricing & API keys: https://specstream.ai/pricing
 * x402 discovery: https://specstream.ai/.well-known/x402.json
 */

var API_BASE = 'https://api.specstream.ai';
var X402_DISCOVERY_URL = 'https://specstream.ai/.well-known/x402.json';

function getAuthType() {
  var cc = DataStudioApp.createCommunityConnector();
  return cc.newAuthTypeResponse().setAuthType(cc.AuthType.KEY).build();
}

function setCredentials(request) {
  var key = request.key;
  PropertiesService.getUserProperties().setProperty('SPECSTREAM_API_KEY', key);
  return { errorCode: 'NONE' };
}

function isAuthValid() {
  var key = PropertiesService.getUserProperties().getProperty('SPECSTREAM_API_KEY');
  return Boolean(key && key.length > 0);
}

function resetAuth() {
  PropertiesService.getUserProperties().deleteProperty('SPECSTREAM_API_KEY');
}

function getConfig() {
  var cc = DataStudioApp.createCommunityConnector();
  var config = cc.getConfig();
  config
    .newSelectSingle()
    .setId('endpoint')
    .setName('SpecStream Endpoint')
    .addOption(config.newOptionBuilder().setLabel('Live Web Search').setValue('web_search'))
    .addOption(config.newOptionBuilder().setLabel('EU DORA Subprocessors').setValue('dora_subprocessors'));
  config
    .newTextInput()
    .setId('query')
    .setName('Search Query or Vendor Name')
    .setPlaceholder('Anthropic');
  return config.build();
}

function getFields() {
  var cc = DataStudioApp.createCommunityConnector();
  var fields = cc.getFields();
  var types = cc.FieldType;
  fields.newDimension().setId('title').setName('Title or Company').setType(types.TEXT);
  fields.newDimension().setId('snippet').setName('Snippet or Scope').setType(types.TEXT);
  fields.newDimension().setId('source_url').setName('Source URL').setType(types.URL);
  return fields;
}

function getSchema() {
  return { schema: getFields().build() };
}

function getData(request) {
  var key = PropertiesService.getUserProperties().getProperty('SPECSTREAM_API_KEY');
  var params = request.configParams || {};
  var endpoint = params.endpoint || 'web_search';
  var query = encodeURIComponent(params.query || 'Anthropic');
  var url =
    endpoint === 'dora_subprocessors'
      ? API_BASE + '/v1/data/dora/subprocessors?vendor=' + query + '&limit=50'
      : API_BASE + '/v1/web-search?q=' + query + '&speed=fast&limit=20';

  var response = UrlFetchApp.fetch(url, {
    method: 'get',
    headers: {
      Authorization: 'Bearer ' + key,
      Accept: 'application/json'
    },
    muteHttpExceptions: true
  });

  var payload = JSON.parse(response.getContentText() || '{}');
  var items = payload.results || payload.subprocessors || payload.items || [];
  var requestedFields = getFields().forIds(
    request.fields.map(function (f) {
      return f.name;
    })
  );

  var rows = items.map(function (item) {
    var values = requestedFields.asArray().map(function (field) {
      var id = field.getId();
      if (id === 'title') return String(item.title || item.company_name || item.subprocessor_name || '');
      if (id === 'snippet') return String(item.snippet || item.service_scope || '');
      if (id === 'source_url') return String(item.url || item.source_url || '');
      return '';
    });
    return { values: values };
  });

  return {
    schema: requestedFields.build(),
    rows: rows
  };
}
