function mountBugzillaPanel() {
  const host = document.createElement("div");
  host.id = "bugzilla-form-helper";
  host.lang = "zh-CN";
  const root = host.attachShadow({ mode: "closed" });
  const styles = new CSSStyleSheet();
  styles.replaceSync(`
:host {
  all: initial;
  position: fixed;
  inset: 14px 14px auto auto;
  display: block;
  z-index: 2147483647;
  width: min(420px, calc(100vw - 28px));
  color-scheme: light;
  font: 14px/1.45 system-ui, "Microsoft YaHei UI", sans-serif;
  color: #152541;
  --subtle: #4e6077;
  --border: #dbe4f1;
  --accent: #1752be;
  --error: #a1322b;
}
:host([data-collapsed]) { width: min(290px, calc(100vw - 28px)); }
:host([data-collapsed]) .panel > :not(.header) { display: none; }

* { box-sizing: border-box; }
[hidden] { display: none !important; }
.panel {
  max-height: min(540px, calc(100vh - 28px));
  display: flex;
  flex-direction: column;
  overflow: hidden;
  border: 1px solid #ccd8eb;
  border-radius: 12px;
  background: #f3f6fc;
  box-shadow: 0 10px 32px #15254129;
}
h1, h2, p { margin: 0; }
button, input, select, textarea { font: inherit; }
button { cursor: pointer; }
button:disabled { opacity: .6; cursor: default; }
:focus-visible { outline: 2px solid #3675ed; outline-offset: 2px; }

.header { flex: none; padding: 16px 18px 13px; background: #fff; border-bottom: 1px solid var(--border); }
h1 { font-size: 20px; font-weight: 720; }
#product { margin-top: 4px; color: var(--subtle); font-size: 12px; overflow-wrap: anywhere; }
.page-state { padding: 22px 20px; color: var(--subtle); }
.editor { min-height: 0; overflow-y: auto; padding: 14px 16px 8px; }
.firmware { padding: 12px; border: 1px solid #cdddf8; border-radius: 9px; background: #eaf1ff; }
.header-row, .firmware-header, .template-header { display: flex; align-items: baseline; justify-content: space-between; gap: 10px; }
.header-row button { flex: none; }
.firmware-header label { font-weight: 700; }
.text-button { padding: 2px 0 2px 6px; border: 0; background: transparent; color: var(--accent); font-size: 12px; }
.text-button:hover { text-decoration: underline; }
.firmware select { margin-top: 6px; }
.hint, #save-state { color: var(--subtle); font-size: 12px; overflow-wrap: anywhere; }
#firmware-hint { margin-top: 6px; }

.template { margin-top: 15px; }
h2 { font-size: 15px; }
.template > .hint { margin-top: 3px; }
details { margin-top: 9px; border: 1px solid var(--border); border-radius: 8px; background: #fff; }
summary { padding: 10px 12px; font-size: 13px; font-weight: 650; cursor: pointer; }
.field-list { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; padding: 0 12px 12px; }
.field-list:empty { display: none; }
.empty-fields { padding: 0 12px 12px; }
.field { display: grid; align-content: start; min-width: 0; gap: 4px; }
.field span { font-size: 12px; color: var(--subtle); overflow-wrap: anywhere; }
.field-wide { grid-column: 1 / -1; }
input, select, textarea {
  width: 100%;
  min-width: 0;
  padding: 7px 8px;
  border: 1px solid #cbd8ea;
  border-radius: 5px;
  background: #fff;
  color: inherit;
  font-size: 13px;
}
select { overflow: hidden; text-overflow: ellipsis; }
textarea { resize: vertical; min-height: 64px; }

footer { flex: none; padding: 10px 16px 13px; border-top: 1px solid var(--border); background: #fff; }
#sync-state:not(:empty) { margin-bottom: 7px; }
.primary-button { width: 100%; padding: 9px 12px; border: 0; border-radius: 6px; background: var(--accent); color: #fff; font-weight: 650; }
.primary-button:hover:not(:disabled) { background: #12469f; }
[data-error="true"] { color: var(--error) !important; }
`);
  root.adoptedStyleSheets = [styles];

  const panel = document.createElement("aside");
  panel.className = "panel";
  panel.setAttribute("aria-labelledby", "panel-title");
  panel.innerHTML = `
    <header class="header">
      <div class="header-row">
        <h1 id="panel-title">Bugzilla 表单助手</h1>
        <button id="collapse-panel" class="text-button" type="button" aria-expanded="true" aria-controls="page-state editor actions">收起</button>
      </div>
      <p id="product" hidden></p>
    </header>
    <p id="page-state" class="page-state" role="status">正在读取 Bugzilla 表单…</p>
    <div id="editor" class="editor" hidden>
      <section class="firmware" aria-labelledby="version-label">
        <div class="firmware-header">
          <label id="version-label" for="firmware">固件版本</label>
          <button id="refresh" class="text-button" type="button">刷新列表</button>
        </div>
        <select id="firmware" aria-describedby="firmware-hint"></select>
        <p id="firmware-hint" class="hint" aria-live="polite"></p>
      </section>
      <section class="template" aria-labelledby="template-title">
        <div class="template-header">
          <h2 id="template-title">表单配置</h2>
          <p id="save-state" role="status">编辑时自动保存</p>
        </div>
        <p class="hint">留空的配置会保留网页上的值。</p>
        <div id="fields"></div>
      </section>
    </div>
    <footer id="actions" hidden>
      <p id="sync-state" class="hint" role="status"></p>
      <button id="sync" class="primary-button" type="button">同步到 Bugzilla</button>
    </footer>
  `;
  panel.querySelector("#panel-title").title = "Bugzilla 表单助手 " + chrome.runtime.getManifest().version;
  const collapse = panel.querySelector("#collapse-panel");
  collapse.addEventListener("click", () => {
    const collapsed = host.toggleAttribute("data-collapsed");
    collapse.textContent = collapsed ? "展开" : "收起";
    collapse.setAttribute("aria-expanded", String(!collapsed));
  });
  root.append(panel);
  document.body.append(host);
  return root;
}
