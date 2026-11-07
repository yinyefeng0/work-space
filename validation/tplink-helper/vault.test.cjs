/* Run with Node.js. Every password here is fictional test data. */
const { test } = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const path = require('node:path');
const { webcrypto } = require('node:crypto');
const source = fs.readFileSync(path.join(__dirname, '../../tplink-password-helper/background.js'), 'utf8');

function storage(data = {}) {
  return {
    data, level: null,
    async get(key) { return { [key]: structuredClone(data[key]) }; },
    async set(items) { Object.assign(data, structuredClone(items)); },
    async remove(key) { delete data[key]; },
    async setAccessLevel({ accessLevel }) { this.level = accessLevel; }
  };
}

function start(local, session) {
  let listener;
  const context = vm.createContext({
    crypto: webcrypto, TextEncoder, TextDecoder, URL, Uint8Array, btoa, atob,
    chrome: {
      storage: { local, session },
      runtime: { id: 'test-extension', getURL: file => `chrome-extension://test-extension/${file}`,
        onMessage: { addListener(fn) { listener = fn; } } }
    }
  });
  vm.runInContext(source, context);
  return (op, data = {}, sender = { id: 'test-extension', frameId: 0, url: 'https://tplinkmodem.net/' }) => new Promise(resolve => {
    listener({ channel: 'tplink-password-helper-v1', op, data }, sender, result => resolve(structuredClone(result)));
  });
}

test('Encrypted vault CRUD, restart persistence, wrong passwords, authorization and concurrent writes', async () => {
  const local = storage();
  let session = storage();
  let api = start(local, session);
  let result = await api('status');
  assert.deepEqual(result.result, { exists: false, locked: true });
  assert.equal(local.level, 'TRUSTED_CONTEXTS');
  assert.equal(session.level, 'TRUSTED_CONTEXTS');
  assert.equal((await api('setup', { password: 'short' })).ok, false);
  assert.equal((await api('setup', { password: 'Fictional-master-2026!' })).ok, true);
  assert.equal((await api('setup', { password: 'Overwrite-attempt!' })).ok, false);
  await Promise.all([
    api('save', { label: 'Router A', password: 'Not-a-real-router-password-A' }),
    api('save', { label: '<img src=x onerror=alert(1)>', password: '  Keep exact spaces  ' })
  ]);
  result = await api('list');
  assert.equal(result.result.length, 2, 'concurrent saves must not lose an entry');
  assert.equal(result.result.some(record => 'password' in record), false, 'lists must omit secrets');
  assert.equal(JSON.stringify(local.data).includes('Not-a-real-router-password-A'), false);
  assert.equal(JSON.stringify(local.data).includes('Router A'), false, 'labels are also encrypted');
  const first = result.result.find(record => record.label === 'Router A');
  const second = result.result.find(record => record.id !== first.id);
  assert.equal((await api('use', { id: second.id })).result.password, '  Keep exact spaces  ');
  assert.equal((await api('list')).result[0].id, second.id, 'most recently used entry comes first');
  const oldIv = local.data['tplink-password-vault-v1'].iv;
  await api('save', { id: first.id, label: 'Router A updated', password: 'Fictional-updated-password' });
  assert.notEqual(local.data['tplink-password-vault-v1'].iv, oldIv);
  assert.equal((await api('get', { id: first.id })).result.password, 'Fictional-updated-password');
  assert.equal((await api('save', { label: '   ', password: 'x' })).ok, false);
  assert.equal((await api('save', { id: 'missing', label: 'A', password: 'x' })).ok, false);
  const ciphertext = local.data['tplink-password-vault-v1'].ciphertext;
  for (const sender of [
    { id: 'other-extension', frameId: 0, url: 'https://tplinkmodem.net/' },
    { id: 'test-extension', frameId: 0, url: 'https://tplinkmodem.net.evil.example/' },
    { id: 'test-extension', frameId: 1, url: 'https://tplinkmodem.net/' },
    { id: 'test-extension', frameId: 0, url: 'https://example.com/' }
  ]) assert.equal((await api('delete', { id: first.id }, sender)).ok, false);
  assert.equal(local.data['tplink-password-vault-v1'].ciphertext, ciphertext);
  api = start(local, session); // Background worker restart keeps the browser-session key.
  assert.equal((await api('list')).result.length, 2);
  await api('lock');
  assert.equal((await api('get', { id: first.id })).ok, false);
  assert.equal((await api('unlock', { password: 'Wrong-master-password' })).ok, false);
  assert.equal((await api('status')).result.locked, true);
  assert.equal((await api('unlock', { password: 'Fictional-master-2026!' })).ok, true);
  await api('delete', { id: first.id });
  assert.equal((await api('use', { id: first.id })).ok, false);
  session = storage(); // A new browser session requires unlock, but preserves the vault.
  api = start(local, session);
  assert.deepEqual((await api('status')).result, { exists: true, locked: true });
  assert.equal((await api('unlock', { password: 'Fictional-master-2026!' })).ok, true);
  assert.equal((await api('list')).result.length, 1);
  assert.equal((await api('get', { id: second.id })).result.password, '  Keep exact spaces  ');
  assert.equal((await api('list', {}, { id: 'test-extension', url: 'chrome-extension://test-extension/manager.html' })).ok, true);
});
