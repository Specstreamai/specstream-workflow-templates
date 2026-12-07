/**
 * SpecStream community connector for Looker Studio.
 *
 * A data source is one of the person's SpecStream lists. Its columns become fields and its
 * rows are read from the list's CSV export. The connector only reads; it never starts paid work.
 */
const SPECSTREAM_ORIGIN_ = 'https://api.specstream.ai';
const API_KEY_ = 'specstream_api_key';
const HELP_URL_ = 'https://specstream.ai/docs/integrations/looker-studio';
const cc = DataStudioApp.createCommunityConnector();

// ---- Sign-in: the person's SpecStream API key ---------------------------------------------
function getAuthType() {
  return cc.newAuthTypeResponse()
    .setAuthType(cc.AuthType.KEY)
    .setHelpUrl(HELP_URL_)
    .build();
}

function setCredentials(request) {
  const key = request && request.key;
  if (typeof key !== 'string' || !/^[\x21-\x7e]{1,16384}$/.test(key) || !account_(key)) {
    return {errorCode: 'INVALID_CREDENTIALS'};
  }
  PropertiesService.getUserProperties().setProperty(API_KEY_, key);
  return {errorCode: 'NONE'};
}

function isAuthValid() {
  const key = PropertiesService.getUserProperties().getProperty(API_KEY_);
  return !!key && !!account_(key);
}

function resetAuth() {
  PropertiesService.getUserProperties().deleteProperty(API_KEY_);
}

function isAdminUser() {
  return false;
}

function account_(key) {
  try {
    const response = UrlFetchApp.fetch(SPECSTREAM_ORIGIN_ + '/v1/me', {
      method: 'get', muteHttpExceptions: true, followRedirects: false,
      headers: {Authorization: 'Bearer ' + key, Accept: 'application/json'},
    });
    if (response.getResponseCode() !== 200) return null;
    const data = (JSON.parse(response.getContentText()) || {}).data || {};
    return data.account_id ? data : null;
  } catch (error) {
    return null;
  }
}

// ---- Configuration: which list ---------------------------------------------------------------
function getConfig() {
  const config = cc.getConfig();
  config.newInfo().setId('about').setText(
    'Pick one of your SpecStream lists. Each column becomes a field, and every row keeps the ' +
    'page it was read from. Make a list at specstream.ai first if you have none.');
  const select = config.newSelectSingle()
    .setId('list')
    .setName('List')
    .setHelpText('Your lists, newest first.');
  lists_().forEach(function (list) {
    select.addOption(config.newOptionBuilder().setLabel(label_(list)).setValue(list.id));
  });
  return config.build();
}

function lists_() {
  const found = [];
  let after = '';
  for (let page = 0; page < 5; page++) {
    const data = api_('/v1/workspace/collections?limit=100&sort=recent' +
      (after ? '&after=' + encodeURIComponent(after) : ''));
    (data.collections || []).forEach(function (item) { found.push(item); });
    after = data.next_after || '';
    if (!after) break;
  }
  return found;
}

function label_(list) {
  const name = String(list.name || list.id).replace(/\s+/g, ' ').trim();
  const rows = typeof list.row_count === 'number' ? ' (' + list.row_count + ' rows)' : '';
  return (name.length > 110 ? name.slice(0, 109) + '…' : name) + rows;
}

// ---- Schema and data ---------------------------------------------------------------------------
function getSchema(request) {
  return {schema: fields_(table_(listId_(request))).build()};
}

function getData(request) {
  const table = table_(listId_(request));
  const all = fields_(table);
  const wanted = request.fields.map(function (field) { return field.name; });
  const requested = all.forIds(wanted);
  const columns = wanted.map(function (id) { return table.ids.indexOf(id); });
  const types = wanted.map(function (id) { return table.types[table.ids.indexOf(id)]; });
  const rows = table.rows.map(function (row) {
    return {values: columns.map(function (index, i) { return value_(row[index], types[i]); })};
  });
  return {schema: requested.build(), rows: rows};
}

function listId_(request) {
  const id = request && request.configParams && request.configParams.list;
  if (typeof id !== 'string' || !/^[A-Za-z0-9_-]{1,128}$/.test(id)) {
    fail_('Pick one of your SpecStream lists in the data source settings.');
  }
  return id;
}

