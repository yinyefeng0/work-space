"use strict";

const embedded = window.parent !== window;
const CHANNEL = "tplink-password-helper-v1";
if (embedded) document.documentElement.classList.add("embedded");
function notifyParent(op, data = {}) {
  if (!embedded) return;
  const parentUrl = new URL(location.ancestorOrigins?.[0] || document.referrer || "https://tplinkmodem.net/");
  if (parentUrl.hostname !== "tplinkmodem.net" || !["http:", "https:"].includes(parentUrl.protocol)) return;
  window.parent.postMessage({ channel: CHANNEL, op, ...data }, parentUrl.origin);
}
const manager = new RouterPasswordUI({
  host: document.getElementById("manager"),
  popup: true,
  onClose: embedded ? () => notifyParent("close") : undefined,
  onUse: async id => {
    const response = await chrome.runtime.sendMessage({ channel: CHANNEL, op: "fill", data: { id } });
    if (!response?.ok) throw new Error(response?.error || "登录提交失败，请刷新页面后重试。");
  }
});
new ResizeObserver(() => notifyParent("resize", { height: Math.ceil(document.getElementById("manager").getBoundingClientRect().height) })).observe(document.getElementById("manager"));
manager.open();
