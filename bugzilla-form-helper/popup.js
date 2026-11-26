import { bugzillaPage } from "./bugzilla-page.js";

const productLabel = document.querySelector("#product");
const pageState = document.querySelector("#page-state");
const editor = document.querySelector("#editor");
const firmwareSelect = document.querySelector("#firmware");
const firmwareHint = document.querySelector("#firmware-hint");
const fieldsContainer = document.querySelector("#fields");
const saveState = document.querySelector("#save-state");
const actions = document.querySelector("#actions");
const syncState = document.querySelector("#sync-state");
const refreshButton = document.querySelector("#refresh");
const syncButton = document.querySelector("#sync");

const storagePrefix = "field:";
const groups = [
  ["基本信息", "short_desc cf_module cf_bugcategory cf_applynumber bug_severity cf_reproduce cf_accident cf_recoverable cf_recovercondition cf_testcase cf_casename"],
  ["测试与复现", "cf_testtop cf_accompanydevice cf_reproducesteps cf_testresult cf_expectresult cf_comparetest cf_problemproducts cf_problemanalysis cf_bugimpact"],
  ["其他字段", ""]
].map(([title, names]) => ({ title, names: new Set(names.split(" ")) }));

let target;
let product;
let firmwareValues = [];
let firmwareOverride = null;
const values = new Map();
const saveFailures = new Set();
let pendingSaves = 0;
let busy = false;

function showStatus(element, message, error = false) {
  element.textContent = message;
  element.dataset.error = String(error);
}

async function runOnPage(injectionTarget, operation, payload = null) {
  const [injection] = await chrome.scripting.executeScript({
    target: injectionTarget,
    func: bugzillaPage,
    args: [operation, payload]
  });
  if (!injection?.result) throw new Error("无法读取 Bugzilla 页面。");
  return injection;
}

function showFirmware(firmware) {
  const { options, automatic, date, pending } = firmware;
  firmwareValues = options.map((option) => option.value);
  firmwareSelect.replaceChildren(new Option(
    automatic ? `自动 · ${automatic.label}` : "自动 · 无可用固件",
    ""
  ));
  options.forEach((option, index) => {
    const item = new Option(option.label, String(index));
    item.disabled = option.disabled;
    firmwareSelect.add(item);
  });
  const selected = options.findIndex((option) => option.value === firmwareOverride && !option.disabled);
  if (firmwareOverride !== null && selected === -1) {
    firmwareSelect.add(new Option(`当前不可用 · ${firmwareOverride}`, "unavailable"));
    firmwareSelect.value = "unavailable";
    firmwareSelect.lastElementChild.disabled = true;
  } else {
    firmwareSelect.value = selected === -1 ? "" : String(selected);
  }
  firmwareSelect.title = firmwareSelect.selectedOptions[0]?.text ?? "";

  if (firmwareOverride !== null) {
    showStatus(firmwareHint, selected === -1 ? "请重新选择固件。" : "手动选择仅用于本次弹窗。", selected === -1);
  } else if (pending) {
    showStatus(firmwareHint, "页面可能仍在加载固件，可以刷新列表。");
  } else if (date) {
    showStatus(firmwareHint, `最新构建日期 ${date}`);
  } else {
    showStatus(firmwareHint, automatic ? "固件名无构建日期，默认使用网页当前版本。" : "网页暂无可选固件。");
  }
}

async function saveField(field, value) {
  const key = storagePrefix + field.name;
  const entry = { field, value };
  values.set(field.name, entry);
  pendingSaves += 1;
  showStatus(saveState, "正在保存…");
  try {
    if (value === null) await chrome.storage.local.remove(key);
    else await chrome.storage.local.set({ [key]: value });
    if (values.get(field.name) === entry) saveFailures.delete(field.name);
  } catch {
    if (values.get(field.name) === entry) saveFailures.add(field.name);
  } finally {
    pendingSaves -= 1;
    if (saveFailures.size) showStatus(saveState, "自动保存失败，请重试编辑。", true);
    else if (!pendingSaves) showStatus(saveState, "已自动保存");
  }
}

