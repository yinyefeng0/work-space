# 在 Windows 实验 PC 安装 STUN 服务

在实验网 PC `30.0.0.100`（管理地址 `192.168.250.30`）上运行 Stuntman 1.2.16。Windows 服务 `LabStun` 延迟自动启动，监听 `30.0.0.100:3479/UDP`。UDP `3478` 由 TACS 使用。PhonerLite 客户端从 NAT 内侧访问这个 STUN 端点。

## 下载并编译服务启动程序

在目标 PC 上以管理员身份打开 **Windows PowerShell 5.1**，切换到本目录。该目录包含 [StuntmanService.cs](StuntmanService.cs)，它按现网参数启动和停止 Stuntman。以下命令用于首次安装，已有服务时可直接运行后面的验证命令。 [Stuntman 官方下载](https://www.stunprotocol.org/)

```powershell
$ErrorActionPreference = 'Stop'
$root = Join-Path $env:ProgramData 'Stuntman'
$source = (Resolve-Path -LiteralPath '.\StuntmanService.cs').ProviderPath
$ruleName = 'Lab-Stuntman-STUN-UDP-3479'

if (-not (Get-NetIPAddress -AddressFamily IPv4 -IPAddress '30.0.0.100' -ErrorAction SilentlyContinue)) {
    throw 'Configure the lab address 30.0.0.100 on this PC first.'
}
if (Get-Service -Name LabStun -ErrorAction SilentlyContinue) {
    throw 'LabStun already exists. Use the verification steps below.'
}
if (Get-NetUDPEndpoint -LocalPort 3479 -ErrorAction SilentlyContinue) {
    throw 'UDP 3479 is already in use.'
}
if ((Test-Path -LiteralPath $root) -or (Get-NetFirewallRule -Name $ruleName -ErrorAction SilentlyContinue)) {
    throw 'Inspect the existing Stuntman directory or firewall rule before installing.'
}

$zip = Join-Path $env:TEMP ('stunserver-win64-' + [guid]::NewGuid() + '.zip')
Invoke-WebRequest -UseBasicParsing `
    -Uri 'https://www.stunprotocol.org/stunserver_win64_1_2_16.zip' -OutFile $zip
$expected = 'CDC8C68400E3B9ECE95F900699CEF1535CFCF4E59C34AF9A33F4679638ACA3A1'
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) {
    throw 'The Stuntman ZIP does not match the verified deployment package.'
}

Expand-Archive -LiteralPath $zip -DestinationPath $root
Copy-Item -LiteralPath $source -Destination (Join-Path $root 'StuntmanService.cs')
$serviceExe = Join-Path $root 'StuntmanService.exe'
Add-Type -TypeDefinition (Get-Content -LiteralPath $source -Raw -Encoding UTF8) `
    -ReferencedAssemblies 'System.ServiceProcess.dll' `
    -OutputAssembly $serviceExe -OutputType ConsoleApplication
Remove-Item -LiteralPath $zip
```

## 注册服务并放行实验网流量

继续在同一管理员 PowerShell 中运行。服务使用 Windows 内置的 `LocalService` 账户，防火墙只允许实验网 `30.0.0.0/24` 和 `31.0.0.0/24` 访问该地址和端口。

```powershell
sc.exe create LabStun 'binPath=' $serviceExe 'start=' 'delayed-auto' `
    'obj=' 'NT AUTHORITY\LocalService' 'DisplayName=' 'Lab STUN Server'
if ($LASTEXITCODE -ne 0) { throw 'Could not create LabStun.' }

sc.exe failure LabStun 'reset=' '86400' 'actions=' 'restart/5000/restart/15000/restart/60000'
if ($LASTEXITCODE -ne 0) { throw 'Could not configure service recovery.' }

New-NetFirewallRule -Name $ruleName -DisplayName 'Lab STUN (UDP 3479)' `
    -Direction Inbound -Action Allow -Protocol UDP -Profile Any `
    -Program (Join-Path $root 'release\stunserver.exe') -LocalAddress '30.0.0.100' `
    -LocalPort 3479 -RemoteAddress @('30.0.0.0/24', '31.0.0.0/24')

Start-Service -Name LabStun
```

## 手动启动 stunserver.exe

在 `30.0.0.100` 上进入 Stuntman 的 `release` 目录。前台运行适用于临时验证，先确认 UDP `3479` 空闲。如果 `LabStun` 已在监听，就直接用后面的客户端命令验证现有服务。

```powershell
.\stunserver.exe --mode basic --family 4 --protocol udp `
    --primaryinterface 30.0.0.100 --primaryport 3479 --altport 3480
```

`basic` 模式只监听主端口。这里把备用端口参数设为 `3480`，以免默认的备用端口 `3479` 与自定义主端口冲突。按 `Ctrl+C` 结束前台进程，或运行 `.\stunserver.exe --help` 查看参数。

## 验证服务与 600 来电

在目标机上确认 `LabStun` 为 `Running`，同时确认 `30.0.0.100:3479` 已监听：

```powershell
Get-Service -Name LabStun
Get-NetUDPEndpoint -LocalAddress '30.0.0.100' -LocalPort 3479
```

官方 Windows ZIP 的 `release` 目录也带有 `stunclient.exe`。在 `600` 所在的电脑上解压整个 ZIP，保留同目录的 DLL，进入 `release` 后运行：

```powershell
.\stunclient.exe --mode basic 30.0.0.100 3479
```

`600` 所在电脑的实测输出：

```text
Binding test: success
Local address: 192.168.1.102:61802
Mapped address: 31.0.0.73:61802
```

这次探测从 `192.168.1.102:61802` 发出，路由器将源地址映射到 WAN 侧的 `31.0.0.73`，本次 UDP 源端口保持为 `61802`。`3479` 是 STUN 服务的目标端口，`61802` 是本次 UDP 探测的映射端口。TLS 注册和来电仍应以 SIP `Contact` 及实际 TCP 连接对端为准。

也可以在实验网 Windows PC 上打开 PowerShell，切换到本手册所在的目录，然后在当前会话中载入 [Test-Stun.ps1](Test-Stun.ps1) 并发送探测。预期看到 `Binding Success`，`MappedEndpoint` 是 STUN 服务器看到的探测端 IP 和端口。

```powershell
$probe = [scriptblock]::Create((Get-Content -LiteralPath '.\Test-Stun.ps1' -Raw))
& $probe -Server 30.0.0.100 -Port 3479
```

最后在 `600` 的 PhonerLite 中打开 **Configuration → Server → STUN Server**，填入 `30.0.0.100:3479`，保存并重新注册。`Proxy/Registrar` 继续使用 OpenSIPS 地址。用 `400` 拨 `600` 验证振铃、接听、双向语音和挂断。若 TLS 来电仍失败，对照 OpenSIPS 中 `600` 的注册 `Contact` 与已建立的 TLS 连接，确认地址和端口是否一致。 [PhonerLite 官方配置说明](https://lite.phoner.de/config_en.htm)
