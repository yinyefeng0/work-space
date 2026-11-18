# 双栈 DNS 轮换实机验证

日期：2026-11-18（Asia/Shanghai）。目标：Ubuntu `192.168.250.20` 上的 Docker `ubuntu22`。

## 实际重拨和报文结果

| 样机 WAN MAC | 本轮验证 | IPCP 的 DNS | 同会话 DHCPv6 的 DNS |
| --- | --- | --- | --- |
| `12:ff:00:cb:92:8b` | 第一次重拨，PPPoE Session `0x000a` | `30.0.0.10`, `30.0.0.30` | `2010::1`, `2010::3` |
| `12:ff:00:cb:92:8b` | 第二次重拨，PPPoE Session `0x000b` | `30.0.0.20`, `30.0.0.40` | `2010::2`, `2010::4` |
| `00:0a:eb:13:15:39` | 独立重拨 | `30.0.0.10`, `30.0.0.30` | `2010::1`, `2010::3` |

IPCP 报文中确认服务端建议的 Primary/Secondary DNS 被样机请求并由服务端 Configuration Ack 确认；DHCPv6 Reply 的 Option 23 与同一 PPP 进程预选的组一致。另一台样机重拨后，第一台的第二组保持不变。现场另外新增的 `46:6a:d2:26:8d:5a` 也被通用规则自动识别，无需写入 MAC 白名单。

四个 IPv4 地址和四个 IPv6 地址分别通过 UDP、TCP 查询 `aftr.fortest6.com AAAA`，16 次查询全部返回 `2040::2`。重复运行 PPP 同步脚本，轮换状态文件内容和 Dibbler PID 均保持不变。验证结束时三条 PPP 接口均为 UP，同步日志健康。

## 构建及逻辑检查

- 插件使用已安装 pppd 对应版本 `ppp-dev 2.4.9-1+1ubuntu3` 的头文件编译；`-Wall -Wextra -Werror` 通过。
- `pppd ... plugin ... dryrun noauth` 成功加载插件。
- BIND 配置和地址维护 Shell 脚本语法检查通过。
- 七个逻辑测试通过，覆盖 IPv4 先选组、IPv6 复用、重复回调、纯 IPv4 会话、不同样机独立计数、原有 IPv6 状态迁移，以及同 MAC 多会话的迟到回调不会倒退计数。

## 回退检查

备份目录：`/var/backups/ppp-dns-rotation/dualstack-20261118-230659/`。

已实际执行 `/usr/local/sbin/ppp-dns-dualstack-rollback --check`，验证备份 SHA-256、脚本语法及使用备份 options 文件时的 BIND 配置。当前保留已完成的双栈功能，未执行实际配置回退。回退步骤见 [DUALSTACK-ROLLBACK.md](DUALSTACK-ROLLBACK.md)。

## 原始证据

本地目录：`artifacts/dualstack-validation/`。

- `dualstack*-ipcp.pcap`：仅捕获 PPPoE IPCP，不包含 PPP 认证握手。
- `dualstack*-dhcpv6.pcap`：对应期间的 DHCPv6 报文。
- `ipcp.tsv`：MAC、PPPoE Session ID、IPCP Code、Primary/Secondary DNS；Code 2 为 Configuration Ack。
- `dhcpv6.tsv`：IPv6 源/目的、DHCPv6 类型和 DNS；类型 7 为 Reply。
- `rotation-history.jsonl`、`runtime-state.json`：选择/复用记录和最终状态。
- `dns-checks.txt`：16 次 DNS 查询结果。
- `rollback-check.txt`、`health.txt`：回退检查及最终健康检查。
- `pppoe-server-options`、`named.conf.options`、`server.conf`：最终配置快照。

验证范围为服务端配置、真实 PPP 重拨、IPCP 协商、DHCPv6 下发及 DNS 服务响应，未进入样机管理界面检查其显示。