// One list as a table: header, field ids, types and rows. Cached for five minutes per person,
// so a report with several charts reads the list once.
function table_(id) {
  const cache = CacheService.getUserCache();
  const cached = cache.get('list:' + id);
  if (cached) return JSON.parse(cached);
  const response = UrlFetchApp.fetch(
    SPECSTREAM_ORIGIN_ + '/v1/workspace/collections/' + encodeURIComponent(id) + '/export?format=csv', {
      method: 'get', muteHttpExceptions: true, followRedirects: false,
      headers: {Authorization: 'Bearer ' + key_(), Accept: 'text/csv'},
    });
  const code = response.getResponseCode();
  if (code === 401 || code === 403) fail_('SpecStream refused the API key for this list. Reconnect the data source.');
  if (code === 404 || code === 410) fail_('This list is no longer available in SpecStream.');
  if (code !== 200) fail_('SpecStream did not return the list. Try again in a minute.');
  const csv = Utilities.parseCsv(response.getContentText().replace(/^﻿/, ''));
  if (!csv.length) fail_('This list has no columns yet.');
  const header = csv[0];
  const rows = csv.slice(1).map(function (row) { return row.map(cell_); })
    .filter(function (row) { return row.some(function (cell) { return cell !== ''; }); });
  const ids = [];
  header.forEach(function (name, index) {
    let id = String(name).toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_+|_+$/g, '') || 'column';
    if (/^[0-9]/.test(id)) id = 'c_' + id;
    while (ids.indexOf(id) >= 0) id = id + '_' + index;
    ids.push(id);
  });
  const types = header.map(function (name, index) { return type_(name, rows.map(function (row) { return row[index]; })); });
  const table = {header: header, ids: ids, types: types, rows: rows};
  const text = JSON.stringify(table);
  if (text.length < 95000) cache.put('list:' + id, text, 300);
  return table;
}

// The export marks a value it couldn't read as "Couldn't check" and quotes cells that start
// with = + - @ so spreadsheets don't run them; a report wants the plain value.
function cell_(cell) {
  const text = String(cell === undefined ? '' : cell);
  if (text === "Couldn't check") return '';
  return /^'[=+\-@]/.test(text) ? text.slice(1) : text;
}

function type_(name, values) {
  const present = values.filter(function (v) { return v !== '' && v !== undefined; });
  if (!present.length) return 'TEXT';
  if (present.every(function (v) { return /^https?:\/\/\S+$/i.test(v); })) return 'URL';
  if (present.every(function (v) { return /^-?\d+(\.\d+)?$/.test(v); })) return 'NUMBER';
  if (/^(lat|latitude)$/i.test(name)) return 'LATITUDE';
  if (/^(lng|lon|long|longitude)$/i.test(name)) return 'LONGITUDE';
  return 'TEXT';
}

function fields_(table) {
  const fields = cc.getFields();
  const types = cc.FieldType;
  table.header.forEach(function (name, index) {
    const type = table.types[index];
    fields.newDimension()
      .setId(table.ids[index])
      .setName(String(name) || table.ids[index])
      .setType(type === 'URL' ? types.URL : type === 'NUMBER' ? types.NUMBER :
        type === 'LATITUDE' ? types.LATITUDE : type === 'LONGITUDE' ? types.LONGITUDE : types.TEXT);
  });
  return fields;
}

function value_(cell, type) {
  if (cell === undefined || cell === '') return type === 'NUMBER' ? null : '';
  return type === 'NUMBER' ? Number(cell) : String(cell);
}

// ---- Helpers -----------------------------------------------------------------------------------
function key_() {
  const key = PropertiesService.getUserProperties().getProperty(API_KEY_);
  if (!key) fail_('Connect your SpecStream API key first.');
  return key;
}

function api_(path) {
  const response = UrlFetchApp.fetch(SPECSTREAM_ORIGIN_ + path, {
    method: 'get', muteHttpExceptions: true, followRedirects: false,
    headers: {Authorization: 'Bearer ' + key_(), Accept: 'application/json'},
  });
  if (response.getResponseCode() !== 200) fail_('SpecStream did not return your lists. Reconnect the data source.');
  const payload = JSON.parse(response.getContentText());
  if (!payload || !payload.data) fail_('SpecStream did not return your lists.');
  return payload.data;
}

function fail_(message) {
  cc.newUserError().setText(message).setDebugText(message).throwException();
}
