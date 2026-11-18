# 外层 IPv6 下行：Server 和 LAN PC 操作指南

更新日期：2026-11-17。已确认拓扑：**独立 IPv4 Server；AFTR 与 PPPoE 服务运行在同一台 Ubuntu 上**。沿用用户最新抓包中的地址：LAN PC `192.168.1.2`、Server `30.0.0.100`。B4的WAN IPv6和AFTR地址以当前拨号会话为准。

```text
LAN PC 192.168.1.2:40000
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
- LAN PC：选择接样机LAN的网卡，显示过滤器 `ip.src == 30.0.0.100 && ip.dst == 192.168.1.2 && udp.dstport == 40000`。

不要把显示过滤器当作tcpdump/BPF捕获过滤器。PPPoE/VLAN的捕获条件需按封装调整，完整抓取后再过滤最直观。

### 步骤2：IPv4 Server先运行回复程序

```bash
python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1472 --log artifacts/server-downlink-01.jsonl
```

Server防火墙放通测试网卡上的UDP 50000。程序等待LAN小包，收到后向**实际观察到的源IP和源端口**回复1472字节；该源可能是AFTR的NAT映射，不一定是192.168.1.2:40000。不要手工让Server向LAN私网地址发送，正常回包会匹配现有映射。

1472为UDP应用数据长度：

```text
1472 + UDP头8 + IPv4头20 = 完整IPv4报文1500
1500 + 外层IPv6头40 = 封装报文1540
```

选择这个长度可以在1500 MTU的IPv4路径上避免先发生IPv4分片，并让常见的1500/1492 IPv6路径需要外层分片。实际收到的外层片数由AFTR及路径MTU决定，两片或多片均可能；测试不要求固定三片。

### 步骤3：LAN PC运行建会话并接收程序

```bash
python dslite_test.py receive --bind 192.168.1.2 --port 40000 --peer 30.0.0.100 --peer-port 50000 --log artifacts/lan-downlink-01.jsonl
```

LAN PC先从40000端口发出一个小UDP报文，然后一直在**同一个端口、同一个套接字**接收Server回复。LAN防火墙放通测试网卡UDP 40000。程序每次启动只发送一个建会话小包；需要下一次回复时，保留Server运行，停止LAN程序并用新日志名重启，不要再开一个抢占40000端口的进程。

正常可用 `Ctrl+C` 停止；Windows使用2026-11-17修复后的脚本，等待UDP时也能响应中断。只需要一次回复时，在LAN命令后加 `--count 1 --timeout 30`，收到回复便自动退出。若旧进程无法中断，在另一PowerShell用 `Get-NetUDPEndpoint -LocalAddress 192.168.1.2 -LocalPort 40000` 查其OwningProcess，再用 `Stop-Process -Id <对应PID>` 停止，然后更新实际运行目录内的脚本。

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
3. 样机LAN输出完整IPv4/UDP，目的192.168.1.2:40000；LAN应用收到1472字节，哈希与Server回复一致。

三项同时成立，可判这一次**正常下行IPv6重组和业务交付**成功。如果只看到LAN收到1472字节，而WAN没有观察到Fragment Header，只能确认下行业务成功，不能判重组用例通过。

### 步骤5：做一个不分片的基线对照

停止Server回复程序，改为 `--reply-size 1200`，使用新日志文件，然后重启LAN建会话程序触发一次回复：

```bash
python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1200 --log artifacts/server-baseline-01.jsonl
```

封装总长为1268，正常IPv6 MTU至少1280的路径应可直接承载。对照1200成功、1472失败时，再检查WAN是否有完整分片组及AFTR的实际分片行为。

## 二、指定乱序/缺片：必须增加AFTR或IPv6出口操作

独立IPv4 Server发送的是内层IPv4数据；它不能直接控制AFTR之后的IPv6片序。让Server发送IPv4分片逆序，只能控制AFTR输入，无法保证样机接收的外层IPv6片序。确定性乱序/缺片需要操作AFTR、AFTR到接入网的IPv6链路或测试仪。

### 当前拓扑：Ubuntu一体机上通过pppX发送（优先使用）

将**最新版**项目复制到Ubuntu AFTR，在AFTR终端操作。新增 `replay6` 子命令，向PPP网络接口提交已切好的IPv6分片，由Linux PPP/PPPoE驱动封装进当前拨号会话；无需MAC、Session ID或手工VLAN配置。

```text
IPv4 Server → Ubuntu AFTR/PPPoE一体机 → 样机WAN → LAN PC
                       ↑
             本机pppX接口；在此运行replay6
