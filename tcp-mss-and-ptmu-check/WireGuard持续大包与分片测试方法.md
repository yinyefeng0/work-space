# WireGuard 持续大包与内层 IPv4 分片测试方法

日期：2026-11-18（Asia/Shanghai）。本方法基于用户已提供的配置：样机 PPPoE DS-Lite 拨号、WAN IP MTU1480、AFTR 已改为1492、样机作为 WireGuard 客户端、Endpoint 为 IPv4、样机 WG 接口 MTU1372、LAN PC MTU1500。iperf3 两端为 Windows/Cygwin 3.22，测试目标为 `192.168.100.100`。

本文件为待执行方法；未连接样机发包，未确认设备通过。既有现象：上行、下行分别能运行，两个方向同时10M也失败。该并发问题尚未定位，以下先逐方向执行，不将双向启动失败当作分片不支持的证据。

## 1. 测试目标与路径

```text
LAN PC → 样机 IPv4 转发 → WG 加密 → IPv4 Endpoint/UDP
                                 ↓
                      DS-Lite/IPv6 → PPPoE → AFTR
                                 ↓
                 VPN 对端解密 → 192.168.100.100
```

确认目标 `192.168.100.100` 命中 WG 的路由/策略路由和 AllowedIPs；它是 VPN 内业务目标，不是公网 Endpoint。可通过样机路由查询、WG 收发计数增长及对端明文抓包共同确认。

本方法包含三项独立目标：

1. 用1344字节UDP数据持续发送接近当前WG MTU的内层包，观察吞吐及稳定性。
2. 用1472字节UDP数据发送完整1500字节IPv4包，验证样机在进入WG前的IPv4分片、VPN传输及远端重组交付。
3. 用TCP持续发送较大的应用数据块，验证MSS/PMTU适配后的大段传输、吞吐、重传及长时间稳定性；直接操作见第9节。

上述测试都不自动证明 DS-Lite 外层 IPv6 分片。WG 内层包被分片后，其各片分别加密封装，外层可能已经不超过WAN预算。

## 2. 大小与预期

以下按IPv4头20字节、无IP选项、UDP头8字节、没有更小有效MTU计算。1472是LAN上不分片时的UDP数据上限，不是UDP数据报本身的绝对上限。

| UDP数据字节 | 完整IPv4总长 | 到达样机时DF=0的预期 |
| ---: | ---: | --- |
| 1200 | 1228 | 小包对照，无需因WG MTU1372分片 |
| 1343 | 1371 | 边界内 |
| 1344 | 1372 | 恰好匹配WG MTU |
| 1345 | 1373 | 超限1字节；常规最大填充分片为1372和21字节，小尾片边界用例 |
| 1472 | 1500 | 常规最大填充分片为1372和148字节，适合持续分片压力 |

1472字节UDP用例在样机分片时的参考字段：

| 项目 | 第一片 | 第二片 |
| --- | ---: | ---: |
| IPv4总长 | 1372 | 148 |
| IPv4头后数据长 | 1352 | 128 |
| Fragment Offset原始8字节单位值 | 0 | 169 |
| Fragment Offset换算字节 | 0 | 1352 |
| MF | 1 | 0 |
| Identification | 两片相同 | 两片相同 |

Wireshark不同视图可能展示换算后的字节偏移，应核对实际字段含义。重组后的UDP数据应为1472字节；第一片头后1352字节包含UDP头8字节和业务数据1344字节。

若完整1500字节包DF=1，样机应按IPv4转发规则拒绝通过MTU1372的出口，并向源PC返回ICMP Type3/Code4，报告下一跳MTU1372。该结论针对进入WG接口前的内层IPv4出口限制；不能拿它推断DS-Lite外层封装超限时也必须丢包。

分片实现可能采用更小片长。判断须以完整覆盖、有效MTU、重组与交付为准；仅偏离上述参考片长不能直接判失败。

