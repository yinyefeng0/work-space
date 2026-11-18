# MTU边界、分片交付与错误反馈恢复操作步骤

日期：2026-11-17（Asia/Shanghai）。本轮用户确认：样机MTU1480，LAN PC MTU1500，样机使用PPPoE DS-Lite拨号。沿用实验地址：LAN PC `192.168.1.2`，IPv4 Server `30.0.0.100`，Ubuntu AFTR与PPPoE服务一体。

最新补充：用户在AFTR配置中确认`defmtu 1420`，截图同时显示`defmss on`、`deftoobig off`；1411字节UDP回复已观察到外层IPv6分片。以下当前下行用例改按AFTR的1420预算计算；上行仍按样机PPPoE WAN IP MTU1480单独检查。如配置存在每隧道覆盖、更小路径MTU或尚未加载，需以运行配置和抓包确认。

`defmtu`后面是数值，不能写`defmtu on`。后续若将AFTR改为1492，以使样机1480成为配置上的较小值，必须同时确认PPP接口、协商MTU/MRU及路径承载条件，并重新计算下行边界；详见第1节。本文未修改远端配置。

当前状态：以下是操作方案；没有在本次文档编写中向样机发包，也没有确认以下用例通过。此前已确认的1372 MSS钳制是独立测试结果。

## 1. 测试范围及长度

```text
LAN PC MTU1500 → 样机/B4 → PPPoE IPv6 → AFTR → IPv4 Server
                 WAN MTU1480
```

无额外IPv6扩展头、内层IPv4无选项时：

```text
外层IPv6无分片总长 = 内层IPv4总长 + 40
上行内层IPv4无外层分片边界 = 1480 − 40 = 1440
当前下行内层IPv4无外层分片边界 = 1420 − 40 = 1380
IPv4/UDP总长 = UDP数据长度 + 20 + 8
IPv4/ICMP Echo总长 = ping数据长度 + 20 + 8
```

上行按1480预算：

| 测试点 | UDP数据或ping数据长度 | 内层IPv4总长 | 分片前外层IPv6总长 |
| --- | ---: | ---: | ---: |
| 小包对照 | 1200 | 1228 | 1268 |
| 边界内 | 1411 | 1439 | 1479 |
| 边界处 | 1412 | 1440 | 1480 |
| 超限1字节 | 1413 | 1441 | 1481 |
| 完整1500内层IPv4 | 1472 | 1500 | 1540 |

1481和1540是分片前逻辑长度，不要求WAN线上出现完整的超MTU帧。若仅因DS-Lite增加40字节导致超限，预期是外层IPv6分片、隧道对端重组并交付，不能机械地要求丢包并向LAN返回ICMP。分片后的每片IPv6总长须包含40字节基本头及8字节分片头，并不超过当时有效MTU。

当前下行AFTR `defmtu 1420`预算：

| 测试点 | UDP数据长度 | 内层IPv4总长 | 分片前外层IPv6总长 |
| --- | ---: | ---: | ---: |
| 边界内 | 1351 | 1379 | 1419 |
| 边界处 | 1352 | 1380 | 1420 |
| 超限1字节 | 1353 | 1381 | 1421 |
| 已截图观察的回复 | 1411 | 1439 | 1479 |

1411字节回复截图：第一片承载1368、第二片71字节，共1439；每片增加40字节IPv6头及8字节分片头，实际IPv6总长分别1416、119。这与1420预算及非末片数据8字节对齐吻合。仅有WAN分片截图尚不能证明LAN应用完整交付，仍需哈希一致。

### 让样机1480成为配置上的最小值

可考虑AFTR配置`defmtu 1492`，保留`defmss on`、`deftoobig off`；这是待执行方案，不是当前已生效状态。不能写`defmtu on`，也不能只改文件而不确认运行配置已加载。

- LAN PC：1500；样机WAN：1480；AFTR默认隧道IPv6 MTU：1492。
- 核对AFTR实际PPP接口、承载链路、路由及已学习PMTU；每隧道覆盖规则也不能仍为1420。
- 如PPP协商使AFTR实际输出MTU成为1480，则更大的`defmtu`不会绕过PPP限制。MTU是发送上限，MRU是接收能力，不能只看样机发送MTU推断下行接收上限。
- 修改后按现有部署方式加载；如需重启AFTR/重建隧道，应安排新的测试轮次，保留修改前证据，不能用重启后的成功充当原TCP连接自动恢复。
- 只有确认实际下行有效边界为1492时，下行UDP数据边界改为1424（1492−40−20−8），测试1423/1424/1425；若实际为1480则用1411/1412/1413。
- 上行检查B4在1479/1480/1481处的处理。下行入口为AFTR，仍由AFTR按其发送约束分片；不要期待B4在接收WAN包时替AFTR完成入口分片。

