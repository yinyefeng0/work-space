# PPPoE / DS-Lite IPv6 DNS 两组轮换

部署目标：`root@192.168.250.20` 上的 Docker 容器 `ubuntu22`，使用现有 PPP IPv6 上下线同步脚本。

| 会话顺序（每台样机独立） | 下发的两个 IPv6 DNS |
| --- | --- |
| 首次登记 | `2010::1`, `2010::3` |
| 下一次 PPPoE 重拨 | `2010::2`, `2010::4` |
| 再下一次重拨 | `2010::1`, `2010::3` |

所有现有及新增 PPPoE 样机自动适用。通过 rp-pppoe 的会话参数识别 WAN MAC，不按 `ppp0`、`ppp1` 编号记忆客户端。使用引导 ID、接口索引、链路本地地址、pppd PID 和进程启动时间识别新会话。重复上线回调、手工同步和 DHCPv6 续租不会轮换；不同样机之间互不改变轮换计数。JSON 状态保存在容器磁盘中，重启容器不会清零。清除或重建容器的可写层则会失去这份状态。

实机重拨、DHCPv6 抓包及 DNS 查询结果见 [VALIDATION.md](VALIDATION.md)。

`2010::3/128` 和 `2010::4/128` 添加在 `wan` 接口，BIND 同时监听四个地址；PPP 同步脚本在每次运行时补齐缺失地址并通知 BIND 重新扫描接口。沿用已有 AFTR 域名和所有 DNS 区域、转发及 RPZ 策略。两组地址都由同一套 BIND 提供解析。

## 容器内文件

- `/etc/ppp/ppp-dibbler-sync.sh`：在已有同步锁内调用轮换工具，并为每个 PPP 接口生成单独的 DNS 选项。
- `/usr/local/sbin/ppp-dns-rotate.py`：识别客户端和新会话，选择 DNS 组并原子保存状态。
- `/usr/local/sbin/ppp-dns-addresses.sh`：确保新增地址存在并刷新 BIND 监听。
- `/etc/bind/named.conf.options`：IPv6 DNS 监听地址扩展到四个。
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

## 备份与回退

容器内第一次改动前的同步脚本、Dibbler 和 RADVD 配置保存在：

`/var/backups/ppp-dns-rotation/20261118-210220/`

增加双地址组前的 BIND 配置、单地址轮换工具与状态保存在：

`/var/backups/ppp-dns-rotation/20261118-210542/`

完整回退时应先在 `/run/ppp-ipv6-dibbler.lock` 锁内恢复第一次备份中的同步脚本和第二次备份中的 `named.conf.options`，然后运行原同步脚本，执行 `rndc reconfig`。轮换脚本和状态可以保留为停用文件。确认 BIND 已停止监听新增地址后，可分别删除 `wan` 上的 `2010::3/128`、`2010::4/128`。

本地 `artifacts/` 保存部署前后脚本及验证记录，不包含 SSH 密码。`deploy.py` 是本次环境专用部署工具，需要 Paramiko；密码从交互提示或临时环境变量 `TASK_SSH_PASSWORD` 读取。
