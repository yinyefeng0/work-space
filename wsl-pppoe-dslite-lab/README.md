# WSL PPPoE 与 DS-Lite 实验环境

此项目打包了本机已验收的 `ubuntu22-network-sync:20261121`、部署配置和离线 Docker 软件包。服务包括 PPPoE、双栈 DNS 轮换、DHCPv4、DHCPv6、RA、AFTR 和 PPTP。部署后按[手测用例](手测.md)验收。

## 拓扑和地址

```text
Windows 实体口 server20.0.0.10 ── 样机 WAN
        │
        └─ WSL-ServerDirect 外部交换机
           ├─ Windows vEthernet   20.0.0.10/24    2002:1234::3/64
           └─ WSL wan             20.0.0.20/24    2002:1234::1/64
              └─ Docker host 网络，PPPoE / DHCP / DNS / AFTR
```

| 用途 | 地址 |
|---|---|
| PPPoE IPv4 网关和池 | `21.0.0.20`，`21.0.0.30`–`21.0.0.93` |
| DHCPv4（直接接入 WAN） | `20.0.0.100`–`20.0.0.200` |
| DHCPv6 IA_NA（PPPoE） | `fd42:21:100::100`–`fd42:21:100::200` |
| DHCPv6 IA_PD（PPPoE） | 从 `fd42:21:200::/48` 委派 `/56` |
| PPPoE RA | 从 `fd42:21:300::/48` 通告每条链路的 `/64` |
| DNS A 组 | `20.0.0.11`、`20.0.0.30` 和 `fd42:21:10::1`、`fd42:21:10::3` |
| DNS B 组 | `20.0.0.20`、`20.0.0.40` 和 `fd42:21:10::2`、`fd42:21:10::4` |
| DS-Lite AFTR | `aftr.fortest6.com` → `fd42:21:40::2`，IPv4 转换地址 `20.0.0.50` |

Windows 回程路由把 `21.0.0.0/24` 和 `20.0.0.50/32` 交给 `20.0.0.20`，把 PPPoE 的三段 IPv6 前缀交给 `2002:1234::1`。WSL 的 systemd 服务设置 `wan` 和静态 IP，并在 Docker 的 `DOCKER-USER` 放行发往 Windows 测试地址的 PPPoE、AFTR 转发。

## 目录

| 文件 | 内容 |
|---|---|
| `artifacts/ubuntu22-network-sync-20261121.tar.gz` | 原镜像归档，约 67 MB |
| `offline/*.deb` | Ubuntu 24.04 amd64 的 Docker Engine 29.1.3 和本次安装所需依赖 |
| `config/runtime.tar.gz` | BIND、PPP、AFTR、Dibbler、dnsmasq、radvd、PPTP 与 DNS 轮换运行文件 |
| `config/host-services.sh`、`config/host-health.sh` | 容器启动和健康检查 |
| `systemd/` | WSL 网卡配置和 IPv4 转发规则 |
| `setup-windows.ps1`、`deploy.sh` | Windows 桥接与路由、WSL 部署入口 |
| `SHA256SUMS` | 归档、离线软件包和运行配置的校验值 |

复制部署包时请复制整个目录。镜像和 `.deb` 由本目录的 Git 忽略规则保留在本地。运行包使用独立的随机 PPP 测试密码和 BIND 密钥。真实设备 MAC 白名单、ACS Option 43 和历史 DHCP 租约按测试场景另行配置。

部署包给旧版 Dibbler 加了限时恢复。若停止等待超过 12 秒，脚本核对容器内的 PID 和可执行文件，再结束卡住的实例并按原流程启动 DHCPv6。

## 部署

准备 Windows 11、WSL 2、启用 systemd 的 Ubuntu 24.04 amd64 和专用直连网卡。当前机器已验证的 WSL 版本是 3.0.5。如果还没有发行版，在联网的 Windows PowerShell 执行 `wsl --install -d Ubuntu-24.04 --web-download`，按提示初始化账号。Docker 软件包随部署包提供。

### 1. 在 WSL 做隔离启动

