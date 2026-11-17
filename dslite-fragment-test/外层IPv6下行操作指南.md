# 外层 IPv6 下行：Server 和 LAN PC 操作指南

更新日期：2026-11-17。适用拓扑：**独立 IPv4 Server，AFTR 为另一台设备**。沿用用户抓包中的地址：LAN PC `192.168.1.100`、Server `30.0.0.100`。B4的WAN IPv6和AFTR地址以当前拨号会话为准。

```text
LAN PC 192.168.1.100:40000
         │ IPv4
      样机/B4
         │ IPv4-in-IPv6；用户环境WAN为PPPoE
        AFTR
         │ IPv4
Server 30.0.0.100:50000

小包：LAN PC → 样机 → AFTR建立NAT映射 → Server
大回复：Server → AFTR反向NAT、IPv6封装和外层分片 → 样机重组 → LAN PC
```

## 一、先跑正常下行重组：两台PC可以开始的部分

前提：两端有本项目及Scapy依赖；IPv4小包已可往返；Server到AFTR的IPv4路径能传完整1500字节报文；LAN出口MTU至少1500。AFTR到B4的实际IPv6路径MTU需小于1540，才能由这组长度触发外层分片。路径MTU1500、1492、1480都符合这个长度条件，但AFTR的实际实现和配置仍需抓包确认。

命令均在项目目录执行。下面使用 `python`，应对应已安装项目依赖的Python；Linux虚拟环境可替换成 `.venv/bin/python`，Windows替换成 `.\.venv\Scripts\python.exe`。普通UDP收发不需要Scapy原始套接字权限。

### 步骤1：先开抓包

- Server：选择到AFTR的IPv4网卡，观察 `ip.addr == 30.0.0.100 && udp.port == 50000`。
- 样机WAN镜像口：先不设捕获过滤器，完整捕获PPPoE帧；Wireshark用显示过滤器 `ipv6.fraghdr` 查看IPv6分片，并确认方向是**AFTR → 样机**。
- LAN PC：选择接样机LAN的网卡，显示过滤器 `ip.src == 30.0.0.100 && ip.dst == 192.168.1.100 && udp.dstport == 40000`。

不要把显示过滤器当作tcpdump/BPF捕获过滤器。PPPoE/VLAN的捕获条件需按封装调整，完整抓取后再过滤最直观。

### 步骤2：IPv4 Server先运行回复程序

```bash
python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1472 --log artifacts/server-downlink-01.jsonl
```

Server防火墙放通测试网卡上的UDP 50000。程序等待LAN小包，收到后向**实际观察到的源IP和源端口**回复1472字节；该源可能是AFTR的NAT映射，不一定是192.168.1.100:40000。不要手工让Server向LAN私网地址发送，正常回包会匹配现有映射。

1472为UDP应用数据长度：

```text
1472 + UDP头8 + IPv4头20 = 完整IPv4报文1500
1500 + 外层IPv6头40 = 封装报文1540
```

选择这个长度可以在1500 MTU的IPv4路径上避免先发生IPv4分片，并让常见的1500/1492 IPv6路径需要外层分片。实际收到的外层片数由AFTR及路径MTU决定，两片或多片均可能；测试不要求固定三片。

### 步骤3：LAN PC运行建会话并接收程序

```bash
python dslite_test.py receive --bind 192.168.1.100 --port 40000 --peer 30.0.0.100 --peer-port 50000 --log artifacts/lan-downlink-01.jsonl
```

LAN PC先从40000端口发出一个小UDP报文，然后一直在**同一个端口、同一个套接字**接收Server回复。LAN防火墙放通测试网卡UDP 40000。程序每次启动只发送一个建会话小包；需要下一次回复时，保留Server运行，停止LAN程序并用新日志名重启，不要再开一个抢占40000端口的进程。

### 步骤4：核对日志与抓包

Server日志中的：

```text
reply_length: 1472
reply_bytes_sent: 1472
reply_sha256: <回复数据的哈希>
```

LAN日志中的：

```text
length: 1472
sha256: <应与Server的reply_sha256一致>
```

Server普通的 `length/sha256` 是收到的建会话小包，比较下行数据时应使用**reply_length/reply_sha256**。发送日志只证明应用交给本机协议栈，不代替Server网卡抓包。

通过证据：

1. Server出口为一个完整IPv4报文，总长1500，MF=0、Offset=0。
2. 样机WAN入口收到同一组外层IPv6分片，IPv6源为AFTR、目的为B4，Fragment ID一致、偏移覆盖完整报文。重组出的内层IPv4完整。
3. 样机LAN输出完整IPv4/UDP，目的192.168.1.100:40000；LAN应用收到1472字节，哈希与Server回复一致。

三项同时成立，可判这一次**正常下行IPv6重组和业务交付**成功。如果只看到LAN收到1472字节，而WAN没有观察到Fragment Header，只能确认下行业务成功，不能判重组用例通过。

### 步骤5：做一个不分片的基线对照

停止Server回复程序，改为 `--reply-size 1200`，使用新日志文件，然后重启LAN建会话程序触发一次回复：

