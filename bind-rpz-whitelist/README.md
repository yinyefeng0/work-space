# Docker BIND9 RPZ IP 白名单

在 **Docker 宿主机**运行 `rpz_whitelist.py`，需要 Python 3.7+，无需 pip 安装依赖。
容器名固定为 `ubuntu22`，RPZ 路径固定为 `/etc/bind/db.rpz.local`。

## 使用

```bash
# 一次添加 IPv4 和 IPv6；示例地址请换成实际查询源地址
python3 rpz_whitelist.py add 192.168.1.101 2001:db8:1234:5678::101

# 支持明确的 CIDR 网段（网段中所有客户端都将放行）
python3 rpz_whitelist.py add 2001:db8:1234:5678::/64

# 删除指定条目，也可以一次传入多个 IPv4/IPv6
python3 rpz_whitelist.py remove 192.168.1.101
python3 rpz_whitelist.py remove 2001:db8:1234:5678::101
python3 rpz_whitelist.py remove 2001:db8:1234:5678::/64

# 查看条目
python3 rpz_whitelist.py list

# 清空本脚本添加的所有条目，保留原有拦截及手工配置
python3 rpz_whitelist.py clear

# 自动检测不适用时，明确指定容器内的服务重启命令
python3 rpz_whitelist.py add 31.0.0.45 2022:0:0:1::/64 --restart-command "service bind9 restart"
# 服务名也可能是 named，以容器内实际安装的服务为准
python3 rpz_whitelist.py add 31.0.0.45 2022:0:0:1::/64 --restart-command "service named restart"
```

当前用户需要能执行 `docker exec`；如权限不足，在 Linux 宿主机用 `sudo python3 ...`。
Windows 宿主机也可以使用 `python rpz_whitelist.py ...`。
这是命令行工具，不会自动发现拨号地址；重新拨号后需添加新地址并删除旧条目。

## 修改和重启

每次实际变更时，脚本会：

1. 通过 `ipaddress` 验证地址，生成 IPv4 `/32` 或 IPv6 `/128` 的单地址规则，或指定 CIDR 的网段规则。
2. 只更新文件开头的 `PYTHON RPZ CLIENT WHITELIST` 管理区块，递增 SOA serial，保留其他记录。
3. 在容器中加文件锁并检查原文件哈希，防止多个本脚本实例覆盖更新；发现文件已变化时要求重试。
4. 创建 `/etc/bind/db.rpz.local.backup.XXXXXXXX` 备份，写入后执行 `named-checkconf -z`。
5. 校验成功后，在容器内执行检测到或明确指定的重启命令。自动检测优先使用 `bind restart`，其次是正在运行的 systemd 中的 `bind9` / `named` 服务，最后是存在的 `/etc/init.d/bind9` / `/etc/init.d/named` 对应服务。
6. 校验失败时恢复原文件；重启命令失败时恢复原文件并再执行一次同一重启命令尝试恢复服务。恢复失败会提示备份路径。

重复添加、删除不存在的条目、清空已空的列表不会写文件或重启。
`remove` 按完整条目删除：删除单个 IPv6 地址不会从已有 `/64` 放行网段中排除该地址。
`clear` 只清空本脚本管理区块，不会删除其他位置的手工白名单。
备份保留在容器内，确认正常后可自行整理。

## clear 没有输出或一直等待

新版本会立即输出读取状态，更新过程会实时显示 `[1/5]` 到 `[5/5]` 的阶段。
旧版本会收集容器输出，等重启结束才显示，而且文件锁没有等待上限，因此可能长时间看不到输出。
这两项已修复；服务重启不再继承文件锁，避免服务子进程长期持有锁。

```bash
python3 -u rpz_whitelist.py clear
# 如果已确认容器的重启命令，也可以明确指定
python3 -u rpz_whitelist.py clear --restart-command "service bind9 restart"
```

- `[1/5]`：读取容器文件，宿主机最多等待 20 秒。
- `[2/5]`：检查工具和检测重启方式。
- `[3/5]`：等待文件锁，最多等待 10 秒；冲突时不会写入文件。不要通过删除锁文件来解除正在持有的锁。
- `[4/5]`：校验配置，最多等待 30 秒；失败或超时后恢复原文件。
- `[5/5]`：重启服务，最多等待 60 秒；失败或超时后恢复原文件并尝试一次恢复重启（同样最多 60 秒）。

