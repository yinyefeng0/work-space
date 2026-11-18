# 实机验证记录

日期：2026-11-18，时间按 Asia/Shanghai。目标：`192.168.250.20` 的 `ubuntu22` 容器。

配置已经部署，并在两台真实 PPPoE 样机上触发重拨验证。

| 样机 WAN MAC | 验证过程 | 抓包确认的 DNS |
| --- | --- | --- |
| `12:ff:00:cb:92:8b` | 初始组 → 第一次重拨 → 第二次重拨 | `2010::1,2010::3` → `2010::2,2010::4` → `2010::1,2010::3` |
| `00:0a:eb:13:15:39` | 初始组 → 一次重拨 | `2010::1,2010::3` → `2010::2,2010::4` |

抓包确认重拨后的 DHCPv6 Advertise 和 Reply 携带对应的两个 DNS，后续 Renew 的 Reply 保持相同组。第一台第二次重拨切回第一组时，第二台继续获得第二组，证明计数相互独立。验证结束时两条 PPP 链路均为 UP，Dibbler 和 RADVD 同步正常。

四个地址 `2010::1`、`2010::2`、`2010::3`、`2010::4` 分别通过 UDP 和 TCP 查询 `aftr.fortest6.com AAAA`，八次查询均返回 `2040::2`。新增地址复用原 BIND 的区域、转发和 RPZ 规则。

额外执行一次无接口变化的同步：轮换 JSON 完全一致，Dibbler PID 未改变。三个离线测试覆盖重复回调、不同客户端交错上线、客户端更换 PPP 接口、状态序列化恢复，以及已在线单地址组升级为双地址组。

## 原始证据

位于本地 `artifacts/final-validation/`：

- `ppp-dns-groups-live.pcap`：两台样机首次重拨。
- `ppp-dns-groups-return.pcap`：第一台再次重拨及另一台保持第二组的应答。
- `dhcpv6-replies.tsv`：报文序号、IPv6 源/目的地址、消息类型、DNS 列表；类型 2 为 Advertise，7 为 Reply。
- `rotation-history.jsonl`、`runtime-state.json`：会话轮换历史及最终状态。
- `dns-checks.txt`：四地址的 UDP/TCP 查询结果。
- `sync-health.txt`：最终接口状态及幂等同步检查。
- `server.conf`、`ppp-dibbler-sync.sh`：最终生成配置及同步脚本快照。

验证范围为服务端真实 PPP 重拨、DHCPv6 下发与 DNS 服务响应。未进入路由器管理界面检查其 UI 展示或手动 DNS 覆盖设置；以后新增设备依照相同通用会话识别规则自动登记。
