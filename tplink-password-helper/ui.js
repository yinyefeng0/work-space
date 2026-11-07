"use strict";

(() => {
  const CSS = `
    :host { all: initial; display:block; color-scheme: light; font: 14px/1.5 "Segoe UI","Microsoft YaHei",sans-serif; color:#153444; }
    * { box-sizing:border-box; } [hidden] { display:none!important; }
    button,input { font:inherit; } button { cursor:pointer; } button:disabled { opacity:.55; cursor:wait; }
    button:focus-visible,input:focus-visible { outline:3px solid #86dfeb; outline-offset:2px; }
    .launcher { position:fixed; right:24px; bottom:24px; z-index:2147483646; border:1px solid #167d8e;
      background:#fff; color:#126a78; border-radius:28px; padding:12px 20px; font-weight:650; box-shadow:0 5px 24px #183f4226; }
    dialog { position:fixed; inset:0; margin:auto; width:min(480px,calc(100vw - 32px)); max-height:calc(100dvh - 48px);
      padding:0; border:1px solid #d4e8eb; border-radius:18px; color:#153444; background:#fff; box-shadow:0 22px 90px #102f4850; }
    dialog::backdrop { background:#173c4959; }
    .panel { background:#fff; border-radius:18px; overflow:hidden; }
    .header { display:flex; align-items:center; justify-content:space-between; gap:16px; padding:23px 24px 18px; background:#f0fafb; border-bottom:1px solid #dfedef; }
    .eyebrow { font-size:11px; color:#5c7c87; font-weight:700; letter-spacing:1.4px; margin-bottom:5px; }
    h1 { font-size:21px; line-height:1.3; margin:0; font-weight:650; } h2 { font-size:18px; margin:0 0 10px; }
    .icon { width:32px; height:32px; background:#fff; color:#526e77; border:1px solid #d5e5e8; border-radius:50%; font-size:21px; }
    .body { padding:22px 24px 24px; } .hint { color:#63808a; font-size:12px; margin:0 0 18px; }
    .notice { font-size:12px; padding:9px 12px; margin:0 0 14px; border-radius:8px; background:#eef9f7; color:#146653; overflow-wrap:anywhere; }
    .notice.error { background:#fff0f0; color:#aa3232; }
    .toolbar { display:flex; gap:8px; margin-bottom:16px; } .toolbar input { flex:1; min-width:0; }
    input { width:100%; padding:10px 12px; color:#153444; border:1px solid #ccdfe3; border-radius:8px; background:#fff; }
    input::placeholder { color:#94a8af; } label { display:block; font-size:13px; font-weight:600; margin:16px 0 6px; }
    .primary { border:1px solid #168a9b; background:#148c9d; color:white; border-radius:8px; padding:9px 14px; white-space:nowrap; font-weight:600; }
    .secondary { border:1px solid #d1e2e5; background:#fff; color:#466772; border-radius:8px; padding:9px 13px; }
    .text { background:none; border:0; padding:5px 8px; font-size:12px; color:#497782; }
    .danger { color:#b74444; } .danger.primary { background:#b74444; border-color:#b74444; color:white; }
    .list { max-height:min(360px,45dvh); overflow:auto; display:grid; gap:9px; }
    .row { display:flex; align-items:center; border:1px solid #dce9eb; border-radius:11px; overflow:hidden; }
    .pick { flex:1; min-width:0; padding:13px 14px; border:0; background:white; text-align:left; color:#153444; }
    .pick:hover { background:#f1fafb; } .name { display:block; font-weight:600; overflow-wrap:anywhere; }
    .masked { display:block; color:#879ca5; font-size:12px; margin-top:3px; letter-spacing:2px; }
    .row-actions { display:flex; flex-direction:column; align-items:center; padding-right:7px; }
    .empty { text-align:center; border:1px dashed #d0e3e6; border-radius:10px; padding:28px 14px; color:#78909a; }
    .footer { display:flex; align-items:center; justify-content:space-between; margin-top:18px; gap:8px; color:#79919a; font-size:11px; }
    .buttons { display:flex; gap:9px; margin-top:22px; } .buttons .primary { flex:1; }
    .secret { display:flex; align-items:center; gap:6px; } .secret input { flex:1; min-width:0; }
    .secret button { flex-shrink:0; } .count { margin:0 0 9px; color:#78909a; font-size:11px; }
    .message { padding:0; margin:10px 0 0; color:#63808a; font-size:12px; }
    .delete-name { font-weight:650; overflow-wrap:anywhere; }
    @media(max-width:420px) { .body { padding:18px; } .header { padding:20px 18px 16px; } }
  `;

  function element(tag, properties = {}, children = []) {
    const node = document.createElement(tag);
    for (const [key, value] of Object.entries(properties)) {
      if (key === "text") node.textContent = value;
      else if (key === "className") node.className = value;
      else if (key.startsWith("on")) node.addEventListener(key.slice(2).toLowerCase(), value);
      else node.setAttribute(key, value);
    }
    node.append(...children);
    return node;
  }

  class RouterPasswordUI {
    constructor({ host, popup = false, onUse, onClose }) {
      this.popup = popup;
      this.onUse = onUse;
      this.busy = false;
      this.generation = 0;
      this.root = host.attachShadow({ mode: "closed" });
      this.root.append(element("style", { text: CSS }));
      this.launcher = element("button", { className: "launcher", text: "密码助手", "aria-label": "打开 TP-Link 密码助手", onclick: () => this.open() });
      this.notice = element("div", { className: "notice", role: "status", "aria-live": "polite", hidden: "" });
      this.content = element("div");
      const headerChildren = [element("div", {}, [element("div", { className: "eyebrow", text: "TPLINKMODEM.NET" }), element("h1", { text: "路由器密码助手" })])];
      if (!popup || onClose) headerChildren.push(element("button", { className: "icon", text: "×", "aria-label": "关闭密码助手", onclick: () => onClose ? onClose() : this.close() }));
      this.panel = element("section", { className: "panel", "aria-label": "TP-Link 密码助手" }, [element("header", { className: "header" }, headerChildren), element("div", { className: "body" }, [this.notice, this.content])]);
      if (popup) this.root.append(this.panel);
      else {
        this.dialog = element("dialog", { "aria-label": "TP-Link 密码助手" }, [this.panel]);
        this.dialog.addEventListener("close", () => { this.generation++; this.content.replaceChildren(); this.notice.hidden = true; });
        this.root.append(this.launcher, this.dialog);
      }
    }

    async request(op, data = {}) {
      let response;
      try { response = await chrome.runtime.sendMessage({ channel: "tplink-password-helper-v1", op, data }); }
      catch { throw new Error("扩展连接已更新，请刷新路由器页面后重试。"); }
      if (!response?.ok) throw new Error(response?.error || "操作失败，请重试。");
      return response.result;
    }

    setNotice(text, error = false) {
      this.notice.textContent = text;
      this.notice.className = `notice${error ? " error" : ""}`;
      this.notice.hidden = !text;
    }

    async work(action) {
      if (this.busy) return;
      this.busy = true;
      this.setNotice("");
      this.panel.setAttribute("aria-busy", "true");
      try { await action(); }
      catch (error) { this.setNotice(error.message, true); }
      finally { this.busy = false; this.panel.removeAttribute("aria-busy"); }
    }

    async open() {
      if (this.busy) return;
      if (!this.popup && !this.dialog.open) this.dialog.showModal();
      await this.work(() => this.refresh());
    }

    close() { if (this.dialog?.open) this.dialog.close(); }
    setAvailable(available) { if (!this.popup) this.launcher.hidden = !available; }

    async refresh() {
      const generation = ++this.generation;
      const status = await this.request("status");
      if (generation !== this.generation) return;
      if (!status.exists || status.locked) this.auth(!status.exists);
      else await this.list();
    }

    auth(setup) {
      const password = element("input", { type: "password", id: "master-password", autocomplete: setup ? "new-password" : "current-password", minlength: setup ? "8" : "1", maxlength: "1024", required: "", placeholder: setup ? "至少 8 个字符" : "输入管理密码" });
      const confirmation = element("input", { type: "password", id: "master-confirm", autocomplete: "new-password", required: "", maxlength: "1024", placeholder: "再次输入管理密码" });
      const form = element("form", {}, [
        element("h2", { text: setup ? "创建你的本地密码库" : "解锁已保存的密码" }),
        element("p", { className: "hint", text: setup ? "设置管理密码，用于加密保存路由器密码。它与路由器登录密码不同，请妥善记住。" : "浏览器重启后需解锁一次。同一浏览器会话内，其他标签页可直接选择密码。" }),
        element("label", { for: "master-password", text: setup ? "管理密码" : "管理密码" }), password
      ]);
      if (setup) form.append(element("label", { for: "master-confirm", text: "确认管理密码" }), confirmation);
      form.append(element("div", { className: "buttons" }, [element("button", { className: "primary", type: "submit", text: setup ? "创建密码库" : "解锁密码库" })]), element("p", { className: "message", text: "仅保存在当前浏览器 · AES-GCM 加密 · 不上传服务器" }));
      form.addEventListener("submit", event => {
        event.preventDefault();
        this.work(async () => {
          if (setup && password.value !== confirmation.value) throw new Error("两次输入的管理密码不一致。");
          await this.request(setup ? "setup" : "unlock", { password: password.value });
          password.value = "";
          confirmation.value = "";
          await this.list();
        });
      });
      this.content.replaceChildren(form);
      password.focus();
    }

    async list(success = "") {
      const generation = ++this.generation;
      const records = await this.request("list");
      if (generation !== this.generation) return;
      this.records = records;
      const search = element("input", { type: "search", placeholder: "搜索密码名称", "aria-label": "搜索密码名称" });
      const list = element("div", { className: "list" });
      const count = element("div", { className: "count" });
      const render = () => {
        const filtered = records.filter(record => record.label.toLocaleLowerCase().includes(search.value.toLocaleLowerCase()));
        count.textContent = `已保存 ${records.length} 条密码`;
        list.replaceChildren();
        if (!filtered.length) list.append(element("div", { className: "empty", text: records.length ? "没有匹配的密码" : "还没有保存密码，点击“添加密码”开始。" }));
        for (const record of filtered) {
          const use = () => this.work(async () => {
            await this.onUse(record.id);
            await this.list();
            this.setNotice(`已填入“${record.label}”并点击 Log in。`);
            if (!this.popup) this.close();
          });
          const pick = element("button", { className: "pick", type: "button", "aria-label": `填入并登录 ${record.label}`, onclick: use }, [element("span", { className: "name", text: record.label }), element("span", { className: "masked", text: "••••••••  ·  点击登录" })]);
          const edit = element("button", { className: "text", type: "button", text: "修改", "aria-label": `修改 ${record.label}`, onclick: () => this.work(async () => this.edit(await this.request("get", { id: record.id }))) });
          const remove = element("button", { className: "text danger", type: "button", text: "删除", "aria-label": `删除 ${record.label}`, onclick: () => { if (!this.busy) this.confirmDelete(record); } });
          list.append(element("div", { className: "row" }, [pick, element("div", { className: "row-actions" }, [edit, remove])]));
        }
      };
      search.addEventListener("input", render);
      this.content.replaceChildren(
        element("p", { className: "hint", text: "选择一条密码，自动填入并点击路由器 Log in。" }),
        element("div", { className: "toolbar" }, [search, element("button", { className: "primary", text: "+ 添加密码", type: "button", onclick: () => { if (!this.busy) this.edit(); } })]),
        count, list,
        element("div", { className: "footer" }, [element("span", { text: "本地加密保存 · 每次选择只提交一次" }), element("button", { className: "text", text: "锁定密码库", onclick: () => this.work(async () => { await this.request("lock"); this.records = []; this.auth(false); }) })])
      );
      render();
      this.setNotice(success);
    }

    edit(record = {}) {
      const label = element("input", { id: "entry-label", type: "text", maxlength: "80", required: "", placeholder: "例如：实验室路由器 / 家用路由器" });
      label.value = record.label || "";
      const password = element("input", { id: "entry-password", type: "password", maxlength: "1024", required: "", autocomplete: "new-password", placeholder: "输入路由器登录密码" });
      password.value = record.password || "";
      record.password = "";
      const reveal = element("button", { type: "button", className: "text", text: "显示", "aria-label": "显示或隐藏密码", onclick: () => { password.type = password.type === "password" ? "text" : "password"; reveal.textContent = password.type === "password" ? "显示" : "隐藏"; } });
      const form = element("form", {}, [element("h2", { text: record.id ? "修改已保存的密码" : "添加一条密码" }), element("p", { className: "hint", text: "这里修改的是助手保存的条目，不会修改路由器本身的登录密码。" }), element("label", { for: "entry-label", text: "密码名称" }), label, element("label", { for: "entry-password", text: "路由器密码" }), element("div", { className: "secret" }, [password, reveal]), element("div", { className: "buttons" }, [element("button", { className: "secondary", type: "button", text: "取消", onclick: () => this.work(() => this.list()) }), element("button", { className: "primary", type: "submit", text: "保存密码" })])]);
      form.addEventListener("submit", event => {
        event.preventDefault();
        this.work(async () => {
          await this.request("save", { id: record.id, label: label.value, password: password.value });
          password.value = "";
          await this.list("密码已保存，下次访问仍可选择。");
        });
      });
      this.setNotice("");
      this.content.replaceChildren(form);
      label.focus();
    }

    confirmDelete(record) {
      this.setNotice("");
      this.content.replaceChildren(element("h2", { text: "删除这条密码？" }), element("p", {}, [element("span", { className: "delete-name", text: record.label })]), element("p", { className: "hint", text: "仅删除助手保存的条目，路由器登录密码不会改变。" }), element("div", { className: "buttons" }, [element("button", { className: "secondary", text: "取消", onclick: () => this.work(() => this.list()) }), element("button", { className: "primary danger", text: "确认删除", onclick: () => this.work(async () => { await this.request("delete", { id: record.id }); await this.list("密码已删除。"); }) })]));
    }
  }
  globalThis.RouterPasswordUI = RouterPasswordUI;
})();
