# Ubuntu 拨号服务控制

Ubuntu 宿主机 `192.168.250.20` 和现网容器 `accel-ppp-lab` 都已安装 `/usr/local/bin/ipv6`。在任一端的 Ubuntu 终端、任意目录均可运行。宿主机命令和 Dibbler 自动检查统一读取 `/etc/default/ipv6-service-control` 中的 `IPV6_CONTROL_CONTAINER`，通过 Docker 调用该容器内的控制程序。

现网的 `ipv6 pppoe` 管理 `accel-pppd`。`ipv6 clients` 从 accel-ppp 查询 PPP 会话和 DHCPv6 分配，结合 DNS 轮换记录显示 Option 23 和 AFTR-Name。Dibbler 自动检查只核对物理 `wan`，PPPoE 接口的 DHCPv6 和 RA 由 accel-ppp 管理。

```bash
ipv6 all status
ipv6 all start
ipv6 all stop
ipv6 all restart
ipv6 --help
ipv6 -h
```

## 查看已有客户端

```bash
ipv6 clients
ipv6 clients 12:ff:00:cb:92:8b
ipv6 clients 12:ff:00:cb:92:8b --detail
ipv6 clients --help
```

查询在宿主机和容器内均可执行。默认显示与 `accel-cmd show sessions` 类似的表格，第二列 `model` 显示样机型号，其余列为接口、MAC、会话 ID、IPv4、IPv6、PD、类型、状态和连接时长。同一 WAN MAC 有活动 PPPoE 会话时，表格及详情只显示该接入和对应的租约，旧 WAN 租约在 DHCP 服务端按正常周期到期。`lease` 表示有租约记录，无法据此判断设备是否在线。MAC 筛选接受大写和小写。

PPPoE 行优先显示从客户端 Host-Uniq 提取的型号。DHCP 行优先显示当前 DHCPv4 租约里的主机名。没有首选字段时，两类行都改用 DHCPv6 Option 16 上报的 Vendor Class；仍无记录则显示 `-`。Host-Uniq 符合已验证的样机格式时，按样机上报的型号字段显示。Vendor Class 可能只写厂家，显示该字段时保留样机原文。

运行 `install_remote.py --update-cli --model-capture` 可升级查询工具并启用宿主机的 `ipv6-dhcpv6-models.service`。服务被动接收物理 `wan` 上的 PPPoE PADI/PADR 和物理 `wan`、PPP 接口上的 DHCPv6 客户端请求，仅保存按 MAC 关联的型号文本和 Vendor Class。已经在线的 PPPoE 样机在下次拨号时更新 Host-Uniq 记录。采集结果随容器配置包导出。

加 `--detail` 可按 MAC 展开会话与租约，查看 DNS、RA、AFTR-Name 和到期时间等详细信息。日期和时间按北京时间显示。

| 服务 | 显示的信息 |
| --- | --- |
| PPPoE | 会话号、PPP 接口、连接时长、已协商的 IPv4 地址与 PPP 对端网关、会话 DNS 配置、IPv6CP 地址、LCP 保活及已配置的超时 |
| Dibbler | IA_NA、IA_PD、快照状态、T1/T2、首选及有效期限、剩余时间、DNS Option 23、AFTR-Name Option 64 及其值 |
| radvd | 当前接口的 RA/SLAAC 前缀、首选及有效期限、RA 通告间隔、默认路由有效期 |
| dnsmasq | 当前 DHCPv4 租约 IP、主机名、配置的网关及 DNS、到期及剩余时间、地址池租期和估算的 T1/T2 |

