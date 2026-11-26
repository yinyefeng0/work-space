function startBugzillaPanel(root) {
  const productLabel = root.querySelector("#product");
  const pageState = root.querySelector("#page-state");
  const editor = root.querySelector("#editor");
  const firmwareSelect = root.querySelector("#firmware");
  const firmwareHint = root.querySelector("#firmware-hint");
  const fieldsContainer = root.querySelector("#fields");
  const saveState = root.querySelector("#save-state");
  const actions = root.querySelector("#actions");
  const syncState = root.querySelector("#sync-state");
  const refreshButton = root.querySelector("#refresh");
  const syncButton = root.querySelector("#sync");

  const storagePrefix = "field:";
  const groups = [
    { title: "基本信息", names: new Set("short_desc cf_module cf_bugcategory cf_applynumber bug_severity cf_reproduce cf_accident cf_recoverable cf_recovercondition cf_testcase cf_casename".split(" ")) },
    { title: "测试与复现", names: new Set(bugzillaTestingFields.keys()) },
    { title: "其他字段", names: new Set() }
  ];

  let product;
  let firmwareValues = [];
  let firmwareOverride = null;
  const fieldsByName = new Map();
  const saveFailures = new Set();
  let pendingSaves = 0;
  let filledSection;
  let emptyFields;

  function showStatus(element, message, error = false) {
    element.textContent = message;
    element.dataset.error = String(error);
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
      const unavailable = new Option(`当前不可用 · ${firmwareOverride}`, "unavailable", false, true);
      unavailable.disabled = true;
      firmwareSelect.add(unavailable);
    } else {
      firmwareSelect.value = selected === -1 ? "" : String(selected);
    }
    firmwareSelect.title = firmwareSelect.selectedOptions[0]?.text ?? "";

    if (firmwareOverride !== null) {
      showStatus(firmwareHint, selected === -1 ? "请重新选择固件。" : "手动选择仅用于当前页面。", selected === -1);
    } else if (pending) {
      showStatus(firmwareHint, "页面可能仍在加载固件，可以刷新列表。");
    } else if (date) {
      showStatus(firmwareHint, `最新构建日期 ${date}`);
    } else {
      showStatus(firmwareHint, automatic ? "固件名无构建日期，默认使用网页当前版本。" : "网页暂无可选固件。");
    }
  }

  function isEditing(entry) {
    return root.activeElement === entry.original.control ||
      root.activeElement === entry.filled?.control;
  }

  function updateFilledField(entry) {
    if (isEditing(entry)) return;
    if (entry.value === null && entry.filled) {
      entry.filled.wrapper.remove();
      entry.filled = null;
    } else if (entry.value !== null && !entry.filled) {
      entry.filled = createFieldView(entry);
      const { list } = filledSection;
      const next = Array.from(list.children).find((child) => Number(child.dataset.position) > entry.position);
      list.insertBefore(entry.filled.wrapper, next ?? null);
    }
    emptyFields.hidden = Boolean(filledSection.list.childElementCount);
  }

  async function saveField(entry, value, source) {
    const { name } = entry.field;
    const key = storagePrefix + name;
    const revision = ++entry.revision;
    entry.value = value;
    entry.externalValue = undefined;
    entry.pending += 1;
    for (const view of [entry.original, entry.filled]) {
      if (view && view.control !== source) displayFieldValue(entry, view.control);
    }
    updateFilledField(entry);
    pendingSaves += 1;
    showStatus(saveState, "正在保存…");
    try {
      if (value === null) await chrome.storage.local.remove(key);
      else await chrome.storage.local.set({ [key]: value });
      if (entry.revision === revision) saveFailures.delete(name);
    } catch {
      if (entry.revision === revision) saveFailures.add(name);
    } finally {
      entry.pending -= 1;
      pendingSaves -= 1;
      if (saveFailures.size) showStatus(saveState, "自动保存失败，请重试编辑。", true);
      else if (!pendingSaves) showStatus(saveState, "已自动保存");
    }
  }

  function displayFieldValue(entry, control) {
    const { field, value } = entry;
    if (field.type !== "select") {
      control.value = value ?? "";
      return;
    }
    control.querySelector('option[value="unavailable"]')?.remove();
    const selected = field.options.findIndex((option) => option.value === value && !option.disabled);
    if (value !== null && selected === -1) {
      const unavailable = new Option(`当前不可用 · ${value}`, "unavailable", false, true);
      unavailable.disabled = true;
      control.add(unavailable);
    } else {
      control.value = selected === -1 ? "" : String(selected);
    }
  }

  function createFieldView(entry) {
    const { field, position } = entry;
    const wrapper = document.createElement("label");
    const label = document.createElement("span");
    const control = document.createElement({ select: "select", textarea: "textarea", text: "input" }[field.type]);
    wrapper.className = "field";
    wrapper.dataset.position = String(position);
    label.textContent = field.label;
    if (field.type === "select") {
      control.add(new Option("保留网页值", ""));
      field.options.forEach((option, index) => {
        const item = new Option(option.label || "（空值）", String(index));
        item.disabled = option.disabled;
        control.add(item);
      });
      control.addEventListener("change", () => {
        const selected = control.value === "" ? null : field.options[Number(control.value)]?.value;
        if (selected !== undefined) void saveField(entry, selected, control);
      });
    } else {
      if (field.maxLength >= 0) control.maxLength = field.maxLength;
      control.addEventListener("input", () => void saveField(entry, control.value || null, control));
      if (field.type === "textarea" || field.name === "short_desc") wrapper.classList.add("field-wide");
    }

    // Keep the summary stable until editing finishes so a field stays in view while typing.
    control.addEventListener("blur", () => setTimeout(() => {
      if (isEditing(entry)) return;
      if (entry.externalValue !== undefined) {
        const value = entry.externalValue;
        entry.externalValue = undefined;
        applyStoredValue(entry, value);
        return;
      }
      updateFilledField(entry);
    }, 0));
    wrapper.append(label, control);
    displayFieldValue(entry, control);
    return { wrapper, control };
  }

  function createSection(title, open = false) {
    const section = document.createElement("details");
    const summary = document.createElement("summary");
    const list = document.createElement("div");
    section.open = open;
    summary.textContent = title;
    list.className = "field-list";
    section.append(summary, list);
    return { section, list };
  }

  function showFields(fields, stored) {
    filledSection = createSection("已填写字段", true);
    emptyFields = document.createElement("p");
    emptyFields.className = "hint empty-fields";
    emptyFields.textContent = "还没有填写的配置。";
    filledSection.section.append(emptyFields);
    fieldsContainer.append(filledSection.section);

    const sections = groups.map(({ title }) => createSection(title));
    for (const { section } of sections) {
      section.hidden = true;
      fieldsContainer.append(section);
    }
    fields.forEach((field, position) => {
      const storedValue = stored[storagePrefix + field.name];
      const value = typeof storedValue === "string" ? storedValue : null;
      const matched = groups.findIndex((group) => group.names.has(field.name));
      const home = sections[matched === -1 ? sections.length - 1 : matched];
      const entry = { field, value, position, revision: 0, pending: 0, externalValue: undefined, filled: null };
      entry.original = createFieldView(entry);
      fieldsByName.set(field.name, entry);
      home.list.append(entry.original.wrapper);
      home.section.hidden = false;
      updateFilledField(entry);
    });
  }

  function applyStoredValue(entry, value) {
    entry.value = value;
    displayFieldValue(entry, entry.original.control);
    if (entry.filled) displayFieldValue(entry, entry.filled.control);
    updateFilledField(entry);
  }

  function updateStoredFields(changes, area) {
    if (area !== "local") return;
    for (const [key, { newValue }] of Object.entries(changes)) {
      if (!key.startsWith(storagePrefix)) continue;
      const entry = fieldsByName.get(key.slice(storagePrefix.length));
      if (!entry || entry.pending) continue;
      const value = typeof newValue === "string" ? newValue : null;
      if (isEditing(entry)) {
        entry.externalValue = value === entry.value ? undefined : value;
      } else if (entry.value !== value) {
        applyStoredValue(entry, value);
      }
    }
  }

  function setBusy(value) {
    refreshButton.disabled = value;
    syncButton.disabled = value;
    firmwareSelect.disabled = value;
  }

  async function initialize() {
    const result = await bugzillaPage("inspect");
    if (result.error) {
      showStatus(pageState, result.error);
      return;
    }
    const stored = await chrome.storage.local.get(result.fields.map(({ name }) => storagePrefix + name));
    product = result.product;
    productLabel.textContent = product;
    productLabel.hidden = !product;
    showFirmware(result.firmware);
    showFields(result.fields, stored);
    chrome.storage.onChanged.addListener(updateStoredFields);
    pageState.hidden = true;
    editor.hidden = false;
    actions.hidden = false;
  }

  firmwareSelect.addEventListener("change", () => {
    firmwareOverride = firmwareSelect.value === "" ? null : firmwareValues[Number(firmwareSelect.value)];
    firmwareSelect.title = firmwareSelect.selectedOptions[0]?.text ?? "";
    if (firmwareOverride !== null) {
      showStatus(firmwareHint, "手动选择仅用于当前页面。");
    } else {
      void refreshFirmware();
    }
  });

  async function refreshFirmware() {
    setBusy(true);
    showStatus(firmwareHint, "正在读取固件列表…");
    try {
      const result = await bugzillaPage("refresh");
      if (result.error) {
        showStatus(firmwareHint, result.error, true);
        return;
      }
      showFirmware(result.firmware);
    } catch {
      showStatus(firmwareHint, "读取失败，请刷新网页后重试。", true);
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
      for (const { field, value } of fieldsByName.values()) {
        if (value !== null) fields.push([field.name, value, field.label, field.type]);
      }
      const result = await bugzillaPage("fill", { product, fields, firmware: firmwareOverride });
      if (result.error) {
        showStatus(syncState, result.error, true);
        return;
      }
      showFirmware(result.firmware);
      const summary = result.filled ? `已填写 ${result.filled} 个字段。` : "没有可填写的字段。";
      const skipped = result.skipped.length ? `已跳过不可用字段（${result.skipped.join("、")}）。` : "";
      showStatus(syncState, summary + skipped, Boolean(result.skipped.length));
    } catch {
      showStatus(syncState, "同步失败，请刷新网页后重试。", true);
    } finally {
      setBusy(false);
    }
  });

  initialize().catch(() => showStatus(pageState, "读取表单或配置失败，请刷新网页后重试。", true));
}

if (findBugzillaForm() && !document.getElementById("bugzilla-form-helper")) {
  startBugzillaPanel(mountBugzillaPanel());
}
