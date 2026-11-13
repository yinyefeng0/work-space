# TP-Link 自动进入登录页

适用于 Windows 10/11 上的 Microsoft Edge / Google Chrome（Chromium 120 及以上），根据提供的 `Welcome.html` 实现。欢迎页和弹窗按固定结构定位，英语、德语不影响点击。到达登录页后停止，不填写或提交密码。

## 安装与使用

1. 将整个文件夹解压到一个固定的本地目录。
2. Edge 打开 `edge://extensions/`；Chrome 打开 `chrome://extensions/`，开启“开发人员模式”。
3. 点击“加载解压缩的扩展”，选择含 `manifest.json` 的本目录。
4. **如果需要首次证书提醒也自动处理**：双击 `native-helper\install.cmd`。安装只使用 Windows 自带的 .NET Framework 编译器，无须安装 Python、Node 或使用管理员权限。
5. 点开扩展图标，点击“检查本机助手”，应显示“本机助手已连接”。
6. 访问 **http://tplinkmodem.net/**，或点击扩展弹窗中的“打开路由器页面”。

默认开启两项自动功能。已经打开的欢迎页需要刷新一次。如果停在证书提醒页，安装助手后刷新该页，或从 HTTP 入口重新进入即可。

扩展固定 ID：`hhmgbipjlpiejpeamlncfjkohmffimee`。`manifest.json` 中的公开 `key` 用来保持 ID 一致，不是密码或私钥；请保留它以便本机通信识别。

## 自动执行流程

1. 点击欢迎页的 `#click-continue`。
2. 在 `#welcome-modal-container` 中点击最后一个按钮（OK），保留路由器的 `/cgi/welcome` 请求及原本的响应跳转逻辑。
3. 如果证书已被浏览器允许，直接到达登录页。
4. 如果遇到 `net::ERR_CERT_AUTHORITY_INVALID`，扩展激活路由器标签页，调用本机助手点击证书提醒中的“高级 → 继续访问”。支持提醒界面的英语、德语和简体中文，另含繁体中文常用按钮文字。
5. 发现可见的 `input[type="password"]` 后停止。

只安装浏览器扩展也可以自动完成前两步；首次证书提醒需要手动继续。之后浏览器仍记得允许访问时，扩展即可自动到达登录页。浏览器清除记录、证书变化或重新启动后是否再次提醒，由浏览器决定。

## 为什么需要本机助手

证书提醒属于浏览器内部页面，普通内容脚本无法运行。实测当前 Edge 连通过 `chrome.debugger` 向该页面发送命令也会拒绝。因此本扩展通过浏览器官方 Native Messaging 与一个单一用途的 Windows 程序通信，由 Windows UI Automation 操作可见按钮。扩展不申请 `debugger` 权限，不要求开启远程调试。

助手源码为 `native-helper\NativeHost.cs`。安装脚本在同目录编译 `TplinkCertificateHelper.exe`，生成本机通信配置，并在当前用户的以下位置注册：

- `HKCU\Software\Microsoft\Edge\NativeMessagingHosts\net.tplinkmodem.auto_continue`
- `HKCU\Software\Google\Chrome\NativeMessagingHosts\net.tplinkmodem.auto_continue`

运行 `native-helper\uninstall.cmd` 可移除上述注册。移动目录后需要重新运行 `install.cmd`。扩展更新代码后，先在扩展管理页重新加载，再刷新路由器页面。

## 范围与限制

自动继续意味着接受当前访问的未受信任证书，请在确认连接的是自己的路由器时使用。

- 只处理准确域名 `tplinkmodem.net`，不包含相似域名、子域名或 IP 地址。
- 只处理顶层 HTTPS 导航的 `ERR_CERT_AUTHORITY_INVALID`，其他证书错误保留人工处理。
- 助手每次点击前核验前台窗口是 Edge/Chrome、地址栏与此次失败的 HTTPS 地址一致、页面包含指定证书错误。
- 处理时会切换到路由器标签页，请暂时保留该标签页在前台。切换窗口/标签页、关闭开关或超时会停止；桌面锁定、浏览器无障碍接口不可用、企业策略禁止继续时，可能需要手动操作。
- 不全局关闭证书校验，不修改系统信任证书，不上传数据。不操作其他浏览器设置。
- 可以与现有 `tplink-password-helper` 同时加载。

扩展权限：`storage` 保存开关和会话状态；`webNavigation` 监听该域名的导航错误；`nativeMessaging` 调用固定名称的本机助手。网站权限仅为 `http://tplinkmodem.net/*` 与 `https://tplinkmodem.net/*`。

欢迎页最多等待 45 秒，入口最多尝试 3 次，OK 每个文档只点击一次。本机助手最多等待 8 秒，扩展通信在 12 秒后超时。失败时扩展图标显示 `!`，点击可查看原因。

API 依据：[Chrome Native Messaging](https://developer.chrome.com/docs/extensions/develop/concepts/native-messaging)、[Edge Native Messaging](https://learn.microsoft.com/en-us/microsoft-edge/extensions/developer-guide/native-messaging)。
