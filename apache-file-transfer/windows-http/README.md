# Windows HTTP 文件中转站

使用 Apache 2.4 和 PHP 8，默认在 `http://127.0.0.1:8080/` 提供明文 HTTP。支持拖拽上传、目录浏览与文件下载，单文件上限为 300 MiB。

## 启动

在本目录打开 PowerShell 并执行以下命令。关闭窗口或按 `Ctrl+C` 可停止前台服务。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start.ps1
```

- 若该地址已由本目录的 Apache 提供服务，脚本会显示访问链接，可直接打开。
- 若端口被其他程序占用，加上 `-Port 8000` 可改用其他端口。
- 加上 `-Check` 可检查 Apache 配置。
- 加上 `-Background` 可在后台启动。停止本目录启动的后台服务可执行以下命令。

```powershell
$apachePath = (Resolve-Path -LiteralPath .\runtime\Apache24\bin\httpd.exe).Path
Get-Process httpd -ErrorAction SilentlyContinue |
    Where-Object Path -eq $apachePath |
    Stop-Process -ErrorAction SilentlyContinue
```

## 局域网访问

先停止本机实例，再用 `-ListenAddress` 指定要共享的网卡 IPv4 地址。把下面的示例地址换成这台 PC 在目标局域网里的实际地址。该局域网的设备可打开对应的 `http://<IP>:8080/`。

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\start.ps1 -ListenAddress 192.168.1.50
```

如果 Windows 防火墙拦截访问，可在入站规则中放行该网卡地址的 TCP 8080，并将远程地址限制为目标网段。能够访问站点的设备都可以上传和下载。

## 文件和日志

- 上传文件保存在 `data\files`。在这里创建子目录后，刷新页面即可浏览和上传到该子目录。
- Apache 日志位于 `data\access.log` 和 `data\error.log`。

## 在另一台 Windows PC 恢复运行时

若只复制了 Git 中的文件，请按以下位置解压 x64 运行时，再运行启动脚本。

- 将 Apache 2.4 解压到 `runtime\Apache24`，确保其中有 `bin\httpd.exe`。[Apache Lounge 下载](https://www.apachelounge.com/download/)
- 将 PHP 8 x64 **Thread Safe** ZIP 解压到 `runtime\php`，确保其中有 `php8apache2_4.dll`。[PHP for Windows 下载](https://www.php.net/downloads.php?os=windows&version=8.5)
- Apache 和 PHP 均需要 x64 Microsoft Visual C++ v14 运行库。[Microsoft 运行库下载](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist)
