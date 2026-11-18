# DS-Lite 分片、乱序与重组测试工具

用于路由器 DS-Lite（B4）功能测试，包含可控发包、离线 PCAP 生成、UDP 接收校验和测试记录模板。创建日期：2026-11-16。

**当前状态：工具本地验证记录见 [VALIDATION.md](VALIDATION.md)；尚未连接真实路由器或 AFTR 执行业务测试。**

## 1. 先分清测哪一层

| 对象 | 发包方法 | 重组位置与判定 |
| --- | --- | --- |
| 内层 IPv4 分片 | LAN 主机发送已分片的 IPv4/UDP，控制片的顺序 | IPv4 最终目的主机通常负责重组；验证整条链路能承载分片，不将服务器重组等同于 B4 重组 |
| 外层 IPv6 分片，上行 | LAN 发完整 IPv4，封装后超过 IPv6 路径 MTU | B4 外层分片，AFTR 重组；需 WAN 抓包确认 |
| 外层 IPv6 分片，下行 | 可控 AFTR 发外层 IPv6 分片，控制片的顺序 | **B4 先重组 IPv6，再解封装并向 LAN 转发 IPv4；这是路由器重组能力的重点** |

仅因 DS-Lite 的 40 字节 IPv6 封装开销超长时，RFC 6333 及其已验证勘误要求外层 IPv6 分片，不应为了容纳封装而先切碎内层 IPv4。此规则同样覆盖内层 DF=1；不要直接套用普通 IPv4 转发的 DF 判定。

```text
LAN Linux PC ── 路由器/B4 ── IPv6接入网 ── 可控AFTR ── IPv4 Linux服务器
        A点抓包          B点抓包                       C点抓包
```

A 点记录原始报文与顺序，B 点记录真实线上的 IPv6 隧道报文，C 点结合应用日志判断交付结果。上行失败应比较三个点定位，AFTR 也可能影响分片转发。

## 2. 文件与安装

| 文件 | 用途 |
| --- | --- |
| `dslite_test.py` | `send4`、`send6`、`replay`、`replay6`、`receive` 五个子命令 |
| `requirements.txt` | 固定 Scapy 2.6.1，支持 Python 3.7 及以上 |
| `tests/test_offline.py` | 离线分片、重组、校验和及本机 UDP 校验测试 |
| [测试用例.md](测试用例.md) | 测试矩阵、判定和取证要求 |
| [测试记录模板.csv](测试记录模板.csv) | 每次测试的执行记录 |
| `artifacts/` | 每次运行的 PCAP、JSON 清单和接收日志，已加入 Git 忽略 |

建议在 Linux 测试机上实际发包，Windows 可生成和检查 PCAP；Windows 实际二层发包需要安装 Npcap 并以管理员权限运行。Linux 实际发包需要 root 或相应网络权限。`send4/send6 --send` 和 `replay` 发送普通Ethernet帧。Ubuntu上AFTR与PPPoE服务一体时，新增的 `replay6 --iface pppX --send` 可将生成的IPv6分片送入PPP接口，由内核负责PPP/PPPoE封装；不需要填写MAC或Session ID。`replay6`要求Linux、真实PPP接口和有效拨号会话，不能用于Windows或物理以太网口；步骤见[下行操作指南](外层IPv6下行操作指南.md)。

```bash
cd dslite-fragment-test
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python dslite_test.py --help
```

Windows 安装和运行：

```powershell
cd dslite-fragment-test
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe dslite_test.py --help
```

以下示例中的 `192.168.1.100` 为 LAN PC、`198.51.100.10` 为实验 IPv4 服务器；后者是文档地址，**执行前必须替换为实际可达地址**。`eth0`、网关 MAC 和路径也应替换。

## 3. 内层 IPv4：最快运行流程

先在 IPv4 服务器启动接收，放通 UDP 50000：

```bash
.venv/bin/python dslite_test.py receive --port 50000 --log artifacts/server.jsonl
```

在 LAN PC 先生成逆序分片，**不加 `--send` 只生成文件，不发送网络报文**：

```bash
.venv/bin/python dslite_test.py send4 --src 192.168.1.100 --dst 198.51.100.10 --case reverse --output artifacts/v4-reverse-01
```

生成 `v4-reverse-01.pcap` 和 `v4-reverse-01.json`，控制台显示预期长度和 SHA256。PCAP 中的默认 MAC 仅用于离线查看；要实际发送，使用新输出前缀并指定真实接口和下一跳 MAC：

```bash
sudo .venv/bin/python dslite_test.py send4 --src 192.168.1.100 --dst 198.51.100.10 --case reverse --output artifacts/v4-reverse-02 --send --iface eth0 --dst-mac 00:11:22:33:44:55
```

`--dst-mac` 在此是路由器 LAN 口 MAC，不是远端服务器 MAC。默认 UDP 源端口 40000、目的端口 50000，3000 字节应用数据切成三片，IPv4 偏移字段为 0/150/300（8 字节单位），每次生成新的 IP ID 和带随机标记的数据，避免误认上次收到的报文。

