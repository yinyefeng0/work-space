"use strict";

const HOST = "net.tplinkmodem.auto_continue";
const jobs = new Map();
const statuses = new Set(["welcome", "confirmed", "login", "timeout"]);
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));

function routerUrl(value, httpsOnly = false) {
  try {
    const url = new URL(value);
    return url.hostname === "tplinkmodem.net" && !url.username && !url.password &&
      (httpsOnly ? url.protocol === "https:" : ["http:", "https:"].includes(url.protocol));
  } catch { return false; }
}

async function status(tabId, text, detail = "") {
  await chrome.storage.session.set({ [`tab:${tabId}`]: { status: text, detail, time: Date.now() } });
  const badge = text === "manual" ? "!" : text === "login" ? "OK" : "";
  await chrome.action.setBadgeText({ tabId, text: badge }).catch(() => {});
  await chrome.action.setBadgeBackgroundColor({ tabId, color: badge === "!" ? "#a66300" : "#167d8e" }).catch(() => {});
}

function requestNative(job, message) {
  return new Promise((resolve, reject) => {
    let settled = false;
    const port = chrome.runtime.connectNative(HOST);
    job.port = port;
    const finish = (error, result) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      port.disconnect();
      error ? reject(error) : resolve(result);
    };
    const timer = setTimeout(() => finish(new Error("本机助手响应超时")), 12000);
    port.onMessage.addListener(result => finish(null, result));
    port.onDisconnect.addListener(() => {
      const error = chrome.runtime.lastError;
      finish(new Error(error?.message || "本机助手连接已断开"));
    });
    port.postMessage(message);
  });
}

function cancel(tabId) {
  const job = jobs.get(tabId);
  if (!job) return;
  job.canceled = true;
  job.port?.disconnect();
}

async function handleCertificate(details) {
  const tabId = details.tabId;
  if (jobs.has(tabId)) return;
  const job = { canceled: false, port: null, url: details.url };
  jobs.set(tabId, job);
  try {
    const settings = await chrome.storage.local.get({ enabled: true, autoCertificate: true });
    if (!settings.enabled || !settings.autoCertificate) return;
    if (details.error.toUpperCase() !== "NET::ERR_CERT_AUTHORITY_INVALID") {
      await status(tabId, "manual", `此证书错误不自动处理：${details.error}`);
      return;
    }
    await pause(450);
    const tab = await chrome.tabs.get(tabId);
    if (job.canceled || tab.url !== details.url || !routerUrl(tab.url, true) ||
        (tab.pendingUrl && tab.pendingUrl !== details.url)) return;
    await status(tabId, "certificate");
    // Native UI Automation operates on the selected tab in the foreground browser window.
    await chrome.tabs.update(tabId, { active: true });
    await chrome.windows.update(tab.windowId, { focused: true });
    if (job.canceled) return;
    const result = await requestNative(job, { action: "continueCertificate", url: details.url });
    if (job.canceled) return;
    if (result?.ok) await status(tabId, "continued");
    else await status(tabId, "manual", result?.message || "本机助手未找到可继续的证书提醒。");
  } catch (error) {
    if (!job.canceled) {
      await status(tabId, "manual", `请安装本机助手或手动继续。${error.message}`).catch(() => {});
    }
  } finally {
    job.port?.disconnect();
    jobs.delete(tabId);
  }
}

chrome.webNavigation.onErrorOccurred.addListener(details => {
  if (details.frameId === 0 && routerUrl(details.url, true) && details.error.toUpperCase().includes("ERR_CERT_")) {
    void handleCertificate(details);
  }
}, { url: [{ hostEquals: "tplinkmodem.net", schemes: ["https"] }] });

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (sender.frameId !== 0 || !sender.tab || !routerUrl(sender.url)) return;
  if (message?.type === "PAGE_STATUS" && statuses.has(message.status)) {
    if (message.status === "login") cancel(sender.tab.id);
    // Content scripts cannot select a native action or supply a URL to the helper.
    void status(sender.tab.id, message.status);
    sendResponse({ ok: true });
  }
});

chrome.webNavigation.onBeforeNavigate.addListener(details => {
  if (details.frameId === 0 && !routerUrl(details.url, true)) cancel(details.tabId);
});

chrome.tabs.onUpdated.addListener((tabId, change) => {
  if (!change.url) return;
  if (jobs.get(tabId)?.url !== change.url) cancel(tabId);
  if (!routerUrl(change.url)) void chrome.storage.session.remove(`tab:${tabId}`);
});

chrome.tabs.onRemoved.addListener(tabId => {
  cancel(tabId);
  void chrome.storage.session.remove(`tab:${tabId}`);
});

chrome.storage.onChanged.addListener((changes, area) => {
  if (area === "local" && (changes.enabled?.newValue === false || changes.autoCertificate?.newValue === false)) {
    for (const tabId of jobs.keys()) cancel(tabId);
  }
});
