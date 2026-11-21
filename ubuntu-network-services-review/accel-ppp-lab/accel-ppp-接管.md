# accel-ppp 接管现网

2026-11-21 15:29（北京时间），`192.168.250.20` 上的 `accel-ppp-lab`（`72ab01f313fc`）以宿主机网络启动，Docker 健康状态为 `healthy`。原 rp-pppoe 容器（`32ff6f7699b3`）改名为 `accel-ppp-lab-legacy` 并停止。切换前在线的两台样机都已回连。15:32 观察到两条 IPv4/IPv6 PPP 会话，其中一条已获得 `2021::/56`。

镜像为 `accel-ppp-cutover:1.14.0-20261121`。它沿用 Ubuntu 22.04 基础镜像和现有 BIND9、AFTR、dnsmasq、Dibbler、radvd。PPPoE、PPP IPCP/IPv6CP、PPP 接口上的 DHCPv6 和 RA 由 accel-ppp 负责。Dibbler 和 radvd 服务物理 `wan`，dnsmasq 仍负责物理 `wan` 的 DHCPv4。PPTP 沿用原服务。

| 配置 | accel-ppp 接管后的设置 |
| --- | --- |
| PPPoE | `wan`，AC 名称 `tplink-B250-HD3`，沿用适用于本机 PPPoE 的 CHAP 规则 |
| PPP IPv4 | 网关 `31.0.0.20`，动态池 `31.0.0.30–31.0.0.93`，保留适用的静态对端地址 |
| PPP 链路 | MTU/MRU 1492，LCP 保活间隔 5 秒、失败 3 次，兼容纯 IPv6 PPP |
| DHCPv6 | IA_NA `2020::100–2020::200`，IA_PD `2021::/48` 分配 `/56`，T1/T2 15/24 秒，首选/有效期限 30/40 秒 |
| RA | 原 `2022::/64` 及按 PPP 接口编号变化的 SLAAC 前缀，MTU 1480、M/O 标志、10–15 秒通告间隔、45 秒路由器有效期 |
| DS-Lite | Option 64 `aftr.fortest6.com`，DNS 解析为 `2040::2`，沿用现有 ISC AFTR 与 `30.0.0.50` NAT 池 |

认证通过后按样机 MAC 从原有轮换记录预留一组 DNS。IPCP 和 DHCPv6 读取同一组，一次拨号只推进一次，续租保持当前组。PPP 上既往 Dibbler 租约由客户端重拨后重新取得。物理 WAN 的租约和 DUID 沿用现有数据库。accel-ppp 自己维护 PPP 的 DHCPv6 标识和分配状态。

切换前在独立虚拟链路验证了 CHAP、双栈 DNS A→B→A、纯 IPv6 PPP、DHCPv6 续租、AFTR-Name、RA MTU 及下线后路由回收。现网验证包括样机回连、两组 DNS 的监听和本地 AFTR 域名解析。样机端的 DS-Lite 外网转发、MSS 和分片仍需按原用例验收。

## 运维

在宿主机执行：

```sh
ipv6 all status
ipv6 clients
docker exec accel-ppp-lab accel-cmd show sessions
docker logs --tail 80 accel-ppp-lab
```

部署文件位于宿主机 `/opt/accel-ppp-production-20261121`。镜像包 `accel-ppp-cutover-20261121.tar.gz` 约 67.4 MB，可用 `docker load -i` 导入。配置包 `accel-network-config-20261121.tar.gz` 约 1.8 MB，含控制工具及导出时的 DNS 轮换记录。两个归档均通过 `SHA256SUMS` 校验。配置包含 PPP 凭据和 BIND9 密钥，归档权限为 `600`。

在该目录运行 `./production-rollout.sh rollback` 可以恢复原 rp-pppoe 容器。服务端切换和回退都会让在线样机重新拨号。