| `--case` | 三片时的顺序（片号从 1 开始） | 预期 |
| --- | --- | --- |
| `normal` | 1→2→3 | 一个完整 UDP 数据报，长度和哈希一致 |
| `reverse` | 3→2→1 | 同上 |
| `first-last` | 2→3→1 | 在重组超时前补齐应成功 |
| `missing` | 1→3 | 不交付该 UDP 数据报；要求至少三片 |
| `duplicate` | 1→1→2→3 | 内层 IPv4 的重复片兼容性观察；外层 IPv6 注意重叠片规则，见测试用例 |

可用 `--interval 0.05` 控制片间隔，`--delay-last 2` 在**实际发送序列的最后一片**前额外等待 2 秒。`first-last --delay-last 2` 就是首片晚到。记录实现的超时值，按超时前/后分别测试，不把任意等待秒数当成产品门限。

每个输出前缀只使用一次，以保留取证文件。JSON 中的 `fragments` 是全部原始片的信息，`send_order_zero_based` 是实际计划发送的片序号，`scheduled_seconds` 是计划时刻；PCAP 时间戳也按计划填写，**它们不能代替真实网卡抓包**。`execution=sent` 仅表示本机发包调用完成，不证明对端收到。

自动比对：先离线生成 PCAP 和清单，将 `.json` 复制到服务器，启动接收，再用 `replay` 发送刚才的同一组数据。不要重新运行 `send4`，因为每次生成的新数据哈希不同。

```bash
# 服务器
.venv/bin/python dslite_test.py receive --port 50000 --expect /path/to/sender.json --count 1 --timeout 30

# LAN PC，发送之前生成的v4-reverse-01，自动换成真实源MAC和下一跳MAC
sudo .venv/bin/python dslite_test.py replay --manifest artifacts/v4-reverse-01.json --iface eth0 --dst-mac 00:11:22:33:44:55 --send
```

PCAP 与同名 JSON 必须放在一起；回放先校验 PCAP 的 SHA256，保留原始文件，并另写一次执行日志。回放默认也是只检查，加 `--send` 才实际发送。

`receive --expect` 校验长度和 SHA256；完整数据不匹配返回 1，等待超时返回 2。缺片清单的 `expect_delivery=false`，若反而收到数据也返回1。缺片用例的超时只是观察结果，仍需确认输入确实缺片并检查设备恢复；不要直接把返回码 2 当成通过。

## 4. 上行封装 MTU 边界

假设 LAN MTU=1500、B4 到 AFTR 的实际 IPv6 路径 MTU=1500，且无额外 IPv6 扩展头。UDP 的 IPv4 总长为 `20 + 8 + payload-size`。

```bash
# UDP载荷1432 -> IPv4总长1460 -> IPv6封装后1500
sudo .venv/bin/python dslite_test.py send4 --src 192.168.1.100 --dst 198.51.100.10 --whole --df --payload-size 1432 --output artifacts/mtu1460 --send --iface eth0 --dst-mac 00:11:22:33:44:55

# UDP载荷1433 -> IPv4总长1461 -> IPv6封装后1501
sudo .venv/bin/python dslite_test.py send4 --src 192.168.1.100 --dst 198.51.100.10 --whole --df --payload-size 1433 --output artifacts/mtu1461 --send --iface eth0 --dst-mac 00:11:22:33:44:55

# UDP载荷1472 -> IPv4总长1500 -> IPv6封装后1540
sudo .venv/bin/python dslite_test.py send4 --src 192.168.1.100 --dst 198.51.100.10 --whole --df --payload-size 1472 --output artifacts/mtu1500 --send --iface eth0 --dst-mac 00:11:22:33:44:55
```

去掉 `--df` 重跑另一组。确认 A 点是完整 IPv4，B 点超长时为 IPv6 外层分片，C 点数据正确。如果实际路径 MTU=1492，边界改成 IPv4 1452/1453 字节，UDP 载荷 1424/1425 字节。不要混用以太网帧长和 IP 层长度。

## 5. 下行外层 IPv6 重组：使用真实会话模板

独立 IPv4 Server 与独立 AFTR 的操作，先看[外层IPv6下行操作指南](外层IPv6下行操作指南.md)：包括两端命令、1472字节回复、日志哈希对比，以及PPPoE环境的回放限制。

`send6` 保留模板的内层 IPv4/UDP 和原始数据，只改变外层分片与发片顺序。需要可控 AFTR 或实验 AFTR 仿真环境；仅有运营商现网无法完整覆盖此项。

1. IPv4 服务器启动以下命令，将收到的小包回复为1200字节数据。LAN PC 从固定端口40000发送小包建立映射，并保持接收进程运行：

   ```bash
   # IPv4服务器
   .venv/bin/python dslite_test.py receive --port 50000 --echo --reply-size 1200 --log artifacts/server.jsonl

   # LAN PC
   .venv/bin/python dslite_test.py receive --bind 192.168.1.100 --port 40000 --peer 198.51.100.10 --peer-port 50000 --log artifacts/lan.jsonl
   ```

