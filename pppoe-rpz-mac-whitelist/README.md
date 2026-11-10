# rp-pppoe + BIND：按 MAC 自动放行 DNS

适用：样机通过 PPPoE 接入 Ubuntu，rp-pppoe/pppd 与 BIND 在同一个网络命名空间内运行；样机直接向该 BIND 发起 IPv4 DNS 请求。你维护 MAC 白名单，脚本根据 PPP 会话自动维护 IPv4 `rpz-client-ip` 放行记录，不需要固定拨号 IP。

```text
MAC 白名单 → pppd 上线钩子 → 拨号 IPv4 → 独立 RPZ 的 PASSTHRU
                         pppd 下线钩子 → 删除本会话的放行记录
```

本目录是部署参考，尚未连接或更改你的 Ubuntu。原有 `bind-rpz-whitelist` 目录及其静态 RPZ 脚本未修改。本方案使用独立动态区域 `rpz-mac.local`，不会编辑原来的拦截区域。

## 1. 安装文件并先检查会话信息

把本目录复制到 Ubuntu，进入该目录后执行：

```bash
sudo apt-get install python3 bind9-utils dnsutils
sudo install -o root -g root -m 0755 rpz_mac.py /usr/local/sbin/pppoe-rpz-mac.py
sudo install -o root -g root -m 0644 mac-whitelist.txt /etc/ppp/dns-mac-whitelist
```

编辑 `/etc/ppp/dns-mac-whitelist`，每行一个样机 PPPoE WAN MAC，例如：

```text
AA:BB:CC:DD:FF:EE
# 另一台样机
# 00:11:22:33:44:55
```

先创建临时诊断钩子 `/etc/ppp/ip-up.d/00-rpz-probe`，内容：

```sh
#!/bin/sh
exec /usr/bin/python3 /usr/local/sbin/pppoe-rpz-mac.py probe
```

```bash
sudo chmod 0755 /etc/ppp/ip-up.d/00-rpz-probe
```

让一台样机重新拨号，查看：

```bash
sudo journalctl -t pppoe-rpz -n 30 --no-pager
```

预期能看到 `REMOTENUMBER` 为样机 MAC，`PPP_REMOTE` 或 `IPREMOTE` 为拨号 IPv4，`PPPD_PID` 有值。Ubuntu 的默认 `/etc/ppp/ip-up` 通过 run-parts 调用 ip-up.d；若你自定义了 ip-up、ip-up.local、ip-up-script，须确认相应目录仍会执行，ip-down 也一样。钩子文件名不要增加 `.sh` 后缀，以免被 run-parts 跳过。

**如果 REMOTENUMBER 为空，先不要启用自动放行。** 不同 rp-pppoe 版本可能没有传入 `remotenumber`；需升级或让服务端在启动每个 pppd 时传入该会话的真实 MAC。不要给全局选项写死一个 MAC，不要把 `arp -n` 的结果当作 PPP 对端 MAC。脚本在缺少 MAC 时不会授予放行。

确认后删除这个临时诊断钩子：

```bash
sudo rm /etc/ppp/ip-up.d/00-rpz-probe
```

## 2. 配置独立的动态 RPZ

生成专用更新密钥（首次部署执行；不要覆盖已有同名密钥）：

```bash
sudo sh -c 'umask 027; tsig-keygen -a hmac-sha256 pppoe-rpz > /etc/bind/pppoe-rpz.key'
sudo chown root:bind /etc/bind/pppoe-rpz.key
sudo chmod 0640 /etc/bind/pppoe-rpz.key
sudo install -d -o bind -g bind -m 0750 /var/lib/bind/pppoe-rpz
sudo install -o bind -g bind -m 0640 db.rpz-mac /var/lib/bind/pppoe-rpz/db.rpz-mac
```

在 `/etc/bind/named.conf.local` 增加：

```conf
include "/etc/bind/pppoe-rpz.key";

zone "rpz-mac.local" {
    type master;
    file "/var/lib/bind/pppoe-rpz/db.rpz-mac";
    allow-query { localhost; };
    allow-transfer { none; };
    update-policy {
        grant pppoe-rpz zonesub CNAME TXT;
    };
};
```

在**已有** options 块内合并 response-policy，把放行区放在所有拦截区之前。不要增加第二个 options 或 response-policy：

```conf
response-policy {
    zone "rpz-mac.local";
    zone "rpz.local";  // 替换为你实际已有的拦截区域，保留原有其他区域与选项
};
```

不要对放行区域配置 `policy nxdomain` 等覆盖动作。若已使用 BIND views，需要把区域和策略放在服务样机的对应 view，并确保 localhost 的更新进入该 view；本示例按无 views 配置编写。

```bash
sudo named-checkzone rpz-mac.local /var/lib/bind/pppoe-rpz/db.rpz-mac
sudo named-checkconf
sudo rndc reconfig
```

脚本更新 `127.0.0.1:53`，BIND 必须监听这个地址。样机的拨号地址段仍需符合原来的 allow-query、allow-recursion 和防火墙访问规则。RPZ PASSTHRU 不会覆盖这些访问控制。

若 pppd 使用 `ms-dns` 下发 DNS，地址应为样机可达的 Ubuntu/BIND 地址，不能向样机下发 `127.0.0.1`。若客户端经过另一个 DNS 代理才到 BIND，此方案无法按原拨号 IP 区分。

## 3. 启用上线和下线钩子