从 PowerShell 运行 `wsl -d Ubuntu-24.04`，在 Ubuntu 进入本目录。当前工作区的路径示例如下。

```bash
cd /mnt/d/Public/yyf/2026OGSM/work-space/wsl-pppoe-dslite-lab
sha256sum -c SHA256SUMS
sudo bash deploy.sh stage
sudo docker ps --filter name=wsl-pppoe-dslite-stage
```

脚本在缺少 Docker 时从 `offline/` 安装软件包，随后导入镜像并核对 ID。隔离容器的网络模式为 `none`，启动后在内部建立测试链路。看到 `healthy` 后可清理这只测试容器。

```bash
sudo docker stop wsl-pppoe-dslite-stage
sudo docker rm wsl-pppoe-dslite-stage
```

### 2. 配置 Windows 专用网卡

在**管理员 PowerShell** 进入本目录，先确认网卡名称。创建外部交换机时，该物理链路会短暂重连。

```powershell
Get-NetAdapter
.\setup-windows.ps1 -AdapterName 'server20.0.0.10' -WhatIf
.\setup-windows.ps1 -AdapterName 'server20.0.0.10'
wsl --shutdown
wsl -d Ubuntu-24.04
```

脚本使用 HCN 创建绑定到该物理口的 `WSL-ServerDirect`，为 Windows 侧虚拟网卡设静态地址、回程路由和限定来源的 ping 放行规则，并合并 `%USERPROFILE%\.wslconfig` 中的 WSL 2 网络设置。WSL 重启后，通过 `wslinfo --networking-mode` 核对输出 `bridged`。

### 3. 启动 host 网络服务

在 Ubuntu 重新进入项目目录，执行以下命令。host 模式使用专用网卡的真实链路，请先处理该 WSL 上已经占用 `aftr0`、53/67/547 UDP 或 1723 TCP 的旧服务。当前机器上已有的 `ubuntu22-network-sync-host` 可继续服役，复刻部署可以先执行隔离步骤。

```bash
sudo bash deploy.sh serve
sudo docker ps --filter name=wsl-pppoe-dslite-serve
ip -br addr show dev wan
sudo cat /var/lib/wsl-pppoe-dslite-lab/serve/pppoe-login.txt
```

在样机上输入生成的测试账号，按[手测用例](手测.md)拨号。服务集依赖 WSL 实例在线。在实验期间可保留 Ubuntu 终端，或在 PowerShell 启动一个后台 WSL 进程。

```powershell
Start-Process wsl.exe -ArgumentList @('-d','Ubuntu-24.04','--exec','/bin/sleep','infinity') -WindowStyle Hidden
```

## 查看与调整配置

```bash
tar -tzf config/runtime.tar.gz
tar -xOzf config/runtime.tar.gz etc/dibbler/server.ppp.conf
sudo docker exec wsl-pppoe-dslite-serve /opt/network-migration/host-health.sh
sudo docker exec wsl-pppoe-dslite-serve cat /etc/ppp/pppoe-server-options
sudo docker exec wsl-pppoe-dslite-serve cat /etc/dibbler/server.ppp.conf
```

调整模板时，在 Linux 文件系统解包并保留文件权限，再重新打包和生成清单。配置包在创建容器时复制到其根目录，准备好新包后用新容器验收。每个部署模式的密码和密钥保存在 WSL 的 `/var/lib/wsl-pppoe-dslite-lab/<模式>/`。

需要排查时先查看容器日志、`wan` 地址以及 Windows 回程路由。

```bash
sudo docker logs --tail 60 wsl-pppoe-dslite-serve
sudo systemctl status wsl-server-direct wsl-pppoe-windows-forward
sudo iptables -nvL DOCKER-USER
ip -4 route get 20.0.0.50
```

参考 [WSL 网络设置](https://learn.microsoft.com/windows/wsl/wsl-config)、[Docker host 网络](https://docs.docker.com/engine/network/drivers/host/) 和 [DS-Lite RFC 6333](https://www.rfc-editor.org/rfc/rfc6333.html)。