```

1. **先准备AFTR环境并确认接口**，这些操作在抓模板之前完成。项目目录执行：

   ```bash
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python dslite_test.py replay6 --help
   ip -6 route get 2022::2:e9b4:957f:8d21:57e4 from 2040::2
   ```

   B4地址取当前WAN抓包，`2040::2`为当前AFTR地址。读输出的 `dev pppN`，后续全部替换为这个接口。下面假设为`ppp0`，不能仅因为接口名类似就任意选择。若AFTR使用network namespace，应在拥有该PPP接口和AFTR配置的命名空间内执行。可用 `ip -d link show ppp0` 复核接口。

2. **在AFTR终端A先抓一条完整下行模板**：

   ```bash
   sudo tcpdump -i ppp0 -s 0 -c 1 -w downlink-template.pcap 'ip6 and src host 2040::2 and dst host 2022::2:e9b4:957f:8d21:57e4 and ip6[6] == 4'
   ```

   它等待一条未分片的IPv4-in-IPv6回复；捕获后自动结束。这里捕获的是PPP接口内的IPv6，模板里不需要完整PPPoE以太网外壳。

3. **Server启动1200字节回复，LAN PC建立会话并保持监听**。Server若已运行旧程序，先停后换命令。两个程序分别在各自PC的项目目录执行：

   ```bash
   # IPv4 Server 30.0.0.100
   python dslite_test.py receive --bind 30.0.0.100 --port 50000 --echo --reply-size 1200 --log artifacts/server-template-01.jsonl

   # LAN PC 192.168.1.2：此处不要加--count 1，否则收到模板回复后就退出
   python dslite_test.py receive --bind 192.168.1.2 --port 40000 --peer 30.0.0.100 --peer-port 50000 --log artifacts/lan-replay-01.jsonl
   ```

   AFTR的tcpdump应捕获到一条报文后退出。LAN PC先收到一次原始正常回复是预期现象；记录时间，后面按时间区分注入结果。模板内层应为 `30.0.0.100:50000 → 192.168.1.2:40000`，1200字节UDP载荷。

4. **AFTR切片并逆序发送**。仍在AFTR项目目录，执行两条命令：

   ```bash
   # 仅生成：1268字节IPv6隧道报文，切成四片，顺序4→3→2→1
   .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --packet-index 0 --fragment-size 400 --case reverse --output artifacts/ppp-reverse-01

   # 实际发包：从ppp0发出，由内核补PPP/PPPoE封装
   sudo .venv/bin/python dslite_test.py replay6 --manifest artifacts/ppp-reverse-01.json --iface ppp0 --send
   ```

   不填写 `--dst-mac`，不用对物理以太网口执行普通 `replay`。没有 `--send` 时 `replay6` 只检查PCAP/清单，不发送网络数据。当前模式检查接口类型为PPP、每片长度不超过接口MTU，并校验PCAP与清单一致。

5. **AFTR改测缺片或首片晚到**，每次使用新的生成前缀和新ID：

   ```bash
   .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --fragment-size 400 --case missing --output artifacts/ppp-missing-01
   sudo .venv/bin/python dslite_test.py replay6 --manifest artifacts/ppp-missing-01.json --iface ppp0 --send

   .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --fragment-size 400 --case first-last --delay-last 2 --output artifacts/ppp-late-01
   sudo .venv/bin/python dslite_test.py replay6 --manifest artifacts/ppp-late-01.json --iface ppp0 --send
   ```

   缺片发送1→3→4；首片晚到发送2→3→4→等待2秒→1。会话/PPP重建后必须重新抓模板并确认接口及地址，不能沿用旧会话模板。不要将同一组ID反复回放混入尚未过期的重组队列。

6. **WAN镜像口确认真实输入**，Wireshark显示过滤器 `ipv6.src == 2040::2 && ipv6.fraghdr`。展开Fragment Header检查ID、Offset和M标志，按帧时间确认片序。逆序/超时前补齐时，LAN应新收到一个1200字节数据报，哈希对应生成清单；缺片时，LAN不应新增对应完整数据报，之后新ID正常组仍应可交付。计划PCAP和本机发送成功日志不能替代样机WAN抓包。

实现采用Linux `AF_PACKET/SOCK_DGRAM` 的设备级发送，将IPv6字节直接交给指定PPP接口。这避免经过本机普通IPv6输出路径时，连接跟踪提前收集分片而改变实验片序；PPP驱动仍可能受其自身过滤或队列配置影响，必须复核WAN线上结果。相关依据：[packet(7)](https://man7.org/linux/man-pages/man7/packet.7.html)、[Linux PPP发送实现](https://github.com/torvalds/linux/blob/master/drivers/net/ppp/ppp_generic.c)。

**验证范围：本地报文解析与模拟PPP套接字测试通过；当前工作区为Windows，尚未在真实Ubuntu PPP接口及样机上验证新增发送路径。** 若找不到PPP接口、权限不足、发包后WAN无片或缺片，应保留完整错误/执行日志及接口输出定位，不直接判样机失败。

### 其他拓扑：普通IPv6以太网出口

现有脚本的实际发送方式为普通 `Ethernet/IPv6`。支持的位置如下图的A点：

```text
IPv4 Server ── AFTR ── A点：普通IPv6以太网 ── PPPoE接入设备 ── 样机WAN ── LAN PC
                       ↑
                 AFTR朝接入网的网卡，或该网段可注入报文的实验发包机
