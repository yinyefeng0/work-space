'use strict';

(() => {
  const form = document.querySelector('#upload-form');
  const input = document.querySelector('#file-input');
  const dropzone = document.querySelector('#dropzone');
  const uploadButton = document.querySelector('#upload-button');
  const message = document.querySelector('#message');
  const progress = document.querySelector('#upload-progress');
  const bar = document.querySelector('#progress-bar');
  const percent = document.querySelector('#progress-percent');
  const progressLabel = document.querySelector('#progress-label');
  const selected = document.querySelector('#selected-file');
  const rows = Array.from(document.querySelectorAll('#file-list tr'));
  const search = document.querySelector('#file-search');
  const sort = document.querySelector('#file-sort');
  const collator = new Intl.Collator('zh-CN', { numeric: true, sensitivity: 'base' });
  let busy = false;

  function notify(text, success = false) {
    message.textContent = text;
    message.className = `notice ${success ? 'success' : 'error'}`;
    message.hidden = false;
  }

  // Storage may be unavailable in private browsing; upload still works.
  try {
    const saved = sessionStorage.getItem('file-transfer-result');
    if (saved) {
      sessionStorage.removeItem('file-transfer-result');
      notify(saved, true);
    }
  } catch (_) { /* Optional status persistence. */ }

  input.addEventListener('change', () => {
    const file = input.files[0];
    selected.textContent = file ? `已选择：${file.name} · ${(file.size / 1024 / 1024).toFixed(2)} MiB` : `保存位置：/${form.elements.dir.value}`;
    if (file && file.size > Number(form.dataset.maxSize)) notify('文件不能超过 300 MiB，请重新选择。');
  });

  let dragDepth = 0;
  dropzone.addEventListener('dragenter', event => {
    event.preventDefault();
    dragDepth++;
    if (!busy) dropzone.classList.add('drag-over');
  });
  dropzone.addEventListener('dragover', event => event.preventDefault());
  dropzone.addEventListener('dragleave', event => {
    event.preventDefault();
    if (--dragDepth <= 0) dropzone.classList.remove('drag-over');
  });
  dropzone.addEventListener('drop', event => {
    event.preventDefault();
    dragDepth = 0;
    dropzone.classList.remove('drag-over');
    if (busy) return;
    const files = event.dataTransfer.files;
    if (files.length !== 1) return notify('请每次拖入一个文件，单个文件最大 300 MiB。');
    try {
      input.files = files;
      input.dispatchEvent(new Event('change'));
      form.requestSubmit();
    } catch (_) {
      notify('当前浏览器不支持拖拽上传，请点击“选择文件”。');
    }
  });

  // Without JavaScript the form remains a standard multipart upload.
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (busy) return;
    const file = input.files[0];
    if (!file) return notify('请选择要上传的文件。');
    if (file.size > Number(form.dataset.maxSize)) return notify('文件不能超过 300 MiB，请重新选择。');
    const data = new FormData(form);
    const request = new XMLHttpRequest();
    request.open('POST', form.action);
    request.setRequestHeader('Accept', 'application/json');
    request.responseType = 'json';
    busy = true;
    input.disabled = true;
    uploadButton.disabled = true;
    message.hidden = true;
    progress.hidden = false;
    bar.value = 0;
    percent.textContent = '0%';
    progressLabel.textContent = '正在上传，请保持页面打开…';
    form.setAttribute('aria-busy', 'true');
    request.upload.addEventListener('progress', event => {
      if (!event.lengthComputable) return;
      const value = Math.round(event.loaded / event.total * 100);
      bar.value = value;
      percent.textContent = `${value}%`;
      if (value === 100) progressLabel.textContent = '传输完成，正在保存…';
    });
    request.addEventListener('load', () => {
      const result = request.response;
      if (request.status >= 200 && request.status < 300 && result?.success) {
        busy = false;
        notify(result.message, true);
        try { sessionStorage.setItem('file-transfer-result', result.message); } catch (_) { /* Optional. */ }
        window.location.assign(`?dir=${encodeURIComponent(form.elements.dir.value)}`);
      } else {
        notify(result?.message || `上传失败（HTTP ${request.status}），请检查服务器上传限制后重试。`);
      }
    });
    request.addEventListener('error', () => notify('网络连接中断，请检查文件列表后重试。'));
    request.addEventListener('abort', () => notify('上传已中止，请检查文件列表后重试。'));
    request.addEventListener('loadend', () => {
      busy = false;
      input.disabled = false;
      uploadButton.disabled = false;
      form.removeAttribute('aria-busy');
      progress.hidden = true;
    });
    request.send(data);
  });

  document.querySelector('#file-tools').hidden = false;
  const refresh = document.querySelector('#refresh-button');
  refresh.hidden = false;
  refresh.addEventListener('click', () => { if (!busy) window.location.reload(); });

  function filterFiles() {
    const query = search.value.trim().toLocaleLowerCase();
    let count = 0;
    for (const row of rows) {
      row.hidden = !row.dataset.name.toLocaleLowerCase().includes(query);
      if (!row.hidden) count++;
    }
    document.querySelector('#list-count').textContent = query ? `找到 ${count} 项 · 共 ${rows.length} 项` : `共 ${rows.length} 项`;
    document.querySelector('#empty-state').hidden = count > 0;
    document.querySelector('#empty-title').textContent = query ? '没有找到匹配的文件' : '这里还没有文件';
    document.querySelector('#empty-description').textContent = query ? '换个关键词试试，搜索仅限当前目录。' : '上传第一个文件，让分享从这里开始。';
  }
  search.addEventListener('input', filterFiles);
  sort.addEventListener('change', () => {
    rows.sort((a, b) => {
      if (sort.value === 'newest') return Number(b.dataset.modified) - Number(a.dataset.modified) || collator.compare(a.dataset.name, b.dataset.name);
      if (sort.value === 'size') return Number(b.dataset.size) - Number(a.dataset.size) || collator.compare(a.dataset.name, b.dataset.name);
      return collator.compare(a.dataset.name, b.dataset.name);
    });
    document.querySelector('#file-list').append(...rows);
  });

  window.addEventListener('beforeunload', event => {
    if (busy) { event.preventDefault(); event.returnValue = ''; }
  });
})();
