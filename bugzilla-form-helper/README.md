# Bugzilla 表单助手

## 安装

1. 在 Chrome 打开 `chrome://extensions`，或在 Edge 打开 `edge://extensions`。
2. 启用「开发者模式」，点击「加载已解压的扩展程序」，选择本目录 `bugzilla-form-helper`。
3. 在浏览器右上角的扩展菜单中固定「Bugzilla 表单助手」。

## 使用

1. 打开 `https://bugzilla.tp-link.com/enter_bug.cgi`，选定产品，进入新建 Bug 表单。
2. 点击右上角的扩展图标，按需填写表单配置。修改会自动保存在当前浏览器中，同一配置可以用于其他产品的同名字段。清空文本或选择「保留网页值」可移除对应配置。
3. 固件列表来自当前产品的 Version 下拉框。默认选中构建日期最新的可选固件，例如 `Build 261113` 表示 2026 年 11 月 13 日。手动改选仅作用于本次弹窗。页面仍在加载时，可以点击「刷新列表」。
4. 点击「同步到 Bugzilla」填写页面。检查填入内容后，在 Bugzilla 页面手动提交。