## 3. 抓包与准备

准备三个观察位置：

- A：样机LAN输入，优先镜像口/TAP，确认输入完整IPv4、真实DF、总长1500、MF=0、Offset=0。
- B：样机WG明文出口（若可抓）或VPN对端解密后的明文入口，确认内层IPv4分片。若已在对端重组后才抓包，可能只见完整包，不能据此认为没有分片。每个位置注明是在解密、重组、NAT之前还是之后。
- C：业务目标主机网卡和应用接收日志，确认完整交付；VPN对端若先重组再向业务LAN转发，业务主机只见完整包也正常。

WAN镜像口用于补充观察真实DS-Lite/加密报文长度和外层IPv6分片，不能直接读取加密后的内层IPv4 DF/MF/Offset。普通IPv6总长为40加IPv6 Payload Length，不以包含以太网、VLAN、PPPoE头的Frame Length与1480比较。

Wireshark显示过滤器：

```text
# 业务及内层IPv4分片：不使用仅按UDP端口的过滤器，以免漏掉非首片
ip.addr == 192.168.100.100

# 解密后的明文位置检查IPv4分片
ip.addr == 192.168.100.100 && (ip.flags.mf == 1 || ip.frag_offset > 0)

# ICMP错误（用引用的原始报文核对目标、端口、ID）
icmp.type == 3 && icmp.code == 4

# WAN外层IPv6分片
ipv6.fraghdr
```

本机抓包可能受分段/合并卸载影响，精确线包大小优先通过镜像/TAP复核。不同位置经过NAT时地址、IP ID等字段可能改变，应在同一明文位置配对分片，再结合方向、端口、时间及应用哈希关联跨位置证据。

服务器放行所用的TCP/UDP5201；可控发包接收器另用UDP50000。LAN PC保持MTU1500，样机WG保持1372。不要为了跑通而临时改小PC MTU，否则会改变分片位置。

## 4. iperf3持续跑流（先逐方向）

业务服务器启动：

```powershell
.\iperf3.exe -s -B 192.168.100.100 -p 5201
```

LAN PC先跑60秒小包对照：

```powershell
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -u -l 1200 -b 10M -t 60 -i 1
```

再分别运行两组，每组1小时；如需24小时，改为`-t 86400`：

```powershell
# 满尺寸内层包：1372字节IPv4
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -u -l 1344 -b 10M -t 3600 -i 1

# 超过WG MTU：1500字节IPv4，观察是否由样机分片
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -u -l 1472 -b 10M -t 3600 -i 1
```

每组可追加不同的`--logfile 文件名.log --get-server-output`保存结果。上行接收端实时统计在业务服务器窗口，不能只用PC发送速率判断交付。

下行在相应命令末尾追加`-R`，先单独执行。下行的初始分片通常由VPN对端/其出接口决定；不能把下行成功当作样机上行分片能力已通过，也不能把最终主机重组当作样机重组。需记录VPN对端实际WG MTU。

先10M，成功后按产品目标及实测带宽逐步提高。UDP的`-b`是业务负载目标速率，加密、封装和分片后的实际线速更高；每数据报变成两片也增加包率。记录样机CPU、内存、丢包及WG收发计数。允许丢包阈值和最低吞吐按产品标准事先填写，不默认任何低速测试都必须达到绝对零丢包。

重要限制：`-l 1472`不保证DF=0，也不绕过PC已有的PMTU缓存。必须确认A点持续输入完整1500字节包、DF=0，B点持续出现对应分片。若数据在PC上已被拆小，或本地报错、样机返回ICMP，本轮不能标为“样机持续分片压力通过”。不要使用`--dont-fragment`来做DF=0压力用例；不加该参数仍需抓包确认实际DF。

若普通iperf3不能持续提供所需的完整DF=0输入，使用支持显式DF=0和持续完整报文发送的二层发包器进行正式压力。现有脚本仅用于下一节的低速确定性取证，不能宣称它具备线速持续压力能力。

