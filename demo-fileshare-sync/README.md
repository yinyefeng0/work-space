# demo 文件夹同步工具

默认使用 Windows PowerShell 5.1，无需安装 Python、rclone 或网盘客户端。双击 **Start.cmd** 打开中文菜单，可选择手动更新、开启/关闭自动更新、查看状态和日志；另提供可选的 Python 网页登录方案。

## Python 网页登录方案（公司 CAS 统一认证）

如果使用账号密码访问 WebDAV 返回 401，而网页登录正常，可使用新增的 **Python 网页会话方案**。它不使用 WebDAV Basic 用户名/密码认证：先访问网盘登录页，跟随到 `https://logincas.tp-link.com:8443`，获取 CAS 表单的隐藏字段及一次性执行令牌，再提交账号密码，保留网盘会话 Cookie，用 Cookie 和 CSRF 令牌执行 WebDAV 上传。上传仍使用网盘本身的 WebDAV 接口，无法绕过服务器的接口禁用或上传权限限制。

需要 Windows 和 **Python 3.7+**，只使用标准库，不需要安装第三方包。首次使用时先设置同步文件夹，再登录验证所选目录的访问权限。

双击 **Start-Python.cmd**，或在原菜单选择 **7**，进入 Python 子菜单：

| Python 子菜单 | 功能 |
| --- | --- |
| 1 | 网页登录并验证目标目录可读，成功后保存加密会话，不上传文件 |
| 2 | 只检查已保存会话是否有效 |
| 3 | 手动更新一次到当前设置的云盘文件夹 |
| 4 | 按 `IntervalMinutes` 定时检查更新；需保持窗口开启，按 Ctrl+C 停止并返回菜单 |
| 5 | 输入本地监控文件夹和云盘目标文件夹，保存设置，不上传文件 |
| 0 | 返回 / 退出 |

建议先选 **5** 设置目录，再选 **1**，输入公司统一认证的实际用户名及密码。密码通过隐藏输入读取，不写入代码、配置或日志。网页登录通过后，再选 **3** 上传，或选 **4** 自动检查。Python 的定时模式在当前窗口运行，与原菜单选项 3 创建的 PowerShell 计划任务独立；原计划任务仍使用应用密码方案。不要同时开启两种自动模式。

### 自选本地文件夹和云盘文件夹

选择 Python 子菜单 **5**，或原 `Start.cmd` 菜单 **8**，按提示填写：

1. **本地监控文件夹**：支持完整磁盘路径（例如 `D:\项目资料`）和 UNC 共享路径（例如 `\\192.168.250.50\yyf\demo`）。目录必须存在且可读取；路径两边可以带引号。
2. **云盘目标文件夹**：填写相对于网盘“文件”根目录的完整路径（例如 `/【实验室文件中转-yinyefeng@tp-link.com.hk】/OGSM/项目备份`），也可以粘贴包含 `dir=` 参数的本网盘文件夹链接。只有文件夹 ID、不带 `dir=` 的链接需要改为填写目录路径。

输入时直接回车可保留当前值。菜单会显示当前本地和云盘路径，设置保存到 `config.json`，重启后继续使用。**本地文件夹的内容直接上传到所填云盘目录，不再额外追加本地文件夹名称。** 例如本地 `D:\项目资料\报告.docx`，云盘目标 `/团队资料/备份`，上传后是 `/团队资料/备份/报告.docx`。

云盘父目录必须已存在且当前账号可访问；目标的末级文件夹不存在时，会在同步时创建。请选择云盘中的具体文件夹，不能选择网盘根目录。设置目录本身不会上传文件或重新登录，可先保存设置，再通过子菜单 **2** 验证访问、**3** 手动上传。已保存的登录会话可继续使用。

设置对 PowerShell 和 Python 两个方案共用。Python 每轮同步会重新读取设置；更换来源或目标后会重新建立相应的增量状态，原目标中的文件会保留。

会话保存于 `.runtime/web-session.bin`，由 Windows DPAPI 加密，仅同一台电脑、同一 Windows 用户可解密。仅持久化目标网盘域的 Cookie，CAS 的通用 SSO Cookie 不保存。文件增量状态和日志分别位于 `.runtime/web-state.json`、`.runtime/web-sync.log`，不与原 PowerShell 状态混用。两种实现共享文件锁，避免同时同步。

会话失效时会停止并提示重新登录，不会保存密码或自动反复尝试认证。当前 HTTP 表单版本不支持验证码、二次验证、JavaScript 动态登录或其他登录页结构；如服务器要求这些步骤，需要改用用户在浏览器中完成登录的方案。

也可在此目录使用以下命令：

```powershell
# 交互设置本地文件夹和云盘文件夹（不上传）
python.exe .\web_login_upload.py --configure
# 第一步：仅登录验证，不上传
python.exe .\web_login_upload.py --login
# 验证已保存会话
python.exe .\web_login_upload.py --check
# 单次上传
python.exe .\web_login_upload.py --once
# 定时检查，Ctrl+C 停止
python.exe .\web_login_upload.py --watch
```

Python 的单向覆盖和保留远端旧文件规则与下面说明一致。单个文件失败后，下一次运行或定时检查会重试，不进行分块续传。

## 默认同步位置（可通过菜单修改）

- 来源：`\\192.168.250.50\yyf\demo`
- 目标：公司网盘 `【实验室文件中转-yinyefeng@tp-link.com.hk】/OGSM/demo`
- 首次上传全部文件及子文件夹，以后上传新增或内容变化的文件，保留空文件夹。
- 源文件覆盖网盘同名文件；网盘修改不会下载到来源。源文件删除或改名后，网盘旧文件会保留。
- 检查源文件 SHA-256 和远端 ETag/大小，未变化时跳过上传；远端文件被删除后，下次会重新上传。