```bash
python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1200 --log artifacts/server-baseline-01.jsonl
```

封装总长为1268，正常IPv6 MTU至少1280的路径应可直接承载。对照1200成功、1472失败时，再检查WAN是否有完整分片组及AFTR的实际分片行为。

## 二、指定乱序/缺片：必须增加AFTR或IPv6出口操作

独立IPv4 Server发送的是内层IPv4数据；它不能直接控制AFTR之后的IPv6片序。让Server发送IPv4分片逆序，只能控制AFTR输入，无法保证样机接收的外层IPv6片序。确定性乱序/缺片需要操作AFTR、AFTR到接入网的IPv6链路或测试仪。

| 设备 | 操作 |
| --- | --- |
| Server | 先使用 `--reply-size 1200`，产生一条可抓取的完整下行隧道模板 |
| LAN PC | 用前面的40000端口程序先建立业务，并保持监听；先记录正常模板回复的时间 |
| AFTR/IPv6实验发包机 | 抓取该回复对应的完整 `IPv6/IPv4/UDP` 模板，再用 `send6` 切分并控制片序 |
| 样机WAN镜像口 | 确认回放的分片确实进入样机，顺序、缺片符合设计 |
| LAN PC | 按回放时间窗口，检查是否收到新的数据报以及长度/哈希 |

操作顺序：

1. 抓取1200字节UDP回复对应的完整下行 `IPv6(nh=4)/IPv4/UDP`，将**选中的单个原始报文**导出为 `downlink-template.pcap`。若文件只有一个报文，参数 `--packet-index 0` 即可。不要直接选一个已分片的IPv6报文作为模板。
2. 保持会话有效，LAN监听程序不停止。生成分片清单并在同一有效会话内尽快回放；会话已过期时重新建立并重新抓取模板。
3. **仅在普通Ethernet承载IPv6的合适出口**使用下列命令：

   ```bash
   python dslite_test.py send6 --template-pcap downlink-template.pcap --packet-index 0 --fragment-size 400 --case reverse --output artifacts/down-reverse-01

   sudo .venv/bin/python dslite_test.py replay --manifest artifacts/down-reverse-01.json --iface eth0 --dst-mac 00:11:22:33:44:66 --send
   ```

   `eth0`和MAC必须替换为IPv6发包点的真实网卡与下一跳；1200字节载荷模板切成四片，逆序为4→3→2→1。改成 `--case missing` 则只删掉原始第二片，顺序为1→3→4；`--case first-last --delay-last 2` 则是2→3→4→等待→1。不同用例使用新输出前缀和新的IPv6分片ID，不要把同一组ID的不同片序反复混发。
4. 逆序和超时前首片晚到应正确交付；缺片不得交付对应UDP数据报，后续新ID完整组应正常。将LAN日志中回放时刻之后的数据哈希与该用例清单的 `expected_sha256` 比较。模板原先已交付过一次，不把那次数据当作回放结果。

**用户当前为PPPoE：现有 `send6/replay` 发送的是 `Ethernet/IPv6`，不能直接在样机物理WAN侧替代 `Ethernet/PPPoE/PPP/IPv6`。** 如果AFTR与PPPoE接入集中器之间存在普通IPv6以太网段，可在该合适位置注入并由接入设备正常封装进PPPoE；否则需使用支持当前Session ID、PPP协议及VLAN封装的测试仪/适配代码，或由AFTR本机的实际PPP/隧道发送路径发出。不能只填写样机WAN MAC就认为普通以太网回放可用。

只具备独立IPv4 Server和LAN PC时，先完成第一部分。要把第二部分写成能直接运行的命令，还需要AFTR实现/可操作方式、PPPoE服务端所在设备，以及AFTR到接入设备的实际接口拓扑。

## 三、常见现象

| 现象 | 检查 |
| --- | --- |
| Server收不到小包 | Server地址/端口、防火墙、LAN默认路由、DS-Lite小包连通性 |
| Server日志有接收，但大回复报Message too long/EMSGSIZE | Linux UDP可能受缓存PMTU约束，核对IPv4路径和MTU；先用1200对照。不要把Server没发出大包误判为样机重组失败 |
| Server发出了完整1500，但WAN没有IPv6分片 | 核对方向、AFTR配置、实际IPv6路径MTU、是否收到ICMP错误、是否抓错接口；MTU足够大时本来就无需分片 |
| WAN分片组缺片 | 检查AFTR输出与中间链路，先定位缺片位置 |
| WAN完整收到分片但LAN无数据 | 核对会话有效性、B4重组/防火墙及LAN出口MTU |
| LAN收到数据但哈希不一致 | 对比Server的reply_sha256；区分不同运行和回放模板，检查背景报文 |

参考：[RFC6333 §6.3](https://www.rfc-editor.org/rfc/rfc6333.html#section-6.3)、[RFC8200 §5](https://www.rfc-editor.org/rfc/rfc8200.html#section-5)、[Linux UDP PMTU说明](https://man7.org/linux/man-pages/man7/udp.7.html)。以上为操作指南，当前未在用户真实AFTR/样机拓扑执行。
