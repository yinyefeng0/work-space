# PPPoE 双栈 / DS-Lite DNS 两组轮换

部署目标：`root@192.168.250.20` 上的 Docker 容器 `ubuntu22`。IPv4 DNS 在 PPP IPCP 中协商，IPv6 DNS 通过现有 Dibbler DHCPv6 服务下发。

| 会话顺序（每台样机独立） | IPv4 DNS | IPv6 DNS |
| --- | --- | --- |
| 首次登记：第一组 | `30.0.0.10`, `30.0.0.30` | `2010::1`, `2010::3` |
| 下一次 PPPoE 重拨：第二组 | `30.0.0.20`, `30.0.0.40` | `2010::2`, `2010::4` |
| 再下一次重拨：第一组 | `30.0.0.10`, `30.0.0.30` | `2010::1`, `2010::3` |

所有现有及新增 PPPoE 样机自动适用。通过 rp-pppoe 的会话参数识别 WAN MAC，不按 `ppp0`、`ppp1` 编号记忆客户端。pppd 插件在认证完成、IPCP 开始之前，按引导 ID、pppd PID 和进程启动时间预先选定一组；后续 IPv6 上线直接沿用，因此一次拨号只推进一次。重复上线回调、手工同步和 DHCPv6 续租不会轮换；不同样机之间互不改变轮换计数。升级时沿用先前 IPv6 轮换历史，已登记样机下一次拨号使用上一组的另一组。

JSON 状态保存在容器磁盘中，重启容器不会清零。清除或重建容器的可写层则会失去这份状态。已经在线且尚未加载插件的 PPP 会话，会在下一次重拨时启用 IPv4 DNS 轮换。

实机双栈重拨、IPCP/DHCPv6 抓包及 DNS 查询结果见 [DUALSTACK-VALIDATION.md](DUALSTACK-VALIDATION.md)。最初 IPv6 改动的验证保留在 [VALIDATION.md](VALIDATION.md)。

`2010::3/128`、`2010::4/128`、`30.0.0.30/32`、`30.0.0.40/32` 添加在 `wan` 接口，BIND 监听四个 IPv4 和四个 IPv6 DNS 地址；在 PPP 网络阶段和 IPv6 同步时补齐缺失地址并通知 BIND 重新扫描接口。沿用已有 AFTR 域名和所有 DNS 区域、转发及 RPZ 策略。两组地址都由同一套 BIND 提供解析。

## 容器内文件

- `/etc/ppp/ppp-dibbler-sync.sh`：在已有同步锁内调用轮换工具，并为每个 PPP 接口生成单独的 DNS 选项。
- `/usr/local/lib/pppd/ppp-dns-ipcp.so`：pppd 2.4.9 插件，认证后设置 IPCP 两个 DNS。
- `/etc/ppp/pppoe-server-options`：通过 `plugin` 指令加载插件；原有两条 `ms-dns` 在网络阶段由所选组覆盖。
- `/usr/local/sbin/ppp-dns-rotate.py`：识别客户端和新会话，为 IPv4 预选、为 IPv6 复用 DNS 组，并在独立文件锁内原子保存状态。
- `/usr/local/sbin/ppp-dns-addresses.sh`：确保新增地址存在并刷新 BIND 监听。
- `/etc/bind/named.conf.options`：IPv4 和 IPv6 分别监听四个地址。
- `/var/lib/dibbler/ppp-dns-rotation.json`：每个 MAC 最近一次使用的 DNS 组及会话标识。
- `/var/log/ppp-dns-rotation.log`：每次新会话分组的 JSON 行记录，时间为 UTC。
- `/var/log/ppp-dibbler-sync.log`：原有同步日志，额外记录各接口 DNS 组。

原有服务会在接口变化时重启共享的 Dibbler 和 RADVD，其他在线样机可能短暂等待 DHCPv6 重传；其已分配 DNS 组不会因此改变。容器原有启动方式和 Docker restart policy 未修改。

## 查看当前组及轮换历史

在宿主机执行：

```bash
docker exec ubuntu22 cat /var/lib/dibbler/ppp-dns-rotation.json
docker exec ubuntu22 tail -10 /var/log/ppp-dns-rotation.log
docker exec ubuntu22 grep 'option dns-server' /etc/dibbler/server.conf
```

物理 `wan` 接口原有静态配置保留 `2010::1,2010::2`；轮换作用于通过 PPPoE 建立的 `pppN` 接口。

## 此次 IPv4 扩展的备份与回退

备份目录：`/var/backups/ppp-dns-rotation/dualstack-20261118-230659/`。

以下命令在 Ubuntu 宿主机执行。先检查备份，再按需回退此次扩展，恢复固定 IPv4 DNS `30.0.0.10、30.0.0.20`，保留原有 IPv6 两组轮换：

```bash
docker exec ubuntu22 /usr/local/sbin/ppp-dns-dualstack-rollback --check
docker exec ubuntu22 /usr/local/sbin/ppp-dns-dualstack-rollback --apply
```

`--check` 不修改配置。`--apply` 会恢复五个文件并让已加载插件的样机短暂断线重拨。完整步骤、备用入口及核对方法见 [DUALSTACK-ROLLBACK.md](DUALSTACK-ROLLBACK.md)。回退脚本已执行检查模式；保留双栈功能，未在生产容器执行实际回退。

## 最初 IPv6 改动的备份与完整回退

容器内第一次改动前的同步脚本、Dibbler 和 RADVD 配置保存在：

`/var/backups/ppp-dns-rotation/20261118-210220/`

增加双地址组前的 BIND 配置、单地址轮换工具与状态保存在：

`/var/backups/ppp-dns-rotation/20261118-210542/`

完整回退时先执行上面的 IPv4 扩展回退，停止加载本次 pppd 插件；再在 `/run/ppp-ipv6-dibbler.lock` 锁内恢复第一次备份中的同步脚本和第二次备份中的 `named.conf.options`，然后运行原同步脚本，执行 `rndc reconfig`。轮换脚本和状态可以保留为停用文件。确认 BIND 已停止监听新增地址后，可分别删除 `wan` 上的 `2010::3/128`、`2010::4/128`。

本地 `artifacts/` 保存部署前后脚本及验证记录，不包含 SSH 密码。`deploy.py` 是本次环境专用部署工具，需要 Paramiko；密码从交互提示或临时环境变量 `TASK_SSH_PASSWORD` 读取。

`deploy_dual_stack.py` 为本次双栈扩展的部署工具，默认只在容器 `/run` 中编译和检查，通过 `--apply` 写入配置；已启用插件时会拒绝重复部署。插件使用与当前 pppd 完全相同版本的 `ppp-dev 2.4.9-1+1ubuntu3` 头文件编译，仅下载、解包头文件，未升级系统 PPP 软件包。后续若升级 pppd 的 ABI 或版本，应在启用插件前重新编译并验证。