## 5. 确定性取证：指定DF并绕过PC的IP输出PMTU

使用现有`dslite-fragment-test/dslite_test.py`，无需改代码。此方法从PC以太网接口发完整包，目标MAC是样机LAN下一跳MAC；仍走真实WG路由，但绕过PC普通IP输出的PMTU限制。

两端使用同一版本脚本与Scapy依赖。Windows实际二层发送需要管理员终端及Npcap。以下命令从`dslite-fragment-test`目录执行。Windows可使用`.\.venv\Scripts\python.exe`代替`python`；接收端若为Linux用其实际Python环境。

先确认LAN PC真实IPv4、网卡名称和样机LAN MAC。下面`192.168.1.2`是示例源地址，必须替换为实际PC地址；不能冒用其他主机地址。`<LAN网卡>`与`<样机LAN-MAC>`必须替换后执行：

```powershell
python -c "from scapy.all import show_interfaces; show_interfaces()"
```

### 5.1 DF=0、1500字节完整输入

在LAN PC离线生成，不发送：

```powershell
python dslite_test.py send4 --src 192.168.1.2 --dst 192.168.100.100 --sport 40000 --dport 50000 --payload-size 1472 --whole --output artifacts/wg1372-df0-1472-01
```

`--whole`表示生成完整IPv4，不加`--df`即DF=0。将生成的`artifacts/wg1372-df0-1472-01.json`复制到业务服务器。服务器先启动接收：

```powershell
python dslite_test.py receive --bind 192.168.100.100 --port 50000 --expect artifacts/wg1372-df0-1472-01.json --count 1 --timeout 60 --log artifacts/wg1372-df0-1472-01-recv.jsonl
```

两端及样机相关位置开始抓包，再在LAN PC发送生成的单个完整包：

```powershell
python dslite_test.py replay --manifest artifacts/wg1372-df0-1472-01.json --iface "<LAN网卡>" --dst-mac "<样机LAN-MAC>" --send
```

通过证据：A点是完整1500字节、DF=0的IPv4包；B点出现配对内层分片（参考1372和148）；业务服务器只交付一个1472字节UDP数据报，接收日志`matches_expected`为`true`。发送清单的`expected_sha256`应等于接收日志`sha256`。发送日志本身不证明设备已转发。

每个用例建议重复3次，生成新的`--output`编号及接收日志，不能覆盖或混用旧清单。可依同样步骤测试1344（无分片对照）、1345（小尾片边界），并替换所有文件名及`--payload-size`。

### 5.2 DF=1、1500字节错误反馈

生成另一个完整包：

```powershell
python dslite_test.py send4 --src 192.168.1.2 --dst 192.168.100.100 --sport 40000 --dport 50000 --payload-size 1472 --whole --df --output artifacts/wg1372-df1-1472-01
```

保持服务器UDP50000有接收进程，以免混淆端口不可达；若接收器上一轮已退出，重新启动无`--expect`的监听（先启动，再发包）：

```powershell
python dslite_test.py receive --bind 192.168.100.100 --port 50000 --timeout 60 --log artifacts/wg1372-df1-1472-01-recv.jsonl
```

LAN PC执行：

```powershell
python dslite_test.py replay --manifest artifacts/wg1372-df1-1472-01.json --iface "<LAN网卡>" --dst-mac "<样机LAN-MAC>" --send
```

通过证据：A点确实收到完整1500字节DF=1包；样机返回ICMP Type3/Code4、报告MTU1372，引用的原始报文与该次目标/端口/ID相符；目标未收到该UDP数据报。仅接收超时或ping本地提示不是通过证据。核对的是ICMP中引用的原包DF，而不是外层ICMP自身的DF。

之后使用新的1344字节DF=0清单再验证一次交付，确认无需重拨或重启即可继续通信。二层回放不会因PC学习到PMTU而自行缩小原包。