```

**如果AFTR是一台可运行Python的Linux主机，登录AFTR终端，将项目复制到AFTR并安装依赖，在那里执行 `send6` 与 `replay`。** `send6` 可以在其他机器离线生成文件，但真正的 `replay --send` 必须在具有正确IPv6出口接入的机器上执行。单纯接收镜像流量的网口未必能向实际业务链路注入报文。

AFTR端先查看到当前B4地址的实际出口，以下B4地址来自用户最近一次抓包，重拨后应重新确认：

```bash
ip -6 route get 2022::2:e9b4:957f:8d21:57e4
ip -6 neigh show
```

例如路由结果是 `via <网关IPv6> dev eth1`，就在邻居表查该网关对应的MAC；后面的 `--iface` 填 `eth1`，`--dst-mac` 填该网关MAC。只有B4与发包机在同一普通以太网链路时，才使用B4的MAC。若输出是 `ppp0`、隧道接口，或AFTR与PPPoE服务集成且没有普通IPv6以太网出口，不能套用本组二层发送命令，需按实际出口适配。

下面命令假设已经选中**普通IPv6以太网出口**，`eth1` 和 `00:11:22:33:44:66` 均为占位示例；`downlink-template.pcap` 只含一条完整的1200字节UDP业务回复隧道报文，内层目的地址/端口应是当前LAN PC及40000端口。不要使用Server侧的IPv4抓包作为这个模板。

```bash
# 在AFTR或A点发包机的项目目录运行；每个输出前缀只使用一次
# 逆序：生成四个IPv6分片，按4→3→2→1发送
sudo .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --packet-index 0 --fragment-size 400 --case reverse --output artifacts/aftr-reverse-01 --send --iface eth1 --dst-mac 00:11:22:33:44:66

# 缺片：生成四片，只发送1→3→4
sudo .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --packet-index 0 --fragment-size 400 --case missing --output artifacts/aftr-missing-01 --send --iface eth1 --dst-mac 00:11:22:33:44:66

# 首片晚到：2→3→4→等待2秒→1
sudo .venv/bin/python dslite_test.py send6 --template-pcap downlink-template.pcap --packet-index 0 --fragment-size 400 --case first-last --delay-last 2 --output artifacts/aftr-late-01 --send --iface eth1 --dst-mac 00:11:22:33:44:66
```

这组命令中 `--send` 会实际发包；去掉 `--send` 只生成PCAP/清单。`send6` 使用Scapy在实验发包机内切片，再按指定顺序发送，不会修改AFTR配置或自动拦截正常业务。因此每次回放必须使用仍有效的会话和模板，并按抓包时间区分原始正常回复与本次注入数据；若模板已过期，重新建会话抓取。

若AFTR是硬件设备/测试仪，需使用该设备支持的发包功能，或在A点接可发包的PC；它的控制命令取决于设备型号。Ubuntu一体机已有PPP网络接口时，使用前面的 `replay6`；仅在物理WAN侧注入时，仍不能直接使用普通以太网命令替代PPPoE封装。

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

**模式区分：`send6 --send` 和 `replay` 发送普通Ethernet；`replay6` 在Ubuntu本机的PPP接口发送IPv6，由内核负责PPP/PPPoE。** 前者不能直接在样机物理WAN侧替代PPPoE帧。用户已确认AFTR/PPPoE一体机，应优先使用本节前半部分的PPP操作流程。

只具备独立IPv4 Server和LAN PC且无法操作AFTR时，先完成第一部分；用户当前可操作Ubuntu一体机，按PPP流程确认当前B4对应的pppX接口后执行。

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
