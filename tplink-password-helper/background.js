"use strict";

const VAULT_KEY = "tplink-password-vault-v1";
const SESSION_KEY = "tplink-password-session-key-v1";
const CHANNEL = "tplink-password-helper-v1";
const ITERATIONS = 600000;
const encoder = new TextEncoder();
const decoder = new TextDecoder();
let queue = Promise.resolve();

const ready = Promise.all([
  chrome.storage.local.setAccessLevel({ accessLevel: "TRUSTED_CONTEXTS" }),
  chrome.storage.session.setAccessLevel({ accessLevel: "TRUSTED_CONTEXTS" })
]);

function encode(bytes) {
  let value = "";
  for (const byte of new Uint8Array(bytes)) value += String.fromCharCode(byte);
  return btoa(value);
}

function decode(value) {
  return Uint8Array.from(atob(value), char => char.charCodeAt(0));
}

function allowed(sender) {
  if (sender.id !== chrome.runtime.id) return false;
  if (sender.url === chrome.runtime.getURL("manager.html")) return true;
  try {
    const url = new URL(sender.url);
    return sender.frameId === 0 && url.hostname === "tplinkmodem.net" &&
      ["http:", "https:"].includes(url.protocol);
  } catch { return false; }
}

async function storedVault() {
  return (await chrome.storage.local.get(VAULT_KEY))[VAULT_KEY];
}

async function derive(password, salt) {
  const material = await crypto.subtle.importKey("raw", encoder.encode(password), "PBKDF2", false, ["deriveBits"]);
  return new Uint8Array(await crypto.subtle.deriveBits({ name: "PBKDF2", salt, iterations: ITERATIONS, hash: "SHA-256" }, material, 256));
}

async function aesKey(bytes) {
  return crypto.subtle.importKey("raw", bytes, "AES-GCM", false, ["encrypt", "decrypt"]);
}

async function readRecords(vault, bytes) {
  if (vault.version !== 1 || vault.iterations !== ITERATIONS) throw new Error("密码库格式不受支持。");
  const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv: decode(vault.iv) }, await aesKey(bytes), decode(vault.ciphertext));
  const records = JSON.parse(decoder.decode(plain));
  if (!Array.isArray(records)) throw new Error("密码库格式异常。");
  return records;
}

async function writeRecords(records, vault, bytes) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ciphertext = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await aesKey(bytes), encoder.encode(JSON.stringify(records)));
  await chrome.storage.local.set({ [VAULT_KEY]: {
    version: 1, iterations: ITERATIONS, salt: vault.salt, iv: encode(iv), ciphertext: encode(ciphertext)
  } });
}

async function openVault() {
  const vault = await storedVault();
  const session = (await chrome.storage.session.get(SESSION_KEY))[SESSION_KEY];
  if (!vault || !session) throw new Error("请先解锁密码库。");
  const bytes = decode(session);
  try { return { vault, bytes, records: await readRecords(vault, bytes) }; }
  catch {
    await chrome.storage.session.remove(SESSION_KEY);
    throw new Error("密码库已锁定，请重新解锁。");
  }
}

function recordById(records, id) {
  const record = records.find(item => item.id === id);
  if (!record) throw new Error("这条密码已被删除，请刷新列表。");
  return record;
}