## 2. 准备与抓包

1. LAN PC维持IPv4 MTU1500。管理员PowerShell执行 `netsh interface ipv4 show subinterfaces` 核对；如果前一轮改过MTU，恢复原值。不要通过把PC改成1440来代替本测试。
2. 两端使用最新版 `dslite-fragment-test` 目录及已安装Scapy的Python。以下命令均在该目录中执行；Windows可将`python`替换为`.\.venv\Scripts\python.exe`。
3. 放通Server UDP50000、LAN PC UDP40000；如果运行ping，再确认ICMP Echo正常。
4. Server、样机WAN镜像口、LAN PC同时抓包。WAN先完整捕获PPPoE/VLAN，不使用只匹配内层UDP端口的捕获过滤器。
5. 每轮使用不同的日志名和PCAP名，以方向、大小、运行编号关联证据。

Wireshark显示过滤器：

```text
# 业务视图（非首片可能不匹配UDP端口，因此不是完整分片取证过滤器）
ip.addr == 30.0.0.100 && udp.port == 50000

# WAN外层IPv6分片
ipv6.fraghdr

# ICMPv6 Packet Too Big
icmpv6.type == 2

# IPv4需要分片错误
icmp.type == 3 && icmp.code == 4
```

普通无分片IPv6包可按`40 + ipv6.plen`计算总长。不要使用Ethernet Frame Length与1480直接比较。硬件卸载可能影响本机抓包视图，优先以镜像/TAP确认线上报文。

## 3. 用例A：下行外层IPv6分片与B4重组（当前拓扑直接执行）

### A1. Server启动1351字节回复

Server终端：

```bash
python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1351 --count 1 --timeout 60 --log artifacts/server-mtu1351-01.jsonl
```

### A2. LAN PC触发并接收

Server开始监听后，在60秒内运行：

```powershell
python dslite_test.py receive --bind 192.168.1.2 --port 40000 --peer 30.0.0.100 --peer-port 50000 --count 1 --timeout 30 --log artifacts/lan-mtu1351-01.jsonl
```

LAN先发小包建立正常映射；Server按实际观察到的源地址和端口返回1351字节。正常完成后，两端因`--count 1`退出，无需额外终止。超时、错误、没有输出均需结合抓包定位，不能把等待超时当通过。

### A3. 比较日志

Server的`reply_length`、`reply_bytes_sent`应均为1351；LAN的`length`应为1351；Server的`reply_sha256`应等于LAN的`sha256`。

注意：Server普通的`length/sha256`对应收到的建会话小包，不能拿它与LAN下行数据比较。Server发送日志只证明数据交给本机协议栈，不代替Server出口抓包。

### A4. 重复边界及超限用例

每次先重新启动Server，再启动LAN命令；修改Server的`--reply-size`及两端日志名。LAN无需指定接收长度。

| reply-size | 当前AFTR按1420预算时的预期 |
| ---: | --- |
| 1351 | 外层1419，无需外层分片；长度及哈希一致 |
| 1352 | 外层1420，无需外层分片；长度及哈希一致 |
| 1353 | 分片前1421，应观察外层IPv6分片、B4重组；长度及哈希一致 |
| 1411 | 分片前1479，应观察外层IPv6分片、B4重组；截图已观察到分片，交付待核对 |
| 1472 | 分片前1540，应观察外层IPv6分片、B4重组；长度及哈希一致 |

可先用`--reply-size 1200`做小包对照。每组建议执行3次；使用新的编号和日志文件名。

需要同时确认：

- Server出口是对应总长的完整IPv4报文，没有先发生内层IPv4分片。
- WAN分片方向AFTR→B4，源/目的IPv6地址正确，同组Fragment ID一致，片覆盖完整。
- 每片不超过实际外层MTU；不把Wireshark重组视图误当成真实超长线上帧。
- B4 LAN输出完整IPv4/UDP，应用长度与SHA256一致。

### A5. 与边界预期不一致时

当前已找到AFTR配置`defmtu 1420`，足以解释1411回复分片。若1352也分片、1353反而不分片，需核对实际加载配置、每隧道覆盖、PPP输出MTU及路径PMTU。将来如改成1492或1480，按第1节重新计算下行预期，不继续使用1420矩阵。

AFTR可只读检查，地址换成当前拨号会话值：

```bash
ip -6 route get <B4当前WAN-IPv6> from <AFTR当前IPv6>
ip -d link show dev <上述路由实际使用的ppp接口>
```

