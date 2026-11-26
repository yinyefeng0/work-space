// Chrome serializes this function when injecting it, so its helpers stay inside it.
export async function bugzillaPage(operation, payload) {
  const form = document.querySelector("form#Create");
  if (
    location.origin !== "https://bugzilla.tp-link.com" ||
    location.pathname !== "/enter_bug.cgi" ||
    !form ||
    form.action !== "https://bugzilla.tp-link.com/post_bug.cgi"
  ) {
    return { error: "请打开 Bugzilla 的新建 Bug 表单并选定产品。" };
  }

  const product = form.elements.namedItem("product")?.value ?? "";
  const version = form.elements.namedItem("version");

  function fieldType(control) {
    if (!control.name || control.matches(":disabled") || control.readOnly) return null;
    if (control instanceof HTMLSelectElement && !control.multiple) return "select";
    if (control instanceof HTMLTextAreaElement) return "textarea";
    if (control instanceof HTMLInputElement && ["text", "search", "email", "url", "tel"].includes(control.type)) {
      return "text";
    }
    return null;
  }

  function optionsOf(control) {
    return Array.from(control.options, (option) => ({
      label: option.label || option.value,
      value: option.value,
      disabled: option.matches(":disabled, [hidden], .bz_hidden_option") ||
        Boolean(option.closest("optgroup[hidden]"))
    }));
  }

  function buildDate(text) {
    const build = /(?:^|[^a-z0-9])build[\s:_-]*(\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{8}|\d{6})(?!\d)/i.exec(text);
    const token = build?.[1] ?? /\b\d{4}[-/.]\d{1,2}[-/.]\d{1,2}\b/.exec(text)?.[0];
    if (!token) return null;

    let parts = token.split(/[-/.]/);
    if (parts.length === 1) {
      parts = [token.slice(0, -4), token.slice(-4, -2), token.slice(-2)];
    }
    let [year, month, day] = parts.map(Number);
    if (parts[0].length === 2) year += 2000;
    if (year < 1000) return null;
    const date = new Date(Date.UTC(year, month - 1, day));
    if (date.getUTCMonth() !== month - 1 || date.getUTCDate() !== day) return null;
    return date.toISOString().slice(0, 10);
  }

  function firmwareOptions() {
    if (fieldType(version ?? {}) !== "select") return { options: [], automatic: null, date: null };
    const options = optionsOf(version);
    let latest = null;
    let date = null;
    for (const option of options) {
      if (option.disabled) continue;
      const candidate = buildDate(option.label) ?? buildDate(option.value);
      if (candidate && (!date || candidate > date)) {
        latest = option;
        date = candidate;
      }
    }
    const current = options[version.selectedIndex];
    return { options, automatic: latest ?? (current && !current.disabled ? current : null), date };
  }

  function firmwareLoading() {
    // This Bugzilla loads Version on page open and assigns IDs to the returned options.
    return version instanceof HTMLSelectElement &&
      version.getAttribute("onmouseover")?.includes("loadLegalValuesOfBugByAjax") &&
      !version.querySelector('option[id$="_version"]');
  }

  if (firmwareLoading()) {
    await new Promise((resolve) => {
      const observer = new MutationObserver(() => {
        if (!firmwareLoading()) finish();
      });
      const timeout = setTimeout(finish, 2500);
      function finish() {
        clearTimeout(timeout);
        observer.disconnect();
        resolve();
      }
      observer.observe(version, { childList: true, subtree: true, attributes: true });
    });
  }

  if (operation === "inspect" || operation === "refresh") {
    const firmware = { ...firmwareOptions(), pending: Boolean(firmwareLoading()) };
    if (operation === "refresh") return { firmware };

    const fields = [];
    for (const control of form.elements) {
      const type = fieldType(control);
      if (!type || control === version || form.elements.namedItem(control.name) !== control) continue;
      const label = control.labels?.[0] ?? control.closest("tr")?.querySelector("th");
      fields.push({
        name: control.name,
        label: label?.textContent.trim().replace(/[:：]\s*$/, "") || control.name,
        type,
        maxLength: control.maxLength,
        options: type === "select" ? optionsOf(control) : undefined
      });
    }
    return { product, firmware, fields };
  }

  if (operation !== "fill" || payload.product !== product) {
    return { error: "当前产品已变更，请重新打开插件。" };
  }

  const firmware = firmwareOptions();
  const configured = [...payload.fields];
  const firmwareValue = payload.firmware ?? firmware.automatic?.value;
  if (firmwareValue !== undefined) configured.unshift(["version", firmwareValue, "固件版本", "select"]);

  let filled = 0;
  const skipped = [];
  for (const [name, value, label, type] of configured) {
    const control = form.elements.namedItem(name);
    if (fieldType(control ?? {}) !== type ||
        (type === "select" && !optionsOf(control).some((option) => option.value === value && !option.disabled))) {
      skipped.push(label);
      continue;
    }
    if (control.value !== value) {
      control.value = value;
      control.dispatchEvent(new Event("input", { bubbles: true }));
      control.dispatchEvent(new Event("change", { bubbles: true }));
    }
    filled += 1;
  }
  return { filled, skipped, firmware: { ...firmwareOptions(), pending: Boolean(firmwareLoading()) } };
}