```bash
sudo install -o root -g root -m 0755 hook-up /etc/ppp/ip-up.d/90-rpz-mac
sudo install -o root -g root -m 0755 hook-down /etc/ppp/ip-down.d/90-rpz-mac
```

所有样机下一次拨号时会执行更新。已在线的会话不会因为安装钩子而自动补登记；修改 MAC 白名单后，也需要对应样机重新拨号。

工作机制：

- 白名单 MAC 上线：删除该 IP 遗留的旧规则，添加新 PASSTHRU 和会话 TXT 标识。
- 非白名单或无法识别 MAC 的会话上线：删除该 IP 的旧 PASSTHRU，只记录当前会话标识。
- 会话下线：用 TXT 值作为 DNS UPDATE prerequisite；只有标识属于本会话时才删除。旧会话的延迟下线不会删除已由新会话接管的规则。
- 一次事件在一条 DNS UPDATE 中原子提交，不直接改动态 zone 文件，不逐次重启 BIND。
- 标识包含 Linux boot ID、pppd PID 和接口名。不同 MAC/接口的规则独立。

例如分配 `10.67.15.10` 时，动态区域中会出现：

```dns
32.10.15.67.10.rpz-client-ip.rpz-mac.local. 60 IN CNAME rpz-passthru.
```

## 4. 验证

在 Ubuntu 查看日志、动态规则，示例 IP 换成实际拨号地址：

```bash
sudo journalctl -t pppoe-rpz -n 50 --no-pager
dig @127.0.0.1 32.10.15.67.10.rpz-client-ip.rpz-mac.local CNAME +short
```

白名单样机在线时，第二条应返回 `rpz-passthru.`，断线后应不再返回此记录。

使用你已配置的一个拦截域名，在**样机上**向 Ubuntu/BIND 发出查询，对比白名单与非白名单样机。不要在 Ubuntu 本地执行普通 dig 来代替客户端验证，因为它的查询源地址不是样机拨号地址。查询 A 和 AAAA 都应检查；最终是否有记录取决于域名真实数据。

再验证：白名单样机断线重拨到新 IP；普通样机获得旧 IP；两台样机同时在线；日志中无更新失败。

## 5. 异常情况与边界

- 这里匹配 IPv4 查询源地址；通过 IPv4 发出的 AAAA 查询也会放行。**通过 IPv6 发出的 DNS 请求尚未覆盖**，不能用这个 IPv4 上线钩子推断全部 IPv6 源地址/委派前缀。IPv6 需要另行关联该 PPP 会话实际使用的地址或前缀，或者按会话接口分流到无 RPZ 的 DNS 服务。
- 若 MAC 是路由器 WAN MAC，路由器代理或 NAT 后从同一拨号 IPv4 发出的下游查询也会一起放行。
- pppd 钩子在上线后运行，规则生效前的初始查询可能仍被拦截；更新失败不阻止 PPP 拨号。若要求绝不出现此时间窗，需要额外的会话就绪/流量控制，不能把本示例当作拨号准入控制。
- 非正常断电、强杀 pppd、钩子被跳过、BIND 不可用均可能留下动态规则。普通上线会先清理同 IP 的旧放行，但本示例**没有后台会话巡检或失败重试**，不能保证故障期间没有遗留放行。请监控日志；异常恢复时先核对当前会话并清理遗留项，再开放拨号流量。
- zone 中的 `60` 是 DNS TTL，**不是放行规则的自动过期时间**。重启 BIND 后动态规则和 `.jnl` 仍会保留。不要直接覆盖动态区文件；不能用旧的静态 RPZ 编辑脚本维护本动态区域。

确认某个拨号 IP 已无需要保留的会话后，可手动清理该 IP（示例为 `10.67.15.10`；不要清理仍在线的新会话）：

```bash
sudo nsupdate -v -t 5 -k /etc/bind/pppoe-rpz.key <<'EOF'
server 127.0.0.1
zone rpz-mac.local.
update delete 32.10.15.67.10.rpz-client-ip.rpz-mac.local. CNAME
update delete _session.10.67.15.10.rpz-mac.local. TXT
send
EOF
```

如果 Ubuntu 实际是 Docker 容器：上面文件应在运行相应进程的环境内，`127.0.0.1` 必须能连接 BIND，密钥路径也必须可见。同一宿主机上的不同容器不等于同一网络命名空间；分容器部署需要明确 DNS 更新目标和密钥挂载。本示例不会自动调用 docker exec。

## 6. 单元验证与来源

```bash
python3 -m unittest -v test_rpz_mac.py
```

测试使用模拟 DNS UPDATE，检查地址编码、白名单匹配、会话条件删除、重用 IP 清理和错误处理；不代替 Ubuntu 上的 PPP/BIND 集成验证。

- [pppd 官方文档：脚本、REMOTENUMBER、IPREMOTE、IFNAME](https://ppp.samba.org/pppd.html)
- [BIND RPZ：CLIENT-IP、PASSTHRU 与区域优先级](https://bind9.readthedocs.io/en/stable/reference.html#response-policy-zone-rpz-rewriting)
- [BIND nsupdate：动态更新和 prerequisite](https://bind9.readthedocs.io/en/stable/manpages.html#nsupdate-dynamic-dns-update-utility)
- [Debian ppp 的 ip-up：环境变量和 run-parts](https://sources.debian.org/src/ppp/2.4.9-1%2B1.1/debian/extra/ip-up)