async function handle(message) {
  await ready;
  const data = message.data || {};
  if (message.op === "status") {
    const vault = await storedVault();
    const session = (await chrome.storage.session.get(SESSION_KEY))[SESSION_KEY];
    return { exists: Boolean(vault), locked: !session };
  }
  if (message.op === "setup") {
    if (await storedVault()) throw new Error("密码库已存在，请直接解锁。");
    if (typeof data.password !== "string" || data.password.length < 8 || data.password.length > 1024) {
      throw new Error("管理密码请设置为 8–1024 个字符。");
    }
    const salt = crypto.getRandomValues(new Uint8Array(16));
    const bytes = await derive(data.password, salt);
    await writeRecords([], { salt: encode(salt) }, bytes);
    await chrome.storage.session.set({ [SESSION_KEY]: encode(bytes) });
    return {};
  }
  if (message.op === "unlock") {
    const vault = await storedVault();
    if (!vault) throw new Error("请先创建密码库。");
    if (typeof data.password !== "string" || data.password.length > 1024) throw new Error("请输入管理密码。");
    const bytes = await derive(data.password, decode(vault.salt));
    try { await readRecords(vault, bytes); }
    catch { throw new Error("管理密码不正确，或密码库文件已损坏。"); }
    await chrome.storage.session.set({ [SESSION_KEY]: encode(bytes) });
    return {};
  }
  if (message.op === "lock") {
    await chrome.storage.session.remove(SESSION_KEY);
    return {};
  }
  const state = await openVault();
  switch (message.op) {
    case "list":
      return state.records.map(({ id, label, updatedAt, lastUsedAt }) => ({ id, label, updatedAt, lastUsedAt }))
        .sort((a, b) => (b.lastUsedAt || 0) - (a.lastUsedAt || 0) || b.updatedAt - a.updatedAt);
    case "get": {
      const { id, label, password } = recordById(state.records, data.id);
      return { id, label, password };
    }
    case "save": {
      const label = typeof data.label === "string" ? data.label.trim() : "";
      if (!label || label.length > 80) throw new Error("名称需为 1–80 个字符。");
      if (typeof data.password !== "string" || !data.password || data.password.length > 1024) throw new Error("密码需为 1–1024 个字符。");
      if (data.id) {
        Object.assign(recordById(state.records, data.id), { label, password: data.password, updatedAt: Date.now() });
      } else {
        if (state.records.length >= 200) throw new Error("最多保存 200 条密码。");
        state.records.push({ id: crypto.randomUUID(), label, password: data.password, updatedAt: Date.now(), lastUsedAt: 0 });
      }
      await writeRecords(state.records, state.vault, state.bytes);
      return {};
    }
    case "delete": {
      recordById(state.records, data.id);
      await writeRecords(state.records.filter(item => item.id !== data.id), state.vault, state.bytes);
      return {};
    }
    case "use": {
      const record = recordById(state.records, data.id);
      record.lastUsedAt = Date.now();
      await writeRecords(state.records, state.vault, state.bytes);
      return { password: record.password, label: record.label };
    }
    default: throw new Error("不支持的操作。");
  }
}

chrome.runtime.onMessage.addListener((message, sender, respond) => {
  if (message?.channel !== CHANNEL) return false;
  if (!allowed(sender)) { respond({ ok: false, error: "此页面无权访问密码库。" }); return false; }
  if (message.op === "fill") {
    if (sender.url !== chrome.runtime.getURL("manager.html")) {
      respond({ ok: false, error: "请从密码助手选择登录条目。" });
      return false;
    }
    // Relay outside the vault queue: the content script will request the selected
    // secret via "use". Waiting inside the queue would deadlock that request.
    (async () => {
      const tabId = sender.tab?.id ?? (await chrome.tabs.query({ active: true, currentWindow: true }))[0]?.id;
      if (!Number.isInteger(tabId)) throw new Error("请先打开 tplinkmodem.net 登录页面。");
      try {
        return await chrome.tabs.sendMessage(tabId, { channel: CHANNEL, op: "request-fill", data: { id: message.data?.id } }, { frameId: 0 });
      } catch { throw new Error("请先打开或刷新 tplinkmodem.net 的登录页面，再选择密码。"); }
    })().then(result => respond(result), error => respond({ ok: false, error: error.message }));
    return true;
  }
  const operation = queue.then(() => handle(message));
  queue = operation.catch(() => {});
  operation.then(result => respond({ ok: true, result }), error => respond({ ok: false, error: error.message || "操作失败，请重试。" }));
  return true;
});