### 5.3 可选：ping快速观察

确认小ping可通、目标允许ICMP Echo后执行：

```powershell
ping.exe -4 -l 1472 -n 5 192.168.100.100
ping.exe -4 -f -l 1472 -n 5 192.168.100.100
```

第一条需抓包确认真实DF；第二条`-f`指定DF=1。`ping -l`是ICMP数据长度，此处ICMP头也是8字节，所以1472同样得到1500字节IPv4总长。普通ping可能被PC已有PMTU提前阻止，且Echo Reply的返回路径也会影响结果；精确验收优先使用5.1、5.2的完整输入与抓包证据。

## 6. 验收记录

分别记录：

- 无分片满尺寸压力：1344字节、方向、目标速率、持续时间、实际接收速率、丢包、jitter、资源曲线及是否断流。
- 分片压力：1472字节、A点输入DF及完整长度、B点分片长度/数量、接收数据报数量与丢包；确认正式压力期间始终保留完整输入和样机分片特征。
- 定向取证：DF=0的长度/SHA256一致性；DF=1的ICMP引用和MTU字段；错误后1344字节重新交付。
- 下行：对端WG MTU、真正的分片/重组位置及方向，不混用上行证据。
- 双向：现有并发建流失败仍单独记录，只有两个方向同时出现持续接收统计才算进入双向压力阶段。

建议在持续测试开始、中间、结束各保留短时完整抓包，避免连续保存一小时全量PCAP耗尽磁盘。抓包时长与截断长度须足以保留完整报文和取证字段。

## 7. 本地方法校验

2026-11-18使用项目现有虚拟环境及脚本离线生成1344/1345/1472字节DF=0完整IPv4报文，以及1472字节DF=1完整IPv4报文，核对IPv4总长、DF/MF/Offset、UDP数据长度及清单SHA256，均符合上述输入要求。用Scapy离线按1352字节IPv4分片数据预算核对：1345对应1372和21字节，1472对应1372和148字节。

这是离线报文与参考计算校验，不代表真实样机采用相同分片策略，也未执行真实WG、DS-Lite、PPPoE或持续压力测试。生成文件位于`dslite-fragment-test/artifacts/wg-method-check-c4f9aa45-*`。

## 8. 依据

