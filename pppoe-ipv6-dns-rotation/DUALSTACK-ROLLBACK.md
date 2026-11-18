# 回退此次 IPv4 DNS 轮换扩展

此次双栈扩展之前，IPv4 DNS 固定为 `30.0.0.10、30.0.0.20`，IPv6 已经按两组轮换。以下回退恢复到这个状态，保留原有 IPv6 DNS 轮换功能。

在 **Ubuntu 宿主机**执行下面的命令。容器名为 `ubuntu22`。

## 先检查备份

```bash
docker exec ubuntu22 /usr/local/sbin/ppp-dns-dualstack-rollback --check
```

只校验备份文件的 SHA-256、Python/Shell 语法，以及恢复后 BIND 配置的语法，不修改当前配置或断开会话。

## 执行回退

```bash
docker exec ubuntu22 /usr/local/sbin/ppp-dns-dualstack-rollback --apply
```

回退脚本会恢复以下五个文件，刷新 BIND，并让已加载本次插件的 PPP 会话断开后重新拨号，因此相关样机会短暂断网：

- `/etc/ppp/pppoe-server-options`：恢复固定 IPv4 DNS，移除插件加载项。
- `/etc/bind/named.conf.options`：恢复原有 DNS 监听配置。
- `/usr/local/sbin/ppp-dns-rotate.py`：恢复原有 IPv6 轮换工具。
- `/usr/local/sbin/ppp-dns-addresses.sh`：恢复原有 IPv6 地址维护逻辑。
- `/etc/ppp/ppp-dibbler-sync.sh`：恢复扩展前的 PPP IPv6 同步脚本。

仅删除此次添加的 `wan` 地址 `30.0.0.30/32`、`30.0.0.40/32`；`30.0.0.10`、`30.0.0.20` 和四个 IPv6 DNS 地址保留。当前 IPv6 轮换状态不回写为旧快照，避免倒退期间累积的会话记录。IPv6 旧工具可兼容本次状态文件增加的字段。

## 备份位置和备用入口

本次扩展前的备份在容器中：

```text
/var/backups/ppp-dns-rotation/dualstack-20261118-230659/
```

该目录包含五个原始配置/脚本、`manifest.json`、`state-before.json` 和回退工具。若 `/usr/local/sbin/ppp-dns-dualstack-rollback` 不可用，可执行备份中的副本：

```bash
docker exec ubuntu22 /usr/bin/python3 \
  /var/backups/ppp-dns-rotation/dualstack-20261118-230659/rollback_dual_stack.py \
  --apply --backup /var/backups/ppp-dns-rotation/dualstack-20261118-230659
```

默认备份路径记录在 `/var/lib/dibbler/ppp-dns-dualstack-backup.path`。如果后来又进行了配置改动，回退前应先对照备份，确认要恢复的版本。

## 回退后核对

```bash
docker exec ubuntu22 grep -E '^(ms-dns|plugin)' /etc/ppp/pppoe-server-options
docker exec ubuntu22 named-checkconf
docker exec ubuntu22 tail -10 /var/log/ppp-dibbler-sync.log
```

预期 IPv4 配置显示 `ms-dns 30.0.0.10` 和 `ms-dns 30.0.0.20`，不再出现 `ppp-dns-ipcp.so`。样机重拨后的 IPCP DNS 应恢复这两个固定地址；IPv6 继续按原有两组轮换。

若要连先前的 IPv6 轮换也撤销，见 [README.md](README.md) 中的原始备份与完整回退说明。