尖括号内容是占位符，必须替换后执行。若涉及namespace，在拥有AFTR和PPP接口的namespace内检查。若存在更小中间PMTU，分片也可能更早出现。

不要把样机的发送MTU直接当成AFTR的发送MTU。AFTR程序自己的隧道预算也可能低于PPP接口MTU。普通UDP在部分系统上还可能因本机PMTU缓存拒绝发送，需结合错误及Server出口抓包判断。

## 4. 用例B：上行边界及DF=1（当前拓扑直接执行）

前提：小ping正常，PC MTU1500，Server及路径允许ICMP Echo。LAN PC运行：

```powershell
ping.exe -4 -f -l 1411 -n 3 30.0.0.100
ping.exe -4 -f -l 1412 -n 3 30.0.0.100
ping.exe -4 -f -l 1413 -n 3 30.0.0.100
ping.exe -4 -f -l 1472 -n 3 30.0.0.100
```

`-l`是ICMP数据长度，`-f`设置内层IPv4 DF。观察上行方向：

- LAN输入为完整IPv4，DF=1，MF=0，Offset=0。
- 有效边界1480时，1411/1412对应无分片外层1479/1480。
- 1413/1472对应分片前1481/1540，B4应做外层IPv6分片，AFTR重组，Server收到Echo请求并回复。
- 因为原始内层IPv4没有超过1500，不能仅因DS-Lite封装开销就以DF=1为由丢弃。

如需覆盖DF=0，去掉`-f`重跑，并抓包确认真实DF值。上下行包需要分别识别，不能因为只看到Echo Reply方向的分片就判上行B4分片通过。

若ping显示本机“需要分片”，且LAN抓包没有发出目标Echo请求，可能是本机MTU/已学习PMTU阻止发送；这不能算收到网络ICMP的证据。检查本机及目标路径缓存，或使用现有`send4 --whole --df`的二层发包方法绕过本机IP输出路径，保留生成清单和真实抓包。仅ping超时也不能直接认定样机MTU处理失败，先定位请求/回复在哪一段缺失。

本用例的预期是完整交付，不是要求产生IPv4 Type3/Code4。

## 5. 用例C：真正的IPv4超限错误及缩小恢复（需要可控IPv4瓶颈）

### C1. 设置瓶颈

选择AFTR→Server的独立IPv4出口，或该段独立IPv4路由器，将对应转发出口MTU设为1400。AFTR是本次错误发送方时，测得的是整条路径的错误产生及转交能力，不能把所有结果单独归因于B4。

不能误改承载PPPoE的物理口、PPP接口或共用管理接口，否则同时改变外层测试条件。若没有独立IPv4出口，需增加专用路由瓶颈。

Ubuntu先只读确认：

```bash
ip -4 route get 30.0.0.100
ip -d link show dev eth1
```

以下`eth1`仅为示例，必须换成确认后的独立IPv4出口。记录原值并在同一终端保留变量：

```bash
lab_v4_if=eth1
lab_v4_mtu=$(cat "/sys/class/net/$lab_v4_if/mtu")
printf 'Original MTU: %s\n' "$lab_v4_mtu"
sudo ip link set dev "$lab_v4_if" mtu 1400
```

### C2. PC发送DF=1边界报文

```powershell
ping.exe -4 -f -l 1371 -n 3 30.0.0.100
ping.exe -4 -f -l 1372 -n 3 30.0.0.100
ping.exe -4 -f -l 1373 -n 3 30.0.0.100
```

内层IPv4总长分别1399、1400、1401；对应DS-Lite分片前外层1439、1440、1441，均不超过1480。因此这组主要触发的是独立IPv4出口1400的限制，而非1480的DS-Lite封装边界。

### C3. 检查错误及手动恢复

对于首个真正发出、到达瓶颈的1401字节DF报文，应看到：

1. 瓶颈未转发该超限原始报文。
2. 产生IPv4 ICMP Type3、Code4，报告下一跳MTU1400，引用对应原报文。
3. 错误通过AFTR/NAT/DS-Lite返回LAN源端，地址、引用五元组符合该会话。
4. 改回`ping.exe -4 -f -l 1372 -n 3 30.0.0.100`，通信正常，不需重拨或重启设备。

注意PMTU缓存可能使后续1373报文在PC本地被拒绝，应以首个线上请求及返回错误为证据，不能把本地提示当成每次均收到网络错误。UDP或ICMP手动改小后成功，仅证明缩小报文后的恢复；TCP自动调整应另用持续下载、错误通知及重分段抓包验证。

### C4. 恢复环境