- [iperf3参数：UDP、长度、速率、时长、反向及日志](https://software.es.net/iperf/invoking.html)
- [IPv4路由器转发与分片规则，RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-5.2.6)
- [IPv4分片格式与8字节偏移，RFC 791](https://www.rfc-editor.org/rfc/rfc791.html)
- [WireGuard协议与加密数据消息](https://www.wireguard.com/protocol/)
- [Microsoft ping参数](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping)
- [Wireshark IPv4显示过滤字段](https://www.wireshark.org/docs/dfref/i/ip.html)
- [TCP MSS与选项长度，RFC 6691](https://www.rfc-editor.org/rfc/rfc6691.html)
- [Wireshark TCP显示过滤字段](https://www.wireshark.org/docs/dfref/t/tcp.html)

## 9. TCP持续大包VPN跑流

### 9.1 测试口径与参考包长

本节沿用样机WG MTU1372、业务IPv4目标192.168.100.100、两端Windows/Cygwin iperf3 3.22。目标必须命中VPN路径，服务器放行所用TCP端口。记录VPN对端WG MTU及双向路径实际约束。

TCP的`-l 128K`表示应用每次读写的缓冲区长度，不表示线上单个TCP包长。实际分段受协商MSS、PMTU、TCP选项及协议栈影响；设置`-l 1472`或`-l 1600`都不能强制TCP进行IP分片。正常TCP长期稳定性测试观察的是路径允许的大TCP段持续交付。

按当前WG接口MTU计算的IPv4 MSS参考值：

```text
1372 − 20（IPv4基本头）− 20（TCP基本头）= 1332
```

| TCP数据包条件 | TCP头长度 | 满尺寸TCP数据参考值 | 内层IPv4总长 |
| --- | ---: | ---: | ---: |
| 无IP选项、无TCP选项 | 20 | 1332 | 1372 |
| 无IP选项、TCP选项合计12字节 | 32 | 1320 | 1372 |

MSS通告按基本头计算，数据包携带选项时由发送端相应缩小实际TCP数据。因此抓到`tcp.len == 1320`可能已经是该路径上的满尺寸包。更小对端MSS、PMTU或其他钳制会使实际段进一步缩小，不能要求每个数据段都恰好1332字节。纯ACK、握手包和尾段本来就较小。

### 9.2 先验证默认MSS/PMTU下能运行

服务器启动：

```powershell
.\iperf3.exe -s -B 192.168.100.100 -p 5201
```

LAN PC上行，单流、默认MSS，先运行60秒：

```powershell
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -t 60 -i 1
```

再单独验证下行：

```powershell
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -t 60 -i 1 -R
```

不加`-u`即TCP，不加`-b`时TCP默认不限制目标速率，会按拥塞控制和路径能力发送。同步抓取握手、初始数据和必要的ICMP，确认当前设备MSS钳制或PMTU适配是否能使连接正常推进。没有ICMP不一定失败：若握手已经协商了合适MSS，可能根本不需要ICMP。

若默认测试卡住，保留原日志与抓包，再做9.4中的`-M 1332`对照。手动限制MSS后成功不能代替默认配置的MSS/PMTU适配验收。

### 9.3 单向持续压力：上行、下行各1小时

保持服务器5201监听，以下两条逐条执行，各用独立日志名。重复测试时更换日志中的运行编号，避免追加到历史文件；使用`--logfile`后主要输出在文件，可用另一个PowerShell窗口的`Get-Content -Wait`查看。

```powershell
# 上行：LAN PC → VPN内服务器
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -t 3600 -i 1 --forceflush --logfile wg-tcp-up-1h-01.log --get-server-output

# 下行：VPN内服务器 → LAN PC
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -t 3600 -i 1 -R --forceflush --logfile wg-tcp-down-1h-01.log --get-server-output
```

跑24小时将`-t 3600`改为`-t 86400`并更新日志名。先完成一次短测再长跑。TCP单流跑不满时，可另做`-P 4`对照，判断单流窗口/RTT、拥塞控制或端点CPU是否限制吞吐；不要把单流、多流的结果混为同一个测试。

如需固定业务负载，可追加`-b 10M`或实际目标速率。多个流时`-b`按每条流计算，例如`-P 4 -b 10M`总目标约40Mbps。限速只是应用负载目标，不能保证达到该速率；也不能用线速加密流量与应用速率直接相等来验收。

### 9.4 可选：手动MSS1332的持续对照

当目标是观察不超过WG MTU的大TCP段持续传输时，可对照执行：

```powershell
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -M 1332 -t 3600 -i 1
```

下行另行在末尾追加`-R`。`-M 1332`是TCP最大段大小设置，不强制所有数据段长度等于1332，也不强制发IP分片。确认两端实现接受该选项，并抓取实际握手和数据段；若当前Cygwin构建不支持或设置失败，保存错误，换受支持的端点实现做对照，不据此判断样机转发失败。

本轮默认不先修改样机MSS规则、WG MTU或LAN MTU，以免改变待验收配置。若项目需要验证不同配置，可另立用例记录变更前后，不把手动MSS的成功归入默认适配结果。

### 9.5 TCP双向：单向通过后再执行

此前确认的是UDP并发失败，TCP双向是否成功需独立验证。在5201服务器上先试60秒：

```powershell
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 --bidir -P 1 -l 128K -t 60 -i 1
```

确认两方向均有持续统计后，改为`-t 3600`做双向1小时测试。`--bidir`不与`-R`组合。

若需要两个独立进程便于方向隔离，服务器另开一个窗口监听5202：

```powershell
.\iperf3.exe -s -B 192.168.100.100 -p 5202
```

放行TCP5202后，LAN PC两窗口同时运行：

```powershell
# 窗口1，上行
.\iperf3.exe -4 -c 192.168.100.100 -p 5201 -P 1 -l 128K -t 3600 -i 1
```

```powershell
# 窗口2，下行
.\iperf3.exe -4 -c 192.168.100.100 -p 5202 -P 1 -l 128K -t 3600 -i 1 -R
```

先确认短时双向正常再长跑。若第二条在建流阶段失败，记录客户端与对应服务器完整输出，区分建流失败与加压后的吞吐下降；不能把尚未开始传输的用例标为双向压力通过。

### 9.6 抓包与验收

抓包位置沿用第3节：LAN侧观察PC实际发送及MSS修改前状态，WG明文侧/对端解密后观察适配后的TCP数据，WAN镜像口观察加密UDP与DS-Lite封装。需区分iperf3控制TCP连接和数据TCP连接：按实际有大量数据的连接选择`tcp.stream`，不要只看第一条5201连接的SYN。

Wireshark显示过滤器：

```text
# 业务TCP连接（如使用5202一并查看）
ip.addr == 192.168.100.100 && (tcp.port == 5201 || tcp.port == 5202)

# 握手和MSS：查看tcp.options.mss_val
ip.addr == 192.168.100.100 && tcp.flags.syn == 1

# 有效负载段：查看ip.len、ip.hdr_len、tcp.hdr_len、tcp.len
ip.addr == 192.168.100.100 && tcp.len > 0

# 明文位置上的重传、快速重传和重复ACK
ip.addr == 192.168.100.100 && (tcp.analysis.retransmission || tcp.analysis.fast_retransmission || tcp.analysis.duplicate_ack)

# 异常复位
ip.addr == 192.168.100.100 && tcp.flags.reset == 1

# MTU错误反馈，核对引用的原始流
icmp.type == 3 && icmp.code == 4
```

检查握手的方向性：PC发出的SYN所通告MSS约束服务器向PC的数据；服务器SYN-ACK通告MSS约束PC向服务器的数据。比较经过样机前后及对端位置的报文，不能凭一侧SYN推断双向MSS都相同。既有1372钳制记录不等于本次WG路径协商结果，也不要把WG接口MTU1372当成TCP MSS1372。

验收记录至少包含：

1. 同一测试数据连接持续推进ACK，接收端持续有吞吐，达到预定时长；没有异常RST、长期零吞吐或反复建立新连接掩盖断流。
2. 流量确实经过WG；TCP数据段中持续有接近实际路径允许大小的大段。通过镜像/TAP核对卸载影响，不能把本机TSO/GSO/GRO合并出的超大报文当作线上的IP分片。
3. WG出口适配后内层IP包符合有效路径预算；若数据段偏小，结合真实MSS、PMTU和选项解释。小ACK、尾段及更小对端MSS不是失败依据。
4. 记录接收吞吐、重传变化、CPU/内存、WG收发计数及断流情况，按项目目标判断。TCP不报告UDP式jitter和Lost/Total，不能把TCP发送接收汇总差直接当作UDP丢包率。Cygwin未报告重传时，通过明文抓包补充，Wireshark分析标记也须排除漏抓/乱序因素。
5. 如启动阶段实际触发PMTU学习，记录有效ICMP通知、后续数据段变小以及同一连接恢复ACK推进的证据；仅手动加`-M`或重拨后成功不算自动恢复通过。

iperf3吞吐测试不是文件完整性校验。如果项目另外要求内容哈希，应在VPN路径上另做文件传输并比较SHA256，不能把iperf3的字节统计当作哈希一致性证据。

本节命令与字段已按官方文档核对；尚未在真实样机执行TCP长跑、TCP双向或MSS设置测试。
