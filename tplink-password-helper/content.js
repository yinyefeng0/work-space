"use strict";

(() => {
  // Only the local login fields verified against TP-LinkBox 7.html.
  const LOGIN_SELECTOR = "#pc-login-password, #ph-login-password";
  const CHANNEL = "tplink-password-helper-v1";
  const extensionOrigin = chrome.runtime.getURL("").replace(/\/$/, "");
  function visible(node) {
    if (!node || !node.getClientRects().length) return false;
    const style = getComputedStyle(node);
    return style.visibility !== "hidden" && style.visibility !== "collapse";
  }
  function passwordField() {
    return [...document.querySelectorAll(LOGIN_SELECTOR)].find(input =>
      input instanceof HTMLInputElement && input.type === "password" && !input.disabled && !input.readOnly && visible(input));
  }
  async function usePassword(id) {
    const response = await chrome.runtime.sendMessage({ channel: CHANNEL, op: "use", data: { id } });
    if (!response?.ok) throw new Error(response?.error || "读取密码失败，请重新解锁密码库。");
    return response.result;
  }

  const host = document.createElement("div");
  host.id = "tplink-password-helper-host";
  host.style.setProperty("all", "initial", "important");
  (document.body || document.documentElement).append(host);
  const root = host.attachShadow({ mode: "closed" });
  const style = document.createElement("style");
  style.textContent = `
    :host { all:initial; font:14px/1.5 "Segoe UI","Microsoft YaHei",sans-serif; color-scheme:light; }
    [hidden] { display:none!important; }
    .launcher { position:fixed; right:24px; bottom:24px; z-index:2147483646; cursor:pointer;
      border:1px solid #167d8e; background:#fff; color:#126a78; border-radius:28px; padding:12px 20px;
      font:600 14px/1.5 "Segoe UI","Microsoft YaHei",sans-serif; box-shadow:0 5px 24px #183f4226; }
    .launcher:focus-visible { outline:3px solid #86dfeb; outline-offset:2px; }
    dialog { position:fixed; inset:0; margin:auto; width:min(480px,calc(100vw - 32px)); padding:0;
      max-height:calc(100dvh - 32px); border:1px solid #d4e8eb; border-radius:18px; overflow:hidden;
      background:white; box-shadow:0 22px 90px #102f4850; }
    dialog::backdrop { background:#173c4959; }
    iframe { display:block; width:100%; height:400px; border:0; background:white; }
  `;
  const launcher = document.createElement("button");
  launcher.className = "launcher";
  launcher.textContent = "密码助手";
  launcher.setAttribute("aria-label", "打开 TP-Link 密码助手");
  launcher.hidden = true;
  const dialog = document.createElement("dialog");
  dialog.setAttribute("aria-label", "TP-Link 密码助手");
  root.append(style, launcher, dialog);
  let frame;
  function open() {
    if (dialog.open) return;
    // Credentials and master-password entry stay on an extension-origin page,
    // outside the router page's DOM and keyboard event path.
    frame = document.createElement("iframe");
    frame.src = chrome.runtime.getURL("manager.html");
    frame.title = "TP-Link 本地密码库";
    frame.setAttribute("referrerpolicy", "no-referrer");
    dialog.replaceChildren(frame);
    dialog.showModal();
  }
  function close() { if (dialog.open) dialog.close(); }
  dialog.addEventListener("close", () => { dialog.replaceChildren(); frame = undefined; });
  launcher.addEventListener("click", open);
  window.addEventListener("message", event => {
    if (!frame || event.source !== frame.contentWindow || event.origin !== extensionOrigin || event.data?.channel !== CHANNEL) return;
    if (event.data.op === "close") close();
    if (event.data.op === "resize" && Number.isFinite(event.data.height)) {
      frame.style.height = `${Math.max(240, Math.min(900, window.innerHeight - 40, event.data.height))}px`;
    }
  });

  async function fillAndLogin(id) {
    if (!passwordField()) throw new Error("当前没有可用的路由器登录框，请先返回登录页面。");
    const result = await usePassword(id);
    const field = passwordField();
    if (!field) throw new Error("登录页面已变化，请返回登录页面后重新选择。");
    const buttonId = field.id === "pc-login-password" ? "pc-login-btn" : "ph-login-btn";
    const button = document.getElementById(buttonId);
    if (!button || !visible(button) || button.disabled || button.getAttribute("aria-disabled") === "true" || button.classList.contains("disabled")) {
      throw new Error("Log in 按钮当前不可用，可能处于登录锁定状态，请稍后再试。");
    }
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set.call(field, result.password);
    field.dispatchEvent(new Event("input", { bubbles: true }));
    field.dispatchEvent(new Event("change", { bubbles: true }));
    field.dispatchEvent(new KeyboardEvent("keyup", { bubbles: true, key: "Unidentified" }));
    const container = field.closest(".input-container") || field.parentElement;
    for (const placeholder of container.querySelectorAll(".input-placeholder")) placeholder.style.display = "none";
    close();
    field.focus();
    if (!field.isConnected || !button.isConnected || field.disabled || button.disabled || button.getAttribute("aria-disabled") === "true" || button.classList.contains("disabled")) {
      throw new Error("登录页面状态已变化，未提交，请重新选择密码。");
    }
    button.click(); // Exactly once per explicit selection. No retries.
    return { submitted: true };
  }
  let automaticallyOpened = false;
  let timer;
  function inspect() {
    const available = Boolean(passwordField());
    launcher.hidden = !available;
    if (available && !automaticallyOpened) { automaticallyOpened = true; open(); }
    if (!available) close();
  }
  const observer = new MutationObserver(() => { clearTimeout(timer); timer = setTimeout(inspect, 160); });
  observer.observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ["class", "style", "hidden", "disabled", "type", "readonly"] });
  let submitting = false;
  chrome.runtime.onMessage.addListener((message, sender, respond) => {
    if (sender.id !== chrome.runtime.id || message?.channel !== CHANNEL || message.op !== "request-fill") return false;
    if (submitting) { respond({ ok: false, error: "正在提交登录，请勿重复点击。" }); return false; }
    submitting = true;
    fillAndLogin(message.data?.id).then(result => respond({ ok: true, result }), error => respond({ ok: false, error: error.message }))
      .finally(() => { submitting = false; });
    return true;
  });
  inspect();
})();
