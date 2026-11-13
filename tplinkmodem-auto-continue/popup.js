"use strict";

const labels = {
  welcome: "已点击继续，等待路由器提示弹窗。",
  confirmed: "已点击 OK，等待跳转。",
  certificate: "正在处理首次证书提醒…",
  continued: "已继续访问，等待登录页。",
  login: "已到达登录页，自动操作已停止。",
  timeout: "等待页面超时，请刷新重试。",
  manual: "需要手动处理证书提醒。"
};

async function init() {
  const settings = await chrome.storage.local.get({ enabled: true, autoCertificate: true });
  for (const key of ["enabled", "autoCertificate"]) {
    const input = document.getElementById(key);
    input.checked = settings[key];
    input.addEventListener("change", () => chrome.storage.local.set({ [key]: input.checked }));
  }
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  const render = async () => {
    const saved = tab && (await chrome.storage.session.get(`tab:${tab.id}`))[`tab:${tab.id}`];
    document.getElementById("status").textContent = saved
      ? `${labels[saved.status] || saved.status}${saved.detail ? ` ${saved.detail}` : ""}`
      : "访问 http://tplinkmodem.net/ 后自动运行。";
  };
  await render();
  chrome.storage.onChanged.addListener((_changes, area) => {
    if (area === "session") void render();
  });
  document.getElementById("open").addEventListener("click", () => {
    chrome.tabs.create({ url: "http://tplinkmodem.net/" });
    window.close();
  });
  document.getElementById("check").addEventListener("click", async () => {
    const output = document.getElementById("helper");
    try {
      const result = await chrome.runtime.sendNativeMessage("net.tplinkmodem.auto_continue", { action: "ping" });
      output.textContent = result.ok ? "本机助手已连接。" : "本机助手返回异常。";
    } catch (error) {
      output.textContent = `未连接：请运行 native-helper\\install.cmd。${error.message}`;
    }
  });
}
init().catch(error => {
  document.getElementById("status").textContent = `读取失败：${error.message}`;
});