function createField(field, saved) {
  const wrapper = document.createElement("label");
  const label = document.createElement("span");
  const control = document.createElement({ select: "select", textarea: "textarea", text: "input" }[field.type]);
  wrapper.className = "field";
  label.textContent = field.label;

  if (field.type === "select") {
    control.add(new Option("保留网页值", ""));
    field.options.forEach((option, index) => {
      const item = new Option(option.label || "（空值）", String(index));
      item.disabled = option.disabled;
      control.add(item);
    });
    const selected = field.options.findIndex((option) => option.value === saved && !option.disabled);
    if (saved !== null && selected === -1) {
      const unavailable = new Option(`当前不可用 · ${saved}`, "unavailable", false, true);
      unavailable.disabled = true;
      control.add(unavailable);
    } else if (selected !== -1) {
      control.value = String(selected);
    }
    control.addEventListener("change", () => {
      const value = control.value === "" ? null : field.options[Number(control.value)]?.value;
      if (value !== undefined) void saveField(field, value);
    });
  } else {
    if (field.maxLength >= 0) control.maxLength = field.maxLength;
    control.value = saved ?? "";
    control.addEventListener("input", () => void saveField(field, control.value || null));
    if (field.type === "textarea" || field.name === "short_desc") wrapper.classList.add("field-wide");
  }

  wrapper.append(label, control);
  return wrapper;
}

function showFields(fields, stored) {
  const sections = groups.map(({ title }, index) => {
    const section = document.createElement("details");
    const summary = document.createElement("summary");
    const list = document.createElement("div");
    section.open = index === 0;
    summary.textContent = title;
    list.className = "field-list";
    section.append(summary, list);
    return { section, list };
  });

  for (const field of fields) {
    const storedValue = stored[storagePrefix + field.name];
    const value = typeof storedValue === "string" ? storedValue : null;
    values.set(field.name, { field, value });
    const matched = groups.findIndex((group) => group.names.has(field.name));
    const index = matched === -1 ? sections.length - 1 : matched;
    sections[index].list.append(createField(field, value));
  }
  for (const { section, list } of sections) {
    if (list.childElementCount) fieldsContainer.append(section);
  }
}

function setBusy(value) {
  busy = value;
  refreshButton.disabled = value;
  syncButton.disabled = value;
}

async function initialize() {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const url = tab?.url ? new URL(tab.url) : null;
  if (!url || url.origin !== "https://bugzilla.tp-link.com" || url.pathname !== "/enter_bug.cgi") {
    showStatus(pageState, "请打开 Bugzilla 的新建 Bug 表单并选定产品。");
    return;
  }
  const { result, documentId } = await runOnPage({ tabId: tab.id }, "inspect");
  if (result.error) {
    showStatus(pageState, result.error);
    return;
  }
  const stored = await chrome.storage.local.get(result.fields.map(({ name }) => storagePrefix + name));
  target = { tabId: tab.id, documentIds: [documentId] };
  product = result.product;
  productLabel.textContent = product;
  productLabel.hidden = !product;
  showFirmware(result.firmware);
  showFields(result.fields, stored);
  pageState.hidden = true;
  editor.hidden = false;
  actions.hidden = false;
}

firmwareSelect.addEventListener("change", async () => {
  firmwareOverride = firmwareSelect.value === "" ? null : firmwareValues[Number(firmwareSelect.value)];
  firmwareSelect.title = firmwareSelect.selectedOptions[0]?.text ?? "";
  if (firmwareOverride !== null) {
    showStatus(firmwareHint, "手动选择仅用于本次弹窗。");
  } else if (!busy) {
    await refreshFirmware();
  }
});

async function refreshFirmware() {
  setBusy(true);
  showStatus(firmwareHint, "正在读取固件列表…");
  try {
    const { result } = await runOnPage(target, "refresh");
    if (result.error) throw new Error(result.error);
    showFirmware(result.firmware);
  } catch {
    showStatus(firmwareHint, "读取失败，请重新打开插件后重试。", true);
  } finally {
    setBusy(false);
  }
}

refreshButton.addEventListener("click", refreshFirmware);

syncButton.addEventListener("click", async () => {
  setBusy(true);
  showStatus(syncState, "正在填写…");
  try {
    const fields = [];
    for (const { field, value } of values.values()) {
      if (value !== null) fields.push([field.name, value, field.label, field.type]);
    }
    const { result } = await runOnPage(target, "fill", { product, fields, firmware: firmwareOverride });
    if (result.error) {
      showStatus(syncState, result.error, true);
      return;
    }
    showFirmware(result.firmware);
    const summary = result.filled ? `已填写 ${result.filled} 个字段。` : "没有可填写的字段。";
    const skipped = result.skipped.length ? `已跳过不可用字段（${result.skipped.join("、")}）。` : "";
    showStatus(syncState, summary + skipped, Boolean(result.skipped.length));
  } catch {
    showStatus(syncState, "同步失败，请重新打开插件后重试。", true);
  } finally {
    setBusy(false);
  }
});

initialize().catch(() => showStatus(pageState, "读取表单或配置失败，请刷新网页后重试。", true));