PPPoE 用 IPCP 协商 IPv4，本身没有 DHCP 续租计时。若尚未协商成功，显示 IPv4 未协商。Dibbler 才提供 IA_PD，radvd 通告该接口上的 SLAAC 前缀，客户端实际剩余 RA 时间取决于最后一次收到通告的时间。[radvd 参数说明](https://github.com/radvd-project/radvd/blob/master/radvd.conf.5.man)

Dibbler 的剩余时间按租约快照的单调时钟时间戳计算。已过期记录单独标记，旧 PPP 接口的记录按当前 ifindex 排除。MAC 优先来自 PPPoE 会话或 WAN 邻居，必要时从以太网格式的 DUID 提取，无法关联时以 DUID 标识。DNS 和 AFTR-Name 来自 Dibbler 服务端选项，客户端是否已收到可通过 DHCPv6 应答确认。[Dibbler 租约计时源码](https://github.com/tomaszmrugalski/dibbler/blob/master/AddrMgr/AddrAddr.cpp)

dnsmasq 的租约文件保存到期时间，T1/T2 根据当前地址池和配置估算。报文中的值可能因 dnsmasq 调整或客户端请求而有所不同。[dnsmasq 计时源码](https://github.com/imp/dnsmasq/blob/master/src/rfc2131.c) · [RFC 2131 续租规则](https://www.rfc-editor.org/rfc/rfc2131.html#section-4.4.5)

将 `all` 替换为 `pppoe`、`dibbler`、`radvd`、`bind9`、`aftr` 或 `dnsmasq`，即可只操作该服务。普通用户可用 `sudo ipv6 all status`。宿主机的 Docker 调用也需要 Docker 权限。

```bash
ipv6 pppoe status
ipv6 dibbler restart
ipv6 radvd stop
ipv6 bind9 start
ipv6 aftr restart
ipv6 dnsmasq restart
```

每次执行打印操作名和最终状态。PPPoE 显示拨号会话数，Dibbler 检查 UDP 547 的接口，radvd 检查实例数，BIND9 检查 UDP 53 和 rndc，AFTR 检查进程和 `aftr0`，dnsmasq 检查 `wan` 上的 DHCPv4 UDP 67 监听。dnsmasq 启动前会用 `dnsmasq --test` 检查现有配置。这些检查用于确认服务状态，样机端到端上网仍需从样机侧验证。

`ipv6 all status`、`ipv6 bind9 status` 和 `ipv6 aftr status` 会显示对应的服务详情。BIND9 列出 `named` 实际监听的 IPv4、IPv6 地址、端口及协议，包括 rndc 控制端口。AFTR 直接读取容器内 `/etc/aftr/conf/aftr.conf`，显示 `address endpoint`、所有 `pool` 条目和 `nat` 静态映射。每条映射按外部 IPv4 和端口、内网 IPv4 和端口、B4 IPv6 的顺序显示。

- 返回码 `0` 表示操作成功，或状态查询没有发现异常。明确处于停止态的服务也可以正常查询。
- 返回码 `1` 表示操作失败或检测到异常。打印具体原因，相关日志位于容器内 `/var/log/ipv6-service-control.log` 和 `/var/log/ppp-dibbler-sync.log`。
- 返回码 `2` 表示命令参数错误。

停止或重启 PPPoE 会断开现有拨号。全量启动顺序是 BIND9、AFTR、Dibbler、radvd、dnsmasq、PPPoE，停止顺序相反。重启 AFTR 会中断已有 DS-Lite NAT 会话。

用 `ipv6 dibbler stop` 或 `ipv6 radvd stop` 手动停止后，PPP 上下线脚本会尊重该状态。对应的 `start` 或 `restart` 成功后恢复自动同步。Dibbler 准备启动时会备份租约，并清理绑定到已消失接口的租约。旧脚本仍在 `/home/script/`，其中部分旧命令会重置 Dibbler 配置或清空状态，日常启停应统一使用 `ipv6`。

`ipv6 aftr stop` 注释容器内 `/etc/dibbler/server.conf` 和 `/etc/dibbler/server.ppp.conf` 的 `option aftr`。`ipv6 aftr start` 在 AFTR 就绪后取消注释。成功重启后 AFTR-Name 保持启用。两份文件一起更新，PPP 重拨时生成的新接口配置也会采用同一状态。Dibbler 正在运行时，配置变更后会重启它，使后续 DHCPv6 应答应用该设置。Dibbler 已停止时，配置在它下次启动时生效。已有样机可能保留缓存的 AFTR 名称，直到重新获取 DHCPv6 配置。

宿主机的 `ipv6-dibbler-watch.service` 每 15 秒核对运行中 Dibbler 的 UDP 547 监听与实际 PPP 接口。若漏掉 IPv6 下线回调，检查服务会用当前接口重新生成 Dibbler 配置并重启 Dibbler。已手动停止 Dibbler 时会跳过检查。修复失败且 Dibbler 已停止时，下次检查会继续尝试恢复。检查日志可用 `journalctl -u ipv6-dibbler-watch.service` 查看。

## 文件与回退

- `ipv6` 为容器内的控制程序。
- `ipv6-host` 为宿主机入口，调用容器内的控制程序。
- `ipv6_clients.py` 读取客户端会话、租约和服务配置。
- `watch-dibbler` 和 `ipv6-dibbler-watch.service` 为宿主机的自动检查入口与 systemd 服务。
- `install_remote.py` 默认安装到 `accel-ppp-lab` 并切换宿主机入口和 Dibbler 检查目标，也可用 `--container` 指定目标。用 `--container-only` 可只安装容器端。运行时交互输入 SSH 密码，或用临时环境变量 `TASK_SSH_PASSWORD`。
- `install_remote.py --update-cli` 只更新目标容器内的 CLI 和客户端查询模块。安装时打印实际备份位置，宿主机入口备份在其 `host/` 子目录。
- 接入 AFTR-Name 联动前的 CLI 备份为容器内的 `/var/backups/ipv6-service-control/20261119-104522/ipv6`。
- 容器内原 PPP 同步脚本备份位于 `/var/backups/ipv6-service-control/20261119-102218/ppp-dibbler-sync.sh`。

以下历史回退命令中的备份位于旧容器 `ubuntu22`，适用于恢复到旧容器之后。现网工具如需重新部署，直接运行 `install_remote.py`。

如需仅回退 BIND9 和 AFTR 的状态显示，从宿主机恢复当时更新前的 CLI。

```bash
sudo docker exec --user 0 ubuntu22 flock -w 45 -o /run/ppp-ipv6-dibbler.lock sh -ec '
  install -m 0755 /var/backups/ipv6-service-control/20261119-112036/ipv6 /usr/local/bin/ipv6.rollback
  mv -f /usr/local/bin/ipv6.rollback /usr/local/bin/ipv6
'
```

如需撤销此工具，先把服务留在希望的运行状态，然后从宿主机恢复同步脚本并移除两个命令入口。

```bash
sudo systemctl disable --now ipv6-dibbler-watch.service
sudo docker exec --user 0 ubuntu22 flock -w 45 -o /run/ppp-ipv6-dibbler.lock sh -ec '
  install -m 0755 /var/backups/ipv6-service-control/20261119-102218/ppp-dibbler-sync.sh /etc/ppp/ppp-dibbler-sync.sh.rollback
  mv -f /etc/ppp/ppp-dibbler-sync.sh.rollback /etc/ppp/ppp-dibbler-sync.sh
  rm -f /usr/local/bin/ipv6 /var/lib/ipv6-service-control/dibbler.disabled /var/lib/ipv6-service-control/radvd.disabled
  rm -f /usr/local/lib/ipv6-service-control/ipv6_clients.py
'
sudo rm -f /usr/local/bin/ipv6
```

## 实机验证

2026-11-19（Asia/Shanghai），从宿主机执行了 `all restart`、`all stop` 和 `all start`，通过容器内入口核对状态。五项服务全停后均成功重新启动，两条样机会话自动重拨。重启前的重复 radvd 实例和 Dibbler 过期监听已消失。

在两条 PPPoE 会话在线时执行了单独的 Dibbler 停止和启动，并在停用期间运行 PPP 同步脚本，确认 Dibbler 保持停止。随后单独重启 radvd，PPPoE 服务保留相同 PID 和两条会话。BIND9 的 IPv4、IPv6 查询均返回 AFTR 地址 `2040::2`。在隔离测试容器中模拟缺少 `wan` 接口，确认 PPPoE 启动失败时显示原因并返回非零状态。

增加 dnsmasq 后，实机验证了其 `status`、`stop`、`start`、`restart`，并确认停止时 UDP 67 释放，启动和重启后恢复监听。宿主机及容器内的 `all status` 都显示六项服务正常。

AFTR-Name 联动已在宿主机和容器入口验证。实机检查确认两份文件的选项同时启停，运行中 Dibbler 的配置快照随之移除和恢复 Option 64，并持续保留 DNS Option 23。重复执行 `aftr stop` 时，Dibbler PID 保持稳定。测试结束后恢复 AFTR 和 Dibbler 测试前的停止状态，两份文件中的 AFTR-Name 已注释。

2026-11-19，实机发现此前的 `ppp1`（ifindex 164）已消失，Dibbler 仍保留其监听。手动恢复后，实机六项状态检查通过。已启用宿主机检查服务，并在隔离容器删除测试接口，复现过期监听并验证自动修复、Option 64 保留、正常监听时 PID 稳定、手动停止不会被拉起，以及修复中途退出后可恢复。

客户端查询已从宿主机和容器入口验证，测试时读到 3 个 MAC，其中 1 个有 PPPoE IPv6CP 会话，另 2 个有 DHCPv4 租约。双栈 IPCP 地址、网关与会话 DNS 的关联通过本地测试验证。

宿主机入口的 Docker 调用语义见 [Docker exec 文档](https://docs.docker.com/reference/cli/docker/container/exec/)。
