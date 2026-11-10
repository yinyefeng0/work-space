# 在另一台 Windows PC 部署

本包是源码部署包，需要目标电脑已安装 Python 3.7 或以上版本，只使用 Python 标准库，无需 pip 安装依赖。脚本也可通过 `py -3` 启动。

## 迁移步骤

1. 在旧电脑停止自动监控：Python 窗口按 Ctrl+C；如果安装了 Windows 计划任务，通过旧电脑的 `Start.cmd` 菜单 4 关闭后续运行。
2. 将整个 ZIP 复制到新电脑并解压，例如 `D:\Tools\demo-fileshare-sync`。请先解压再运行，不要在压缩包预览窗口中直接启动。
3. 双击 `Check-Deployment.cmd`，检查 Python、配置和本地目录访问情况。目标电脑需要 Windows，并能访问配置中的共享目录、公司网盘 HTTPS 443 和 CAS HTTPS 8443。
4. 双击 `Start-Python.cmd`，查看当前任务列表。使用菜单 10 检查每组本地路径和云盘路径；新电脑的磁盘目录如果不同，需要修改相应路径。
5. 选择菜单 2 验证会话。原电脑的加密 Cookie 不迁移，因此新电脑首次会使用包内已配置的自动登录信息重新完成 CAS 账密和 TOTP 认证；若包中未配置凭据，使用菜单 8 设置 TOTP，再用菜单 6 保存并验证账号密码。
6. 通过菜单 10 → 子菜单 7 配置压缩上传与等待时间。菜单 3 手动更新会跳过本轮静默等待，立即检查全部启用任务；首次跳过和增量规则仍有效。选择菜单 4 自动监控时，默认连续 300 秒无变化后才上传，按 Ctrl+C 停止。若上传前目录仍在变化，脚本会提示 `WAITING` 并暂缓本轮。

选择“整个目录 ZIP”时，发现变化后会打包当前目录全部文件，默认包名为 `demo_20261109_183025.zip`（北京时间，精确到秒），同秒重名自动加序号保留历史。通过菜单 10 → 子菜单 8 可为每组任务修改包名前缀。首次跳过模式下首轮仍不上传；后续变化触发的 ZIP 会包含全部现有文件。等待及压缩选项为每组独立设置，详见 README.md。

如果希望关闭窗口后由 Windows 自动运行，可在新电脑 `Start.cmd` 菜单 3 注册计划任务。请先完成 Python 登录验证，且不要同时运行前台自动监控和计划任务。旧电脑的计划任务不会随 ZIP 自动迁移。

## 包内配置和基线

`PACKAGE-MANIFEST.json` 的 `IncludesPrivateConfig` 表示是否携带私人配置：

- 为 `true`：`config.json` 包含打包时的目录配置、保存的账号密码和 TOTP 密钥，仅供本人迁移使用。
- 为 `false`：保留目录设置，但账号、密码和 TOTP 密钥为空，自动登录关闭，需要在新电脑本地填写。

若原电脑有 `.runtime/web-state.json`，本包会携带该同步基线。使用相同本地路径、云盘路径和网盘账号时，可以继续原有增量状态。修改路径或账号会形成新的同步范围，并按该任务的首次方式处理；`skip_existing` 会重新建立基线，不上传当时已有文件。

对于需要“从现在起只上传变化”的已有任务，可在菜单 10 中先选择首次方式 2，再通过子菜单 6 重建基线。重建会把当前所有文件视为现状，后续新增或修改才上传。

不会迁移原电脑的 Cookie、DPAPI 凭据、日志、锁文件、测试临时目录、Python 缓存或实际被监控的文件内容。用户自建任务以及公司共享目录访问权限，需要在新电脑确认。

## 常用命令

在解压后的项目文件夹打开 PowerShell：

```powershell
python.exe .\check_deployment.py
python.exe .\web_login_upload.py --check
python.exe .\web_login_upload.py --once
python.exe .\web_login_upload.py --once --skip-wait
python.exe .\web_login_upload.py --watch
```

如果 `python.exe` 不在 PATH，可使用 `py -3` 替换。完整菜单说明见 `README.md`。如需安装 Python，使用 [Python 官方 Windows 下载页](https://www.python.org/downloads/windows/)。

## 再次打包

```powershell
# 脱敏部署包：不携带保存的账号密码或 TOTP 密钥
python.exe .\package_release.py

# 私人迁移包：携带当前 config.json 的账号密码和 TOTP 密钥
python.exe .\package_release.py --include-private-config
```

输出位于 `dist`，不会写入 Git。每个 ZIP 附带 SHA-256 校验文件；Windows 可使用 `Get-FileHash -Algorithm SHA256 包文件.zip` 检查传输前后是否一致。