## 首次使用

1. 双击 `Start.cmd`，选择 **1 配置 / 更新网盘账号**。
2. 登录目标网盘，在“文件设置”中复制 **WebDAV 根地址**，输入到脚本中。例如 `https://fileshare-sz.tp-link.com/remote.php/dav/files/你的用户ID/`。也支持服务器提供的 `/remote.php/webdav/` 根地址。浏览器中的 `index.php/apps/files/...` 地址不能直接用于上传。不要在根地址后附加 `OGSM` 路径。
3. 在凭据窗口输入 WebDAV 用户名和应用密码；如果公司未开放应用密码或 WebDAV，需要联系网盘管理员。浏览器已有登录状态不会自动传给脚本。
4. 脚本验证账号和 `OGSM` 目录可访问后保存配置。返回菜单，选择 **2 手动更新**，或 **3 开启自动更新**。

PowerShell 方案需要单独配置 WebDAV 应用密码凭据；Python 网页登录方案按上文操作即可。

## 手动 / 自动选项

| 菜单 | 功能 |
| --- | --- |
| 1 | 配置账号与 WebDAV 根地址，验证连接 |
| 2 | 立即更新一次，完成后返回菜单 |
| 3 | 注册 Windows 计划任务并立即启动；默认每分钟检查一次，登录时也会触发 |
| 4 | 删除本工具的计划任务，停止后续自动检查；本轮上传正常完成 |
| 5 | 查看计划任务、上次结果和下次运行时间 |
| 6 | 查看最近 40 行日志 |
| 7 | 进入 Python 网页登录及上传子菜单（独立会话方案） |
| 8 | 输入本地监控文件夹和云盘目标文件夹，需要 Python |
| 0 | 退出菜单；已开启的自动任务继续工作 |

自动与手动可以同时使用，文件锁会阻止重复运行。自动任务使用当前 Windows 用户身份，不需要管理员权限或保存 Windows 登录密码。电脑必须开机、当前用户保持登录，并能访问共享目录和网盘；锁屏后仍可运行，注销或关机期间不会同步，下次登录后补传。自动更新采用定时检查，通常在下一轮发现变化；大文件上传需要额外时间。

修改 `config.json` 的 `IntervalMinutes` 可调整自动检查间隔，修改后重新选择菜单 3。不要移动已注册任务的代码文件夹；需要移动时先关闭自动更新，移动后重新开启。

## 配置及日志

原菜单 **8** 或 Python 子菜单 **5** 可交互设置本地来源和云盘目标；也可直接修改 `config.json` 中的来源、网盘目录、目标文件夹名、检查间隔和请求超时。默认把整个 `demo` 文件夹放到 `OGSM` 中。目标父目录必须已经存在，工具不会自动创建或改写其他上级目录。

本机运行数据保存在 `.runtime`（已加入 `.gitignore`）：

- `credential.xml`：由 Windows DPAPI 加密的网盘凭据，仅创建它的 Windows 用户在同一台电脑上可解密；不保存明文密码。
- `state.json`：已上传文件的 SHA-256、ETag 及同步范围。
- `sync.log`：结果与错误日志，超过 5 MB 轮转一次。
- `sync.lock`：用于防止同时运行；文件存在本身不表示任务正在运行。

传输使用 HTTPS 和正常证书验证，禁止重定向。失败不会触发删除，后续运行会重新检查；单个文件失败时会继续处理其他文件。读取中的文件若发生变化，会在后续轮次重试。为避免同步到共享目录外的文件，检测到符号链接或目录联接时会停止该轮。

网盘正在被其他程序同时修改时可能收到 HTTP 412，下一轮会重新检查并以来源文件为准。HTTP 401/403 通常表示凭据无效或无写入权限；404 表示 WebDAV 地址、用户ID或目标父目录不匹配。源目录断网、任务执行失败时，可先选菜单 2，再通过菜单 6 查看日志。脚本不支持分块续传；单次 PUT 文件大小受服务器限制，超大文件可能需要增大超时或改用官方客户端。

## 命令行（可选）

在此文件夹中运行：

```powershell
# 配置账号
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Setup.ps1
# 手动更新一次
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Sync.ps1
# 开启 / 关闭 / 查看自动更新
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\AutoSync.ps1 -Action Enable
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\AutoSync.ps1 -Action Disable
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\AutoSync.ps1 -Action Status
```

如组织策略禁止脚本运行，需要管理员允许此脚本；进程级参数不会改写系统执行策略。不要将 `.runtime` 上传或提交到代码仓库。

## 验证

`tests/Run-Tests.ps1` 使用本机模拟 WebDAV 服务和临时文件，验证首次上传、中文及特殊字符路径、空目录、跳过未变化文件、内容变化、远端删除后补传、保留远端旧文件、断开来源及请求失败，不连接或上传到公司网盘。测试需要本机 Python 3。

`tests/Test-Modes.ps1` 验证菜单和自动任务的启停逻辑，通过模拟注册函数检查计划任务定义，不启用实际自动同步任务。测试临时数据位于 `tests/.work`（已忽略）。

`python.exe -m unittest discover -s tests -p test_web_login_upload.py -v` 验证 Python 的模拟 CAS 登录、执行令牌、会话加密、过期处理、增量上传和互斥锁；使用模拟传输，不提交真实账号、不访问公司服务器。

实现参照 [Nextcloud 官方 WebDAV 文档](https://docs.nextcloud.com/server/latest/developer_manual/client_apis/WebDAV/basic.html)。目标网盘的实际 WebDAV 开放情况和账号权限，需首次配置时验证。