在保留变量的Ubuntu终端执行：

```bash
sudo ip link set dev "$lab_v4_if" mtu "$lab_v4_mtu"
ip -d link show dev "$lab_v4_if"
```

## 6. 用例D：外层IPv6 PTB与自动恢复（当前一体机直连条件不足）

需要真实IPv6路由瓶颈，例如：

```text
AFTR → IPv6路由器 → PPPoE AC → B4 → LAN PC
          出口可降至1400
```

单纯降低一体机`pppX`的本地MTU只能测链路MTU适配，不能证明中间路由器产生和隧道端处理PTB。

步骤：

1. 先配置较大且已知的路径，启动Server HTTP服务。沿用[测试方法第6节](测试方法.md#6-http大响应完整交付)的固定20MiB文件，并记录源SHA256。
2. LAN PC保持1500及默认MSS策略，开始真实下载。可加`--limit-rate 256K`延长观察时间，并相应放宽`--max-time`；20MiB可能约需80秒或更久，应确保在下载未结束时改变瓶颈。
3. 保持AFTR发送接口原MTU，确认AFTR确实向中间路由器发出大于1400的外层报文。当前AFTR还有`defmtu 1420`及`defmss on`，可能进一步钳制客户端SYN或预先分片，因此不能只按样机出口MSS1372推算线上长度；以AFTR输出抓包为准。如果实际包已经≤1400，则不会覆盖PTB分支。
4. 在中间路由器朝向B4的转发出口，将MTU降为1400。先记录原值；可使用与C1相同的`ip link set dev ... mtu 1400`语法，但接口必须是这里的IPv6瓶颈出口。
5. 在瓶颈及AFTR同时抓包，确认中间路由器对过大的IPv6报文返回ICMPv6 Type2 PTB，MTU字段1400，引用报文属于目标会话，且PTB到达AFTR。
6. 保持当前下载TCP连接，检查AFTR后续外层输出适应1400：按实现进行外层分片等处理；每片线上IPv6总长≤1400，B4正常重组。
7. 确认同一连接继续推进ACK并完成，下载长度和SHA256与源文件一致。初次丢包及合理重传可出现，不能持续重传卡死。
8. 记录恢复时间：从第一个有效PTB到达AFTR，到后续成功交付并出现ACK推进的时间。合格时限按产品要求设定，不把任意等待秒数当成标准。
9. 恢复瓶颈原MTU。不要要求缓存立刻升回旧值；PMTU增大探测可能需要时间。重复测试前确认旧PMTU缓存不会使发送端一开始就发小包而漏掉PTB触发。

上行为同样逻辑，但PTB应返回B4；需用持续上行流量并降低反方向瓶颈，不能把下行AFTR处理PTB的结果当作样机B4处理PTB已通过。

## 7. 恢复及通过标准

| 场景 | 通过证据 |
| --- | --- |
| 边界内、边界处 | 完整交付，长度/内容正确，长度未超实际承载上限 |
| 仅DS-Lite封装超限 | 入口外层分片、出口重组，最终内容正确；不因内层DF=1错误丢弃 |
| 原生IPv4 DF=1超限 | 对应ICMP Type3/Code4及合理MTU、引用信息正确；缩小后恢复 |
| 中间IPv6路径超限 | PTB到达正确隧道入口，入口调整输出，持续业务自动恢复 |
| 手动改小成功 | 只能证明手动恢复，不能替代自动PMTUD证据 |

每次记录：方向、接口MTU、实际/配置边界、内外层长度、DF、片信息、错误类型及MTU、发送/接收哈希、恢复方式和时间、PCAP及日志路径。上行和下行分开判定。

VPN叠加路径须按实际协议和顺序重算每个瓶颈处的外层长度，包含UDP、外层IP、加密头/标签及可变填充，不直接复用1412的UDP数据边界。当前未提供VPN协议及配置，因此本文给出的是已知PPPoE DS-Lite路径的操作步骤。

## 8. 依据

- [RFC6333及已验证勘误：DS-Lite分片和DF处理](https://www.rfc-editor.org/rfc/inline-errata/rfc6333.html)
- [RFC8201：IPv6 PMTUD](https://www.rfc-editor.org/rfc/rfc8201.html#section-3)
- [RFC1191：IPv4 PMTUD](https://www.rfc-editor.org/rfc/rfc1191.html)
- [微软ping参数：数据长度和DF](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping)
- [Linux UDP PMTU与EMSGSIZE](https://man7.org/linux/man-pages/man7/udp.7.html)
- [Linux ip link设置MTU](https://man7.org/linux/man-pages/man8/ip-link.8.html)