2. 在 AFTR IPv6 出口抓取上述1200字节回复对应的、发往该 B4 的未分片 `IPv6(nh=4)/IPv4/UDP` 报文，完整保存为 `downlink.pcap`。模板的 IPv6 总长为1268字节，使用 `--fragment-size 400` 可生成四片，便于测试缺中间片。路径MTU至少应容纳该模板，否则需选择更小的业务回复并相应缩小片长。
3. 使用 Wireshark Frame Number 减1作为 `--packet-index`；该参数按整个文件从0计数，不按显示过滤后的列表计数。工具只接受完整、无已有分片的 IPv6/IPv4/UDP 模板；PPPoE/VLAN 外层可从捕获解析，但发送时不会自动保留这些二层封装。
4. 在 AFTR 实验发包机生成离线文件，检查方向、内层五元组和清单，再回放同一组数据：

   ```bash
   .venv/bin/python dslite_test.py send6 --template-pcap downlink.pcap --packet-index 0 --fragment-size 400 --case reverse --output artifacts/v6-reverse-01

   sudo .venv/bin/python dslite_test.py replay --manifest artifacts/v6-reverse-01.json --iface eth0 --dst-mac 00:11:22:33:44:66 --send
   ```

5. 此处 `--dst-mac` 是通向 B4 的以太网下一跳 MAC，若直连就是 B4 WAN MAC。保持模板业务会话有效，发送后检查 WAN 的乱序分片、LAN 输出及接收哈希。

当使用小包模板时，工具可能因片数不足拒绝 `missing`；这不是设备失败。先选更大的业务回复模板。不要通过任意伪造内层目的地址绕过正常会话；AFTR 地址、B4 地址、路由、防火墙和会话状态都应与真实业务一致。模板在之前已交付过，统计本次交付次数时须以运行时间窗口和抓包区分，并在回放前清空/切换接收日志。

## 6. 抓包与判定

Wireshark **显示过滤器**：

```text
ip.flags.mf == 1 || ip.frag_offset > 0
ipv6.fraghdr
```

tcpdump 示例（按测试机实际接口和 AFTR 地址修改）：

```bash
# LAN/C点不要只按UDP端口捕获，非首片没有UDP头
sudo tcpdump -i eth0 -s 0 -w lan.pcap 'ip and host 198.51.100.10'
# WAN覆盖分片和后续扩展头，避免只捕获 ip6 proto 4
sudo tcpdump -i eth0 -s 0 -w wan.pcap 'ip6 and host 2001:db8::1'
```

如果 WAN 为 PPPoE/VLAN，抓包接口与过滤条件需按实际封装调整；不能套用以上 Ethernet 例子。硬件卸载/GRO/GSO 可能改变设备本机抓包视图，优先镜像/TAP确认线上报文；必要时按实验环境记录并调整卸载设置。Wireshark 的 Reassembled 只代表分析器重组，应用日志的长度/SHA256才是最终数据证据。

## 7. 本地检查与限制

接收程序可按 `Ctrl+C` 停止。2026-11-17已修复Windows上无限等待UDP时中断响应延迟的问题：接收套接字每0.2秒返回检查一次，`--timeout 0`仍持续等待；指定 `--timeout N` 时按真实空闲时间退出。单次测试可加 `--count 1 --timeout 30`，收到一个数据报即退出，空闲30秒则返回2。

若旧版本已阻塞，打开另一个PowerShell，用 `Get-NetUDPEndpoint -LocalAddress 192.168.1.2 -LocalPort 40000 | Select-Object LocalAddress,LocalPort,OwningProcess` 查找该监听进程，再用 `Stop-Process -Id <查到的PID>` 停止。Server端则按实际绑定地址和50000端口查询。替换脚本后需要重新启动进程，若使用复制到另一目录的副本，也要同步更新该副本。

```bash
.venv/bin/python -m unittest discover -s tests -v
```

工具用于低速功能验证，不提供线速性能结论、AFTR部署或拨号配置。延迟发送受操作系统调度影响；测精确时延需以真实抓包为准。当前无自动并发交错发包，交错用例需外部测试仪或扩展脚本。异常片测试需单独设计，不将 IPv4 和 IPv6 的重复/重叠处理混为一个判据。

## 8. 依据

- [RFC 6333 §5.3/§6.3](https://www.rfc-editor.org/rfc/rfc6333.html#section-5.3)：DS-Lite 外层分片与重组。
- [RFC 6333 已验证勘误](https://www.rfc-editor.org/errata/rfc6333)：DF和封装顺序澄清。
- [RFC 791](https://www.rfc-editor.org/rfc/rfc791)：IPv4 分片与重组。
- [RFC 8200 §4.5](https://datatracker.ietf.org/doc/html/rfc8200#section-4.5)：IPv6 分片、超时与重叠片处理。
- [Scapy IPv4 API](https://scapy.readthedocs.io/en/latest/api/scapy.layers.inet.html#scapy.layers.inet.fragment)、[IPv6 API](https://scapy.readthedocs.io/en/latest/api/scapy.layers.inet6.html#scapy.layers.inet6.fragment6)。
- [Scapy 2.6.1 / Python兼容性](https://pypi.org/project/scapy/2.6.1/)。