容器内需要 GNU `timeout`，超时后的强制终止宽限为 2 或 5 秒。
宿主机更新命令总等待上限为 240 秒；若 Docker 自身超时，不能保证容器内任务已经停止或完成回滚，需先检查状态。
如果立即显示“本脚本管理的白名单已为空”，说明管理区块没有条目，不会触发重启。
`clear` 不删除管理区块以外的手工规则。

### 提示 RPZ lock is busy

这表示本次没有取得文件锁，本次操作尚未修改 RPZ。可能是另一个更新任务仍在执行，也可能是旧版本启动的后台进程继承了锁。
新版在锁冲突时会自动输出 `lslocks` 和简短进程列表（工具存在时），不会自动终止进程。
也可以在宿主机手动执行只读检查：

```bash
docker exec ubuntu22 sh -c 'lslocks -o PID,COMMAND,PATH; ps -eo pid,ppid,stat,comm'
```

先确定相关旧任务和进程，再处理；不要直接删除 `.whitelist.lock`，否则新文件和旧 inode 上的锁会分离，失去并发保护。
不要对未知 PID 使用 `kill -9`，特别是 `named` 或容器 PID 1。若需要重启服务或容器来释放继承的锁，会影响该服务/容器，应先确认锁的实际持有情况。
最新版本除了在启动重启命令时关闭锁描述符，也会在事务清理时显式解锁；这无法从外部释放旧任务已经持有的锁。

容器内需要 `sh`、`flock`、`sha256sum`、`mktemp`、`cp`、`cat`、`rm`、`timeout`、`named-checkconf` 和可用的服务重启命令。
不要求容器安装 Python。`bind restart` 不是每个容器都有的服务命令；仅存在于交互终端的 alias 不一定能用。
可用 `--restart-command "bind restart"` 强制指定原命令，或指定 `"service bind9 restart"`、`"service named restart"` 等实际可用的命令。
该参数会作为容器内 root shell 命令执行，只应填写你自己的可信管理命令。
自动模式找不到受支持的服务时会在修改 RPZ 前退出。自动模式不会通过 `rndc reload` 代替重启，也不会主动终止 `named` 进程。
如果容器通过 supervisor 等进程管理器启动 BIND，需要用此参数提供对应的重启命令。

适用于静态 RPZ 主区域，SOA 记录须直接写在此文件中；不支持通过 `$INCLUDE` 引入 SOA 或带 `.jnl` 的动态区域。
文件必须已被 BIND 的区域配置引用，且相关 `response-policy` 使用区域内记录动作（默认或 `policy given`），不能用 `policy nxdomain` 等强制覆盖整个区域的动作。
如果有多个 RPZ，包含放行规则的区域应排在可能拦截它的区域之前。
正常的校验/命令失败可自动回滚；容器被强制停止、宿主机掉电等情况仍需检查文件和备份。

## IPv4 / IPv6 地址如何选择

填写的是 **BIND9 实际看到的 DNS 请求源地址**，与查询 A 还是 AAAA 记录无关。

- IPv4 经路由器 NAT 后查询远端 BIND 时，可能看到拨号取得的公网 IPv4。放行它通常会放行同一路由器后所有共享该源地址的设备。
- IPv6 下样机常使用自身的公网 IPv6，而不是路由器 WAN 地址。只添加路由器 IPv6 不一定能覆盖样机。
- IPv6 临时地址会变化时，可选择放行明确的样机网段；`/64` 会覆盖整个网段，不是只放行某个 MAC。
- 拨号分配的 IPv6 前缀本身变化后，旧网段不会自动覆盖新网段，需要更新白名单。
- 如果 DNS 经代理/转发器或 Docker NAT 改写来源，以 BIND 实际看到的源地址为准。

`rpz-client-ip` 搭配 `rpz-passthru.` 对该来源的所有域名查询放行，并非只豁免 `fortest.com`。
编码规则及触发优先级参考 [BIND9 官方文档](https://bind9.readthedocs.io/en/v9.18.39/reference.html#response-policy-zone-rpz-rewriting)。

## 验证

在实际放行设备上，分别强制通过 IPv4 和 IPv6 访问 BIND：

```bash
dig -4 @<BIND的IPv4> <实际存在的域名.fortest.com> A
dig -6 @<BIND的IPv6> <实际存在的域名.fortest.com> AAAA
```

再从未放行的来源查询同一域名，对比拦截是否仍生效。域名应事先确认存在。
脚本只增加 RPZ 例外，不会更改 BIND 的监听地址、递归权限、Docker 端口映射或网络防火墙。
