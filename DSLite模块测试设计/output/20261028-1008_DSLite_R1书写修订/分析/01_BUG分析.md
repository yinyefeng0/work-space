> 沿用已完成的 v2 分析；本次仅修改表述并补充说明，原文引证与历史记录保真。当前候选表述以文末修订节和设计记录为准。

> v2 继承原始分析与证据；其中具体发现保留为展开依据。当前一级目标以本目录《一级测试点汇总表》为准，原文旧一级编号通过《层级调整映射》追溯。

# 01_BUG分析 · DSLite v1 草稿

状态：部分完成。已逐条核对55条原生快照和评论，去重批量导入；5条范围外/历史隐藏策略单列。现有用例正文、部分远端附件和本轮修复继承未取得。

## 逐缺陷失败过程、根因与既有覆盖

| Bug | 产品/版本 | 初态与事件顺序 | 历史异常 | 历史预期 | 根因及确认出处 | 既有覆盖/限制 | 回归思想与候选 | 去向 | 快照与表单差异 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1293965 | VB435v(DE) 1.0 / PTW:Carb V 2.0.21.3 | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址未加方括号，导致vpn client无法识别 | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址未加方括号，导致vpn client无法识别 | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址正常，vpn client可正常识别（历史期望；本轮对照规格） | 研发评论 c3：IPv6地址未加方括号 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-001；DS-Lite 已连接且未绑定 DDNS，从 Tether 导出配置/二维码，核对 IPv6 主体用方括号包围，导入实际客户端并完成握手；区别 Web 与 App 路径。 | 纳入一级候选 | 关键字段一致 |
| 1292838 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1_Beta (0.1.0 3.2.2 v614c.0 Build 260611 Rel.63767n_Beta) | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址未加方括号，导致vpn client无法识别 | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址未加方括号，导致vpn client无法识别 | 样机dslite拨号，通过tether app导出的vpn配置中endpoint的ipv6地址正常，vpn client可正常识别（历史期望；本轮对照规格） | 研发评论 c7：1.样机在dslite/单IPv6拨号时，只考虑ipv4或者注册ddns域名的情况（此时endpoint为：ip/domain:port），而IPv6则是[ipv6_addr]:port，获取port时，以":"为port的起始地址，导致ipv6拨号时port信息错误<br>2.样机查询wan ip逻辑错误，未判断IP是否为空 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-002；在未绑定 DDNS 的 DS-Lite/单 IPv6 下导出配置；对比 Web、App 文件与二维码中的完整 IPv6 和端口，WAN 地址为空时不得沿用无效地址；以实际导入/握手及当前规格判定。 | 纳入一级候选 | 关键字段一致 |
| 1356639 | VX231v(DE) 1.0_Phase 6.2 / SW:231.0.27（0.27.0 3.2.2 v606c.0 Build 260922 Rel.35275n） | 1.dualstack: websocket使用ipv4地址注册成功,ipv6地址注册成功,ipv4域名注册成功,ipv6域名注册失败；MQTT均能注册成功。<br>2.dslite: websocket使用ipv4地址注册失败,ipv6地址注册成功,ipv4域名注册失败,ipv6域名注册失败；MQTT均能注册成功。 | 见步骤 | 预期都能注册成功（历史期望；本轮对照规格） | 研发评论 c5：1. 平台未适配obuspa 7.0的IPv6，dslite线路下无法找到合适的路由出口<br>2. 提交300466: <通用><Bugfix><TR369> Bug 1341271 - | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-003；TR369 WebSocket 与 MQTT 属于范围外外联服务回归，保留问题与证据供扩展决策，本轮不扩大成全 TR369 测试。 | 范围外保留 | 关键字段一致 |
| 997772 | VX800v(DE) 1.0 / SW:0.10.0 3.0.0 v603c.0 Build 250211 Rel.44427n | 升级至最新固件，从quick setup选择m-net的vdsl-dslite profile进行拨号（取消勾选vlan） | 跳转至fail页面，实际拨号成功 | 拨号成功，跳转至success页面（历史期望；本轮对照规格） | 研发评论 c4：样机通过qs profile进行单栈IPv6或dslite拨号时，IPv6的Addressing Type选择AUTO，样机会多次启动dibbler-server确定使用的Addressing Type，且优先启动Addressing Type为DHCPv6的dibbler-server，若最终使用SLAAC且DHCPv6能够获取地址的情况下会存在短暂的获取到IPv6地址且未获取DNS地址的情况。导致qs页面提前进行连通性检测，此时连通性检测fail。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-004；按原 M-net QS、Auto Addressing Type 条件制造先获得 IPv6 后获得 DNS 的顺序，分别观察业务就绪与 QS 终态，避免在 DNS 未就绪时提前判失败；当前检测策略待确认。 | 纳入一级候选 | 关键字段一致 |
| 403394 | Archer VR2100v(EU)_1.0 / SW:1.0.0 0.9.1 v009e.0 Build 200818 Rel.66359n | 1.DUT恢复出厂设置；<br>2.点击QuickSetup；<br>3.选择提供dslite的ISP；<br>4.配置wan pppoe拨号配置与无线配置点击next；<br>5.Connection Test页面点击next。 | Connection Test页面显示Failed | Connection Test状态为Success（历史期望；本轮对照规格） | 研发评论 c4：1、先检查ipv4，dns失败的情况下直接退出，未check ipv6<br>2、在check ipv6过程中，www.msftncsi.com无法解析出v6地址 | 已有 / B464826__quick_setup_vdsl_pppoe_dslite_wlan_check；无正文，不推断漏测原因 | BUG-005；DS-Lite 无原生 IPv4 WAN 时执行 QS，分别记录 IPv4/IPv6 DNS 与 HTTP 探测，IPv4 探测失败不能掩盖实际可用的 IPv6 链路；不固定历史探测域名。 | 纳入一级候选 | 关键字段一致 |
| 317841 | TD-W9960v(DE)_1.0 / SW:1.1.0 0.8.0 v00a0.0 Build 190912 Rel.51606n | 1. DUT恢复出厂，Quick Setup选择M-Net的Profile进行配置，输入正确的用户名和密码，一直到Internet Connection Test步骤。 | 1. Internet Connection Test步骤提示检查结果失败，但实际DUT已获取到IP地址，且客户端可正常上网。 | 1. Internet Connection Test步骤提示检查结果成功（历史期望；本轮对照规格） | 研发评论 c3：1、先检查ipv4，dns失败的情况下直接退出，未check ipv6<br>2、在check ipv6过程中，www.msftncsi.com无法解析出v6地址 | 后补 / B456877__ux_installation_vdsl_pppoe_dslite_wlan_web_ui；无正文，不推断漏测原因 | BUG-006；使用历史 M-Net/1&1 Profile 的配置顺序，对照客户端真实上网与 QS Internet Connection Test 结果；与 403394 相关但保留 ISP/Profile 起点差异。 | 纳入一级候选 | 关键字段一致 |
| 1250202 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1_Beta (0.1.0 3.2.2 v614c.0 Build 260319 Rel.44858n_Beta) | Vodafone VDSL DSLite线路Quick setup入网失败，使用正确的账密QS无法拨号成功 | Vodafone VDSL DSLite线路Quick setup入网失败，使用正确的账密QS无法拨号成功 | Vodafone VDSL DSLite线路Quick setup入网成功（历史期望；本轮对照规格） | 研发评论 c6：之前样机切换单前缀请求的条件是服务器回复无多余前缀可分配，这一点需要服务器回复advertise报文，现在在客户环境下服务器直接不回复报文，无法触发多前缀向单前缀切换，导致设备一直没办法拨号 | 后补 / X2127794；无正文，不推断漏测原因 | BUG-007；在 PPP 认证成功且 DHCPv6 同时请求 IA/PD 的原条件下，区分无 Advertise 与显式拒绝；验证按当前配置降级/重试并取得可用地址，恢复 VPN/DDNS/Voice。历史 3 次、约 7 秒不作为本轮固定阈值。 | 纳入一级候选 | 关键字段一致 |
| 1255271 | VX800v(DE) 1.0_Phase 6 / SW:800.0.18（0.18.0 3.2.2 v603c.0 Build 260329 Rel.18680n） | 在vodafone线路下,phase6软件使用dslite拨号，由于请求多个pd，server不回复，降级到phase4软件（"0.19.0 2.0.0 v606c.0 Build 250911 Rel.55902n"）拨号正常 | pppoe dslite拨号，ppp认证账密success<br>样机发送的soloicit报文，server不回复 | vodafone线路下，dslite拨号正常（历史期望；本轮对照规格） | 研发评论 c4：之前样机切换单前缀请求的条件是服务器回复无多余前缀可分配，这一点需要服务器回复advertise报文，现在在客户环境下服务器直接不回复报文，无法触发多前缀向单前缀切换，导致设备一直没办法拨号 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-008；保留 Vodafone Phase6 对照 Phase4 的原失败条件，核对本轮是否已关闭多 PD；分别按实际支持策略验证 DHCPv6 请求与业务恢复，不把旧降级机制强加给新固件。 | 纳入一级候选 | 关键字段一致 |
| 1108396 | VX231v(DE) 1.0 / SW:231.0.18 （0.18.0 2.0.0 v606c.0 Build 250809 Rel.46104n） | 1.样机恢复出厂<br>2.更改默认ewan动态连接为dslite拨号<br>3.新建dslite拨号 | 1.实际无法拨号成功，自动切换为双栈拨号<br>2.对比新建dslite连接可以拨号成功 | 更改默认ewan动态连接为dslite后拨号成功（历史期望；本轮对照规格） | 研发评论 c3：此前开发INCLUDE_MULTI_DSLITE功能时，只适配了新增dslite连接的逻辑，未适配修改dslite参数的逻辑，导致无法修改相关参数 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-009；从恢复出厂后的默认 EWAN 动态连接修改为 DS-Lite，再与新建 DS-Lite 对照；核对保存值、AFTR 与实际地址族，避免意外退为双栈。 | 纳入一级候选 | 关键字段一致 |
| 1117028 | VX800v(DE) 1.0 / unspecified | 使用客户端连接VX800的无线 | VX800会出现无线客户端断连的情况 | 不会出现无线断联（历史期望；本轮对照规格） | 研发评论 c6：1.当前平台设计为在使用常规方法DHCPv6 IA-NA以及RA PIO无法获取地址时，参考RFC7084要求，WAN口从DHCPv6 IA-PD获取的代理前缀中生成一个地址。<br>采用的方法为从IA-PD中取出一个/64前缀，加上接口的EUI64，根据RFC4861生成一个GUA地址。<br>在接口为ppp接口时，由于ppp接口不是ethernet interface，没有MAC地址，因此获取MAC地址时返回全0，并错误的根据这个异常MAC生成的EUI64以及GUA地址。<br>2.样机本身在dslite拨号下的ipv4源ip是隧道ip 192.0.0.2，而对比AVM的样机，确认其使用的是LAN侧ip 192.168.178.1，可能某些dslite线路服务器会拒绝使用隧道ip的报文 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-010；在 IA-NA/RA 无地址而仅 PD 可用的原条件中核对 B4 源 IPv6、DUT 本机 IPv4 源选择及客户端地址；分开观察重连和客户端业务，不借历史 AVM 行为当规格。 | 纳入一级候选 | 关键字段一致 |
| 661314 | VX800v(EU1)_1.0 / SW:0.1.0 3.0.0 v603c.0 Build 220613 Rel.7625n | 1.样机添加一条PPPoE的IPv6单栈GPON拨号<br>2.Server打开aftr服务器<br>3.设置DS-Lite隧道，WAN Connection选择当前的GPON连接，Configuration Type选Manual，Manual Type选择Address，Remote IPv6 Address填写2040::2，并保存<br>4.LAN客户端ping 10.0.0.10，查看结果 | 无法ping通10.0.0.10 | 可以ping同10.0.0.10（历史期望；本轮对照规格） | 研发评论 c2：在4.x内核版本后，ip6<br>tunnel在配置ip4ip6隧道的时候，如果没有指定encapslimit选项，则默认值为4。在encapslimit不为none的时候，在隧道封装时，会添加一个Destination<br>Information Option扩展头部，当前测试拓扑无法识别这个选项，导致DSLite报文头部无法正常在Server端识别处理，导致IPv4不通。 | 已有 / X546844__ipv6_wan_ds_lite_slaac_with_lan_ND_proxy_connection_check；无正文，不推断漏测原因 | BUG-011；以原 PPPoEv6+手动 AFTR 条件对比封装头及服务端可解析性，区分新增 Destination Option 的影响；当前允许的扩展头策略需正式实现确认。 | 纳入一级候选 | 关键字段一致 |
| 1304139 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.2 (0.2.0 3.2.2 v614c.0 Build 260703 Rel.6480n) | vodafone Dslite线路开启DDNS后，Wireguard VPN和OpenVPN都无法使用 | vodafone Dslite线路开启DDNS后，Wireguard VPN和OpenVPN都无法使用 | vodafone Dslite线路开启DDNS后，Wireguard VPN和OpenVPN可正常使用（历史期望；本轮对照规格） | 研发评论 c3：目前实现的DDNS适配IPv6，无法让样机从双栈拨号切换到dslite拨号时，将域名的旧ipv4地址删除<br><br>DDNS适配IPv6，只是在之前的ipv4注册域名的基础上，新增了myip字段，补充了域名的ipv6地址。但是在dslite拨号时，如果域名之前已经有ipv4地址，无法使用http update报文删除，此时vpn app导入的配置如果有域名，则无法建立连接（app大概率使用ipv4） | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-012；先双栈绑定 DDNS 再切 DS-Lite，保留旧 A 与新 AAAA，核对 Web/App 导出 WG/OpenVPN 的 Endpoint。历史修复为 IPv6 字面地址；不能将 DDNS 登录成功等同 VPN 可达，也不擅自要求删除第三方旧 A。 | 纳入一级候选 | 关键字段一致 |
| 954610 | Archer VR2100v(DE)_1.0 / SW:1.18.0 0.9.1 v009e.0 Build 241018 Rel.43535n | TKID241141350 <br><br>##机型 <br>Archer VR2100v V1 1.18.0 0.9.1 v009e.0 Build 241018 Rel.43535n  <br><br>##问题 <br>ISP是1und1，线路类型为VDSL2，DS-Lite，PPPoE拨号，VLAN ID 7 <br>PPPoE拨号正常，WAN口能拿到IPv6地址，LAN内的设备也能正常获取到IPv6地址，但是LAN内设备却无法ping通IPv6地址，有时偶尔可以ping通，但是丢包率很高，比如33%或者66%。ping IPv4地址则没有问题。<br>IPv6通信异常的设备包括linux电脑，手机，steam deck等设备。<br><br>远程分别抓取了路由器WAN拨号，以及linux电脑获取IPv6地址的数据包。从数据包看，有以下异常：<br>1.ISP发下的DNS地址和WAN显示的DNS地址不符合，WAN显示的DNS地址比较奇怪是2a09::, 2a11:: <br>2.linux电脑获取ipv6地址时，VR2100v在DHCPv6报文中下发的IPv6 DNS地址为fe80::1。<br>3.尝试将VR2100v的DHCP设定从RADVD改成DHCPv6，无法解决。与此同时，VR2100v LAN侧从抓包看还是使用RADVD，DHCPv6似乎没有正常生效<br>使用ISP提供的Fritzbox没有问题，但是由于其他故障用户不使用该路由器。<br><br>VR2100v LAN MAC: 54:af:97:1b:0e:13<br>WAN MAC: 54:af:97:1b:0e:14<br>linux电脑的MAC地址：f8e43b3a25e7<br><br>另外附上配置文件，密码Oma5Heidi6，还有一些设置截图。<br><br>根据用户描述，他买来后第一时间升级到1.18.0 0.9.1 v009e.0 Build 241018 Rel.43535n，让用户尝试降级到230831正式固件看是否也存在问题（判断是否是新固件引入）。<br>周末用户回复降级到1.17.0 0.9.1 v009e.0 Build 230831 Rel.3356n正常工作，IPv6在PC和Steam Deck上工作（LAN侧使用DHCPv6设置），但手机无法使用IPv6。切换回“RADVD”后，包括手机在内的所有设备现在都可以使用IPv6（应该是安卓手机只支持RADVD的原因）。<br><br>截图，配置文件，抓包都放到以下路径：<br>ftp://pubftp.tp-link.com/Public/ZPZ/1&1_DS-Lite/ | 如上 | 该线路下IPv6正常通信（历史期望；本轮对照规格） | 研发评论 c5：问题由 http://rdgerrit.tp-link.com/c/access/bba/econet_bba_1_5_high/+/46155 引入，该提交错误地使用了util_findSystemProc函数，传入了一个变量的地址，而非一个指针的地址，导致获取到的pid是一个地址值，使得无法正确kill掉之前的radvd进程，样机出现有多个radvd进程同时存在的情况，客户端不断接收错误的RA报文，导致ipv6网关出现异常 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-013；按原 1und1 DS-Lite 拨号、重拨/重启条件观察 LAN RA 与默认路由，核对有 IPv6 地址但不可达或丢包的现象，分别记录重复 RA 来源与端到端业务。 | 纳入一级候选 | 关键字段一致 |
| 987868 | VX231v(DE) 1.0 / SW:0.16.0 2.0.0 v606c.0 Build 250113 Rel.31934n_Beta | 1、样机恢复出厂，删除所有wan连接，不接入ewan线，server端开启抓包，ewan接入建立如下2条wan连接<br>（1）untag Internet Dynamic gateway: auto ipv4单栈<br>（2）untag Internet PPPoE ​gateway: auto ipv4单栈<br>2、修改第（2）条pppoe wan为dslite拨号，aftr为auto<br>3、lan pc ping server的ipv4及ipv6地址<br>4、禁用Dynamic连接后，lan pc ping server的ipv4及ipv6地址<br>5、再次启用Dynamic连接后，lan pc ping server的ipv4及ipv6地址 | 1、操作成功，两条wan均拨号成功<br>2、修改成功，pppoe dslite拨号成功<br>3、server端抓ping包发现ipv4的源ip为Dynamic ipv4 wan ip，ipv6的源ip为PPPoE ipv6 wan ip，ipv4网关为Dynamic，ipv6网关为PPPoE<br>4、server端抓ping包发现ipv4的源ip为lan pc ipv4 ip，ipv6的源ip为PPPoE ipv6 wan ip，ipv4及ipv6网关均为PPPoE<br>5、server端抓ping包发现ipv4的源ip为Dynamic ipv4 wan ip，ipv6的源ip为PPPoE ipv6 wan ip，ipv4网关为Dynamic，ipv6网关为PPPoE | 3、server端抓ping包发现ipv4的源ip为lan pc ipv4 ip，ipv6的源ip为PPPoE ipv6 wan ip，ipv4及ipv6网关均为PPPoE<br>5、server端抓ping包发现ipv4的源ip为lan pc ipv4 ip，ipv6的源ip为PPPoE ipv6 wan ip，ipv4及ipv6网关均为PPPoE（历史期望；本轮对照规格） | 研发评论 c3：目前样机自动切换网关的逻辑是根据当前IPv4连接状态进行切换，dslite wan连接由于没有IPv4导致无法自动切换网关。非网关dslite wan不会进行dslite拨号，从而导致dslite连接无法上网 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-014；按原动态 IPv4+PPPoE IPv4 并存再将 PPPoE 改 DS-Lite 的顺序，检查选中出口与 IPv4/IPv6 通流及 DDNS/Voice 绑定；当前网关优先级需确认。 | 纳入一级候选 | 关键字段一致 |
| 667846 | VX231v(DE) 1.0 / SW:0.9.0 2.0.0 v606c.0 Build 220914 Rel.70496n | 1.样机恢复出厂，添加一条DSL PPPoE连接，VLAN设置为35，并选择DS-Lite隧道，等待拨号成功<br>2.添加另一条DSL PPPoE连接，VLAN设置为20，选择IPv4单栈，等待拨号成功<br>3.将IPv4单栈连接删除，客户端ping Server的IPv4地址，查看结果 | 无法ping通，提示无法访问目标网 | 可以ping通（历史期望；本轮对照规格） | 研发评论 c3：ipv4拨号成功后会将这条连接设置为ipv4的默认网关，删除后没有默认网关导致不通。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-015；在 DS-Lite 与 IPv4 单栈均已连接时删除 IPv4 WAN，核对 IPv4 默认路由和既有 VPN/DDNS/Voice 恢复；与修改连接的事件分开保留。 | 纳入一级候选 | 关键字段一致 |
| 1297751 | VX800v(DE) 1.0_Phase 6 / SW:800.0.21（0.21.0 3.2.2 v603c.0 Build 260623 Rel.28827n） | 1、样机在Vodafone线路下dslite拨号；<br>2、填写Dyndns账号，尝试登陆;<br>3、填写noip ddns账号，尝试登陆; | ddns无法登陆成功 | ddns能登陆成功（历史期望；本轮对照规格） | 研发评论 c3：vdf线路下dslite拨号无法获取ipv6 default gateway，影响了ROUTERV6_FWD节点中的status，进而影响了上层模块判断当前拨号是否是dslite，以及是否像ddns模块下发ipv6 dns server。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-016；在 Vodafone DS-Lite 下依次登录 DynDNS/NO-IP，核对 IPv6 默认路由、提供给 DDNS 的 DNS 地址与请求出口；页面无网关不直接等于无业务。 | 纳入一级候选 | 关键字段一致 |
| 1304156 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1_Beta (0.1.0 3.2.2 v614c.0 Build 260611 Rel.63767n_Beta) | mnet和vdf DSLite线路下拨号，网关丢失，导致样机页面不显示ipv6 gateway，aftr建立失败 | mnet和vdf DSLite线路下拨号，网关丢失，导致样机页面不显示ipv6 gateway，aftr建立失败 | mnet和vdf DSLite线路下拨号，可正常拿到ipv6网关及aftr，连通性正常（历史期望；本轮对照规格） | 研发评论 c3：由 http://rdgerrit.tp-link.com/c/access/bba/bba_3_0_platform/+/249967 引入问题，该提交在配置DEV2_ROUTER_V6FWD节点时会去获取对应的wan ipv6 address，从中计算出ipv6 prefix配置策略路由。在计算ipv6 prefix时，会对对应的wan ipv6 address的prefix length有限制，若prefix length大于等于128，则会返回错误。在某些线路下，若wan ipv6 address是通过IANA或IAPD获取，则prefix length会配置为128，这会导致配置策略路由时无法计算出对应的prefix，返回错误，最终导致配置DEV2_ROUTER_V6FWD节点失败，gateway没更新成功，页面显示没有gateway | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-017；在 Mnet/Vodafone 的 IA-NA/IA-PD /128 地址条件下检查默认路由、AFTR 封装通路及页面 gateway；区分前缀策略失败与实际默认路由失效。 | 纳入一级候选 | 关键字段一致 |
| 1291069 | VX231v(DE) 1.0_Phase 6 / SW:231.0.25（0.25.0 3.2.2 v606c.0 Build 260603 Rel.31797n） | （偶现一次）样机dslite拨号，注册ipv6 dyndns后，手动将拨号在dslite及双栈间来回切换，可能导致ddns状态机异常，无法注册，放置几分钟后自动注册成功 | （偶现一次）样机dslite拨号，注册ipv6 dyndns后，手动将拨号在dslite及双栈间来回切换，可能导致ddns状态机异常，无法注册，放置几分钟后自动注册成功 | 样机dslite拨号，注册ipv6 dyndns后，手动将拨号在dslite及双栈间来回切换，ddns可快速重新注册（历史期望；本轮对照规格） | 研发评论 c4：dslite拨号切换到ipv4，此时ddns内部仍使用dslite拨号传递的ipv6 dns server信息查询ddns服务器域名。但这时实际应该是用ipv4查询 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-018；保留注册 IPv6 DynDNS 后 DS-Lite↔双栈的原操作，同时单列评论确认的 DS-Lite→IPv4 路径；观察旧 DNSv6 清理、重解析、注册退出/重试，不把历史几分钟当恢复时限。 | 纳入一级候选 | 关键字段一致 |
| 1258487 | VX800v(DE) 1.0_Phase 6 / SW:800.0.18（0.18.0 3.2.2 v603c.0 Build 260329 Rel.18680n） | dslite拨号，注册DynDDNS、NO-IP等ddns失败 | dslite拨号，注册DynDDNS、NO-IP等ddns失败<br><br>双栈拨号注册NO-IP ddns正常 | dslite拨号，DynDDNS、NO-IP等ddns使用正常（历史期望；本轮对照规格） | 研发评论 c3：DDNS支持IPV6并未考虑Dslite拨号情况下更新IPv6地址的情况，缺少通过IPV6 DNSServer查询DDNS 服务器IP的过程 | 已有 / X2086163；无正文，不推断漏测原因 | BUG-019；在 DS-Lite 下分别登录 DynDNS/NO-IP，观察 DNSv6 上的 A/AAAA 查询、更新请求及权威解析结果；区分 DNS 传输地址族与业务记录地址族。 | 纳入一级候选 | 关键字段一致 |
| 1222427 | VX231v(DE) 1.0 Phase 5 / SW:231.0.23 （0.23.0 2.0.0 v606c.0 Build 260203 Rel.34824n） | wireguard vpnServer和tplinkDDNS联用<br>将DDNS域名解析成v4+v6地址<br>此时如果样机是dslite拨号只有v6 wanIP，VPN server会开在v6地址<br>导致VPN Client因为优先使用v4地址而连接样机VPN server失败 | 见步骤 | 客户端能够在样机dslite拨号时候使用v6地址进行VPN连接（历史期望；本轮对照规格） | 研发评论 c3：tplink ddns不支持ipv6，dslite线路下虽然能绑定域名，但是域名的地址是拨号线路的前端设备NAT出来的，并不是样机自身ip | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-020；在 TP-Link DDNS 联用 Wireguard VPN（服务端角色） 时记录真实 A/AAAA、客户端选路与可达性；历史 TP-Link DDNS IPv6 不支持结论只作版本风险，当前能力及 Phase7 状态待确认。 | 纳入一级候选 | 关键字段一致 |
| 1270949 | VX800v(DE) 1.0_Phase 6 / SW:800.0.18（0.18.0 3.2.2 v603c.0 Build 260427 Rel.42025n） | 1.样机vdsl接入，在vdsl接入下新建dslite wan，wan拨号成功后<br>2.新建adsl dslite拨号和再在ewan连接下新建一条dslite wan，ewan未接入，该wan连接不需要拨上号<br>3.手动切换default gateway为某条wan再切换成auto<br>4.这时候在lanPC nslookup域名，样机回复dns refused，不会转发该dns请求 | 样机回复dns refused，不会转发该dns请求，wan 口抓包没有dns报文发出 | 能够正常转发dns请求（历史期望；本轮对照规格） | 研发评论 c12：在phase6阶段适配的IPv6优化拨号逻辑(http://rdgerrit.tp-link.com/c/access/bba/bba_3_0_platform/+/182331)，在创建多条wan连接时，旧的wan连接并不会释放Ipv6地址，导致DNS_RELAY_FWD中的AAAA类节点并未将X_TP_CurrDNS6Server等节点清空，后续wan连接重新切换回来时，DNS_RELAY_FWD节点并未发生变化，因此无法写入到resolv.conf。手动修改DNS_RELAY_FWD中的X_TP_CurrDNS6Server并不会生效，因为对应的wan连接不需要重新拨号，所以无法更新对应的X_TP_CurrDNS6Server | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-021；按原 VDSL DS-Lite、未接入 ADSL/EWAN 多连接与手动网关→Auto 顺序，观察 LAN DNS 是否被 REFUSED、是否转发到当前 DNS；检查实际业务而非只看 DNS 节点值。 | 纳入一级候选 | 关键字段一致 |
| 1301612 | VX800v(DE) 1.0_Phase 6 / SW:800.0.21（0.21.0 3.2.2 v603c.0 Build 260623 Rel.28827n） | 1、样机接入Vodafone线路dslite拨号，拨号成功后，查看网络状态和internet灯 | 网络监测显示通过，internet灯不亮 | internet灯不亮（历史期望；本轮对照规格） | 研发评论 c3：wanconnd2模块在ping root dns时会指定接口，当样机的默认网关是dslite连接时，针对某些机型，比如VX800v，指定ipv6三层接口（如ppp0）去ping ipv4 ip，不会走dslite连接，导致ipv4 ping不通，internet灯不亮 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-022；Vodafone DS-Lite 成功后核对联网灯、检测目标地址族/绑定接口和客户端通流，验证避免用 IPv6 三层接口直接探测 IPv4 而误报。 | 纳入一级候选 | 关键字段一致 |
| 1300604 | VX800v(DE) 1.0_Phase 6 / SW:800.0.21（0.21.0 3.2.2 v603c.0 Build 260623 Rel.28827n） | Mnet DSLite线路下internet灯不亮 | Mnet DSLite线路下internet灯不亮 | Mnet DSLite线路下可获取到IPv6网关，Internet灯（历史期望；本轮对照规格） | 研发评论 c3：1.由 http://rdgerrit.tp-link.com/c/access/bba/bba_3_0_platform/+/249967<br>引入问题，该提交在配置DEV2_ROUTER_V6FWD节点时会去获取对应的wan ipv6 address，从中计算出ipv6<br>prefix配置策略路由。在计算ipv6 prefix时，会对对应的wan ipv6 address的prefix length有限制，若prefix<br>length大于等于128，则会返回错误。在某些线路下，若wan ipv6 address是通过IANA或IAPD获取，则prefix<br>length会配置为128，这会导致配置策略路由时无法计算出对应的prefix，返回错误，最终导致配置DEV2_ROUTER_V6FWD节点失败，gateway没更新成功，页面显示没有gateway，从而导致网络检测失败，internet灯不亮<br>2.wanconnd2模块在ping root dns时会指定接口，当样机的默认网关是dslite连接时，针对某些机型，比如VX800v，指定ipv6三层接口（如ppp0）去ping ipv4 ip，不会走dslite连接，导致ipv4 ping不通，internet灯不亮 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-023；在 Mnet /128 条件下核对联网灯、状态页和真实 IPv6/IPv4 业务，保留与纯探测接口错误不同的路由状态来源。 | 纳入一级候选 | 关键字段一致 |
| 1130638 | VX231v(DE) 1.0 / PTW:Carb_1.18.5.0_Build_20220506 | 1.VDSL接入删除所有wan，ewan删除所有wan后新建ewan pppoe untag wan，实际上是disconnect，将默认网关修改为auto<br>2.再新建vdsl dslite pppoe wan, vlan tag 7, dslite选择auto,basic页面查看联网检测<br>3.删除ewan的pppoe untag wan，basic页面查看联网检测 | 2.联网检测失败<br>3.联网检测成功 | 2.联网检测成功<br>3.联网检测成功（历史期望；本轮对照规格） | 研发评论 c3：由 http://rdgerrit.tp-link.com/c/access/bba/bba_3_0_platform/+/90282 引入问题，该提交修复了仅dual access secondary wan拨号上网，域名检测不过的问题，把pppoe连接的第二连接名与ipv4默认网关进行比较，若相同则用该连接进行域名检测，而Bug 1130638触发的场景中，ewan pppoe wan无第二连接，且由于拨上了dslite连接，样机无ipv4默认网关，页面会一直使用该pppoe连接进行域名检测 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-024；按先建断开的 EWAN PPPoE 再建 VDSL DS-Lite 的顺序，核对检测实际使用已连接的 DS-Lite 出口，不能因旧 PPPoE 条目存在而错误选路。 | 纳入一级候选 | 关键字段一致 |
| 1216583 | VX231v(DE) 1.0_Phase 6 / SW:231.0.22 （0.22.0 2.0.0 v606c.0 Build 251222 Rel.35366n） | 配测样机VX800v，PPPoE双栈拨号<br><br>样机拨号选用pppoe dslite<br><br>在lan-lan，lan-wan方向，ipv4+ipv6和udp+tcp上下行对wireguard vpn client进行测速 | VPN的endpoint使用ipv4进行连接时，在IPv4 UDP下行和IPv4上下行出现硬件加速，导致跑流失败<br><br>结果见附件 | dslite拨号，wg vpn client跑流正常（历史期望；本轮对照规格） | 研发评论 c4：1.芯片不能正常识别dslite封装后的wireguard报文，产生硬加速<br>2.wireguard配置的MTU错误，使得报文经过虚拟网卡加密后在wan侧转发时出现分片 | 已有 / X2027267；无正文，不推断漏测原因 | BUG-025；DS-Lite 下 VPN Client（WireGuard） 使用 IPv4 Endpoint，区分 IPv4 UDP 下行和双向流，观察加密报文、分片、吞吐及丢包；获取命中证据后才归因硬件加速，MTU 取当前路径测量值。 | 纳入一级候选 | 关键字段一致 |
| 1291549 | VX231v(DE) 1.0_Phase 6 / SW:231.0.26 (0.26.0 3.2.2 v606c.0 Build 260603 Rel.37945n) | 1、DUT dslite拨号，开启wireguard vpn server，导出配置，endpoint为其ipv6地址<br>2、SUT双栈拨号，lan侧windows pc双栈拨号，开启wireguard app，导入步骤1中的vpn配置，建立vpn连接<br>3、通过域名访问DUT的web页面，访问Youtube、Google、Tiktok、Speedtest等网站 | 2、建立成功，可以ping通DUT的lan ip及lan侧设备ip<br>3、可以成功访问，但加载速度很慢 | 3、可以成功访问，加载流畅（历史期望；本轮对照规格） | 研发评论 c3：VX231v dslite拨号作为Wireguard VPN Server，client访问tiktok等ipv4网站，出现硬件加速条目；供应商反馈hwnat的黑名单未适配IPv6，即之前只适配了ipv4，dslite，但是不能解释为什么之前跑纯IPv6时没有出现问题 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-026；Windows WG 客户端导入 DS-Lite Server 配置后访问 IPv4 站点，分别采集隧道、业务与加速计数，比较连接初期/持续传输；正式性能门限缺失时只记录测量。 | 纳入一级候选 | 关键字段一致 |
| 1282708 | VX800v(DE) 1.0_Phase 6 / SW:800.0.20（0.20.0 3.2.2 v603c.0 Build 260520 Rel.53777n） | 1 样机在桥接隧道下EWAN接入，拨号Vodafone线路，ds-lite VLAN7拨号。<br>2 注册语音账号，设置家长控制等，开启VPN Client。<br>3 另一台样机在远程前线环境，为DSL接入，拨号DT ADSL，双栈线路。<br>4 登录noip ddns，开启VPN Server，新建条目，并导入VPN Client样机中，连接成功，两边样机都显示connected。<br>5 在VPN Client样机中绑定有线客户端，nslookup 步骤4中的DDNS域名，可以查询到对应的IPv4和IPv6地址。<br>6 在VPN Server样机中开启remote ping，和remote management，此时在浏览器中访问域名和ping 域名，通了几分钟后，VPN Client样机就call trace 重启。 | 见测试步骤。 | 样机VPN 连接过程中，不应出现call trace现象。（历史期望；本轮对照规格） | 研发评论 c3：VX800v作为vpn client时存在硬件加速问题，通过ipv6访问vpn server引起 | 已有 / X2132338__vodafone_line_wg_vpn_dyndns5；无正文，不推断漏测原因 | BUG-027；保留 Vodafone DS-Lite Client→DT 双栈 Server、绑定有线终端并开启 remote ping/management 的原组合；观察握手、业务、日志和重启，当前加速适用性另确认。 | 纳入一级候选 | 关键字段一致 |
| 1281947 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1 (0.1.0 3.2.2 v614c.0 Build 260420 Rel.73721n) | 1、样机ds-lite拨号<br>2、客户端访问google、youtube等同时支持ipv4及ipv6的网站<br>3、客户端访问tiktok、bilibili等纯ipv4网站<br>4、串口输入echo 7 > /proc/tc3162/hwnat_off关闭硬件加速后，客户端访问tiktok、bilibili等纯ipv4网站 | 2、可以访问，网页正常加载<br>3、纯ipv4网站资源无法加载，串口输入hw_nat -g查看硬件加速条目，存在如下打印，其中2a01:41e1:ffff:cafe:face:0:0:22为不存在的ipv6地址<br>[ 5482.936429] DS-Lite= 6844 : 23.207.210.81:443->192.168.1.2:50985 (2a01:41e3:4000:0:0:0:1:42ac -> 2a01:41e1:ffff:cafe:face:0:0:22) (INFO2:0x407fe624)<br>4、可以访问，网页正常加载 | 3、可以访问，网页正常加载（历史期望；本轮对照规格） | 研发评论 c3：WAN to LAN 的报文bridge_flag被置为1，在hwnat中ttl被指为0，ttl 在L2 桥接模式下是对的，但DS-Lite下行entry的pkt_type=3，是三层转发，对于L3/tunnel ttl=0等价于“未配置合法的ttl”，硬件视为entry不一致，会被丢弃，所以学到硬件加速之后就断流fail了 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-028；针对 IPv4 网站往返流核对下行 TTL 和首次/学习后的业务变化，采集加速证据区分 L2 标记误用与一般路由失败；不能仅凭公网抓包断言内部 bridge_flag。 | 纳入一级候选 | 关键字段一致 |
| 666952 | VX231v(DE) 1.0 / SW:0.9.0 2.0.0 v606c.0 Build 220907 Rel.33759n | 1.样机恢复出厂；<br>2.Server开启IPv6 Server以及AFTR；<br>3.DUT建立DS-Lite拨号连接；<br>4.LAN端持续发送IP包总长度大于1773的逆序分片icmp request包 | 一段时间后DUT Crash重启，串口有CallTrace打印 | DUT正常处理逆序分片报文，完成重组与转发，LAN PC抓包能够抓到Server回复的ICMP REPLY（历史期望；本轮对照规格） | 研发评论 c3：如果被转发的分片的第一片最后到达，会导致在skb无法真正的释放而是放回缓冲池，函数skbmgr_alloc_skb2k()/skbmgr_alloc_skb4k()从缓冲池取Skb后，会根据Skb<br>truesize重新计算skb_share_info的指针位置并对其所指向的dataref之前的数据进行重置。由于分片重组后Skb的truesize超过了分片重组前Alloc<br>Skb的大小，根据新的truesize计算出skb_share_info并对其进行重置就发生了越界访问。当这块越界访问的区域被其他程序使用到时，就会发生Crash并导致重启 | 已有 / M756420__ip_fragment_forward_support_in_reverse_order_dslite；无正文，不推断漏测原因 | BUG-029；保留首片最后到达的独立时序，观察正确重组、资源回收、管理面和 VPN/Voice 持续业务，异常解除后核对恢复；持续窗口与负载待正式定义。 | 纳入一级候选 | 关键字段一致 |
| 666946 | VX231v(DE) 1.0 / SW:0.9.0 2.0.0 v606c.0 Build 220907 Rel.33759n | 1.onboarding样机选择dslite拨号；<br>2.开启IPv6选择动态IP+无状态，lan端选择ND Proxy；<br>3.lan pc通过ping -l发送长度大于1500的ipv4数据包；<br>4.server端抓包查看样机转发ping包的分片情况。 | 数据包在IPv4层进行分片 | 数据包在IPv6层进行分片（历史期望；本轮对照规格） | 研发评论 c3：由于随带会先经过IPv4层的处理，当报文经过IPv4时会被先分片 | 已有 / IM591859__ds_lite_func_mtu；无正文，不推断漏测原因 | BUG-030；按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。 | 纳入一级候选 | 关键字段一致 |
| 519703 | Archer VR2100v(DE)_1.0 / SW:1.3.0 0.9.1 v009e.0 Build 210719 Rel.68785n | 1.onboarding样机选择dslite拨号；<br>2.开启IPv6选择动态IP+无状态，lan端选择ND Proxy；<br>3.lan pc通过ping -l发送长度大于1500的ipv4数据包；<br>4.server端抓包查看样机转发ping包的分片情况。 | 数据包在IPv4层进行分片 | 数据包在IPv6层进行分片（历史期望；本轮对照规格） | 研发评论 c3：由于随带会先经过IPv4层的处理，当报文经过IPv4时会被先分片 | 已有 / IM591859__ds_lite_func_mtu；无正文，不推断漏测原因 | BUG-031；按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。 | 纳入一级候选 | 关键字段一致 |
| 769395 | VX231v(DE) 1.0 / SW:0.9.0 2.0.0 v606c.0 Build 221020 Rel.38368n_Beta | 1、VX231v使用PPPoE拨号并勾选IPv6<br>2、选择IPv6 tunnel并选择DS-Lite | PPPoE拨号状态变为connected，但部分网站访问不了 | PPPoE拨号状态变为connected，并且能访问各种网站，例如（历史期望；本轮对照规格） | 研发评论 c4：DSLite情况下，没有设置对应的MSS调整规则，导致MSS不匹配，从而无法访问部分网站 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-032；在 Purtel 原失败路径及当前 MTU 条件下比较 TCP SYN MSS、小包与大响应，核对 PMTU 通知及数据完成，不能将某个历史 MSS 写成固定规格。 | 纳入一级候选 | 关键字段一致 |
| 1301704 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1_Beta (0.1.0 3.2.2 v614c.0 Build 260611 Rel.63767n_Beta) | 搭配vdf dslite line, speedtest页面报错 | 搭配vdf dslite line, speedtest页面报错 | 搭配vdf dslite line可正常speedtest（历史期望；本轮对照规格） | 研发评论 c3：方案不支持 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-033；输入报告记载该功能被隐藏且方案不支持；本轮不以可测速作为预期，留待确认当前可见性及范围。 | 范围外保留 | 关键字段一致 |
| 1328050 | VB435v(DE) 1.0 / SW:435.0.2 (Cloud Version: 0.2.0 3.2.2 v613a.0 Build 260806 Rel.45213n) | 1、样机配置GPON PPPoE DSLite拨号成功，通过www.voip.com域名注册语音号码100，协议选择IPv4。（结果1）<br>2、将协议修改为IPv6。（结果2） | 结果1：注册失败，Server为抓到语音域名的DNS SRV请求或者DNS A请求，无sip报文<br>结果2：语音注册成功 | 结果1、2：语音注册成功（历史期望；本轮对照规格） | 研发评论 c3：第一、二个提交中未考虑dslite拨号只有IPv6地址，但也可以用IPv4注册语音账号的情况。dslite拨号情况下用IPv4注册时，voice_updateBoundWanInfo函数中判断dslite接口IPv4是down的，会直接返回，无法触发pjsua重启，导致语音账号无法注册 | 无需后补 / 未给出ID；无正文，不推断漏测原因 | BUG-034；DS-Lite 已获得 IPv6 且 IPv4 可经 AFTR 出网，选择 IPv4 语音注册；观察 REGISTER/响应、账号状态与实际通话，不能因为 WAN 无原生 IPv4 就阻止注册。 | 纳入一级候选 | 关键字段一致 |
| 1313990 | VB435v(DE) 1.0 / SW:435.0.2(Cloud Version: 0.2.0 3.2.2 v613a.0 Build 260717 Rel.69608n) | 1 样机在vodafone线路下EWAN接入，dslite拨号成功。<br>2 新建vodafone profile注册语音账号，默认IPv6注册。 | 无法注册成功语音。 | dslite线路下应能正常注册语音账号。（历史期望；本轮对照规格） | 研发评论 c4：第一个提交中只考虑了接口的IPv4是否UP的情况，未考虑IPv6是否UP，在拨号只有IPv6地址的情况下，会导致语音拿不到IP地址，pjsip进程未能正常启动 | 已有 / X2112287__remote_test_ux_de_experience；无正文，不推断漏测原因 | BUG-035；Vodafone DS-Lite 对照双栈，选择 IPv6 语音注册；观察源地址、接口 UP 事件、REGISTER 与账号状态，和 IPv4 SIP 独立判定。 | 纳入一级候选 | 关键字段一致 |
| 1308217 | VB435v(DE) 1.0 / SW:435.0.2 (Cloud Version: 0.2.0 3.2.2 v613a.0 Build 260707 Rel.61951n) | 1 样机从O2双栈切换至vodafone dslite线路，仅操作更换EWAN网线，和修改原WAN连接成dslite以及账密内容。<br>2 注册vodafone profile语音账号，ipv6。 | 未注册成功，放置两个小时后，样机的var目录中出现较多pjsua core dump文件，且内存仅剩7兆多。 | 样机语音注册正常，内存正常。（历史期望；本轮对照规格） | 研发评论 c3：切换接口时没有判断接口是否UP，导致拿到错误的ipv4地址，触发assert，导致进程崩溃 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-036；O2 双栈切 Vodafone DS-Lite 后新增 Vodafone Voice Profile，核对旧接口清理、新地址绑定与注册失败退出；检查 pjsua/core/内存走势，历史两小时/7MB不作验收门限。 | 纳入一级候选 | 关键字段一致 |
| 1206755 | VX231v(DE) 1.0_Phase 6 / SW:231.0.22 （0.22.0 2.0.0 v606c.0 Build 251222 Rel.35366n） | 样机pppoe dslite拨号，使用ipv4注册语音号码100<br>minisip显示注册过来的样机的ip为10.0.0.40<br>server软电话使用ipv4注册语音号码888<br>100呼叫888 | 接听后软电话能听到样机端声音，样机端无法听到软电话的声音<br>抓包发现样机发出的invite报文connection address字段值为192.168.1.1<br>minisip默认不开启转发媒体流，导致RTP流被发送至192.168.1.1<br>开启后媒体流转发后，RTP发送地址变成10.0.0.40，通话正常<br>抓包见附件 | 样机dslite拨号，在minisip的默认配置下能够发送RTP流至正确ip（历史期望；本轮对照规格） | 研发评论 c4：contact更新了而SDP中的IP地址没有更新，会导致语音单通的问题 | 已有 / X1329407；无正文，不推断漏测原因 | BUG-037；DS-Lite 下 IPv4 SIP 注册，minisip 关闭媒体转发时核对 Contact/SDP 地址和双向 RTP；与开启媒体转发对照，避免注册成功但单通。 | 纳入一级候选 | 关键字段一致 |
| 1238879 | VX800v(DE) 1.0_Phase 6 / SW:800.0.18（0.18.0 3.2.2 v603c.0 Build 260212 Rel.52190n） | 1 样机dslite拨号成功后，开启所有usb sharing方式。 | dslite 拨号时，usb sharing中的internet方式ip均显示0.0.0.0，无法访问。 | 显示ipv6地址，并能成功通过internet方式访问USB。（历史期望；本轮对照规格） | 研发评论 c4：USB未支持ipv6 | 已有 / X1507854__dslite_usb_check；无正文，不推断漏测原因 | BUG-038；USB 远端访问属于本轮 VPN/DDNS/Voice 以外服务；旧固件不支持 IPv6 的结论不能推定本轮支持，保留扩展项。 | 范围外保留 | 关键字段一致 |
| 1122286 | VX231v(DE) 1.0 / SW:231.0.21 （0.21.0 2.0.0 v606c.0 Build 250830 Rel.30987n） | openvpn不支持ipv6，ipv6单栈及ds-lite拨号下，导出openvpn配置时页面卡住，无法自动刷新 | openvpn不支持ipv6，ipv6单栈及ds-lite拨号下，导出openvpn配置时页面卡住，无法自动刷新 | openvpn支持ipv6，ipv6单栈及ds-lite拨号下，可正常导出openvpn配置（历史期望；本轮对照规格） | 研发评论 c6：openvpn不支持IPv6 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-039；核对本轮 OpenVPN IPv6 能力声明；支持时实际导出并导入连接，不支持时按正式定义拒绝且页面可恢复；历史不支持不推广到 BBA3.3.0。 | 纳入一级候选 | 关键字段一致 |
| 1191459 | VX231v(DE) 1.0_Phase 6 / SW:231.0.22 （0.22.0 2.0.0 v606c.0 Build 251222 Rel.35366n） | 1、样机ds-lite拨号，，开启openvpn，Service Type选择ipv6，export证书 | 一直显示exporting，无法导出证书； | 能成功导出证书（历史期望；本轮对照规格） | 研发评论 c4：1、增加IPv6功能时，异步获取DEV2_ROUTER_V6FWD成功后，调用cbOnWanDataReady和cbOnAllDataReady进行解锁，这2个函数在定义时已设定锁的次数、每次调用回调函数均会进行一次解锁，新增功能时，仅调用了解锁函数、未同步增加锁的次数，导致解锁的次数大于锁实际需要次数，造成页面卡死。<br>2、未考虑IPv6单栈的情况，IPv6单栈时，wanConn.connStatusV4 == DMVS_CONNECTING 成立，导致样机页面每隔1s超时并重新进入相同逻辑，样机页面Export按钮处一直显示转圈，但无文件导出。 | 已有 / X2038744__de_phase6_openvpn_support_ipv6；无正文，不推断漏测原因 | BUG-040；DS-Lite 选择 IPv6 后导出，核对下载完成、exporting 退出与页面可继续操作；保留异步锁和地址族状态判断两类历史机制，等待上限需当前规格。 | 纳入一级候选 | 关键字段一致 |
| 1191437 | VX231v(DE) 1.0_Phase 6 / SW:231.0.22 （0.22.0 2.0.0 v606c.0 Build 251222 Rel.35366n） | 1、样机ds-lite拨号，，开启openvpn，Service Type选择ipv4，export证书； | export证书时页面弹窗报错不能关掉无法页面卡顿，需要刷新网页 | export证书时页面弹窗报错，预期能正常关掉，继续访问样机其它页面；（历史期望；本轮对照规格） | 研发评论 c4：1、增加IPv6功能时，异步获取DEV2_ROUTER_V6FWD成功后，调用cbOnWanDataReady和cbOnAllDataReady进行解锁，这2个函数在定义时已设定锁的次数、每次调用回调函数均会进行一次解锁，新增功能时，仅调用了解锁函数、未同步增加锁的次数，导致解锁的次数大于锁实际需要次数，造成页面卡死。 | 已有 / X2038744__de_phase6_openvpn_support_ipv6；无正文，不推断漏测原因 | BUG-041；DS-Lite 选择 IPv4 服务导出，区分有效配置与不支持组合，检查错误弹窗可关闭、页面不挂起、后续合法导出可完成；不将 IPv4 入站可达作必然期望。 | 纳入一级候选 | 关键字段一致 |
| 1304148 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1_Beta (0.1.0 3.2.2 v614c.0 Build 260611 Rel.63767n_Beta) | vodafone Dslite Wireguard VPN server配置文件导入电脑客户端能正常连接，但是无法打开部分网页 | vodafone Dslite Wireguard VPN server配置文件导入电脑客户端能正常连接，但是无法打开部分网页 | vodafone Dslite Wireguard VPN server配置文件导入电脑客户端能正常连接，客户端能正常上网打开网页（历史期望；本轮对照规格） | 研发评论 c4：VB235v建立Wireguard VPN后，IPv6的流量没有被wg加密，跟进发现是IPv6的策略路由添加失败，原因是CONFIG_IPV6_MULTIPLE_TABLES未开启，不能支持IPv6多路由表。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-042；在配置可导入且握手完成后单独访问 IPv6 资源，核对内层 IPv6 进入 WG、策略路由和密文外层；最新 c4 指向多路由表能力，和报告的硬件加速猜测分开。 | 纳入一级候选 | 关键字段一致 |
| 1116519 | VX231v(DE) 1.0 / SW:231.0.21 （0.21.0 2.0.0 v606c.0 Build 250817 Rel.40246n） | 1.样机pppoe dual stack拨号，打开wg vpn或者openVPN，尝试导出配置文件<br>2.样机pppoe dslite拨号，打开wg vpn或者openVPN，尝试导出配置文件<br>3.样机单栈ipv6拨号，打开wg vpn或者openVPN，尝试导出配置文件 | 1.能够导出<br>2.不能导出，提示<br>Error code: 102211<br>Wan not connected, you have to download/share wireguard vpn client conf or change your current wireguad vpn client conf when wan is connected.<br>3.不能导出，同2 | dslite或者单v6拨号，Wireguard VPN和openVPN正常导出配置（历史期望；本轮对照规格） | 研发评论 c3：Wireguard<br>VPN新增的DDNS联动功能中，只实现了对ipv4地址拨号成功与否的判断，导致单IPv6拨号或者dslite拨号时，误认为当前未拨号成功，无法导出配置 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-043；DS-Lite/单 IPv6 已连接时导出 WG/OpenVPN，核对页面不以 IPv4 未连接误报断网；同时检查文件实际有有效 Endpoint。 | 纳入一级候选 | 关键字段一致 |
| 1289686 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1 (0.1.0 3.2.2 v614c.0 Build 260604 Rel.74231n) | 1 样机在Vodafone线路下ds-lite拨号成功，开启VPN Server，新建条目后导出。<br>2 另一台样机在DT线路下双栈拨号，开启VPN Client，导入配置文件后连接。 | 连接显示connected，但是VPN-Client样机的endpoint显示为空，绑定客户端后无法上网 | 应能正常显示连接endpoint。（历史期望；本轮对照规格） | 研发评论 c4：设备作为VPN<br>client，导入的配置endpoint为DDNS域名时，上层wgtool会查询ddns域名对应的ip地址。由于server是双栈拨号，wgtool优先获得域名的ipv6地址，后续所有交互报文经wg加密后均封装成ipv6报文交互，由于存在硬件加速导致报文无法正常通过隧道加解密 | 已有 / X2132338__vodafone_line_wg_vpn_dyndns5；无正文，不推断漏测原因 | BUG-044；保留 Vodafone DS-Lite Server→DT 双栈设备 Client 的导入条件，分别核对 Endpoint 显示、解析得到地址族及绑定终端通流；标题与 c4 角色描述不一致，原始两种方向待确认。 | 纳入一级候选 | 关键字段一致 |
| 1297394 | VX800v(DE) 1.0_Phase 6 / SW:800.0.21（0.21.0 3.2.2 v603c.0 Build 260623 Rel.28827n） | 1 样机在桥接隧道下EWAN接入，拨号Vodafone线路，ds-lite VLAN7拨号。<br>2 注册语音账号，设置家长控制等，开启VPN Client。<br>3 样机在桥接隧道下EWAN接入，拨号o2线路， VLAN7 双栈拨号。<br>4 登录noip ddns，开启VPN Server，新建条目，并导入VPN Client样机中，连接成功，两边样机都显示connected。<br>5 在VPN Client样机中绑定有线客户端，nslookup 步骤4中的DDNS域名以及youtube，可以查询到对应的IPv4和IPv6地址。 | nslookup域名返回request time out，浏览网页正常 | nslookup域名能正常返回（历史期望；本轮对照规格） | 研发评论 c4：pc使用本地链路地址fe80发起dns请求，在PREROUTING链DNAT到VPN的地址fd80:ec75:c0b:a3f8::a，路由之后在ip6_forward函数检查源地址为本地链路地址后丢包。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-045；按 Vodafone DS-Lite Client→O2 Server 并绑定有线终端，触发原 fe80 源 DNS 请求，核对中继/源地址处理避免把链路本地源跨路由转发；观察两端 DNS 应答。 | 纳入一级候选 | 关键字段一致 |
| 1222418 | VX231v(DE) 1.0 Phase 5 / SW:231.0.23 （0.23.0 2.0.0 v606c.0 Build 260203 Rel.34824n） | 陪测样机pppoe双栈拨号，开启wg vpn server<br>1.样机pppoe dslite拨号，vpn client的endpoint填写ipv4地址，连接vpn<br>2.将lan侧PC加入device list中，使用chariot跑流UDP或者TCP<br>   src:192.168.1.100 dst:192.168.0.100<br>   src:192.168.1.100 dst:30.0.0.10(wan侧server地址)<br>3.wan口抓包 | 1.IPv4跑流失败<br>串口信息，有硬件加速条目<br>~ # hw_nat -g<br>Total Entry Count = 2<br>DS-Lite= 2694 : 192.168.1.104:57430->192.168.0.100:56429 (2020:0:0:0:0:0:0:16e -> 2040:0:0:0:0:0:0:2) (INFO2:0x00fff070)<br>DS-Lite= 2736 : 192.168.1.104:57429->192.168.0.100:56430 (2020:0:0:0:0:0:0:16e -> 2040:0:0:0:0:0:0:2) (INFO2:0x00fff070)<br>wan口抓包，发现数据流会直接被样机转走，不经过vpnClient接口处理<br>2.环境不变，IPv6能跑流<br>3.改变vpnClient的endpoint为陪测样机的IPv6地址，IPv4和IPv6跑流都无问题 | dslite拨号时候UDP和TCP数据流正常（历史期望；本轮对照规格） | 研发评论 c3：1.芯片不能正常识别dslite封装后的wireguard报文，产生硬加速<br>2.wireguard配置的MTU错误，使得报文经过虚拟网卡加密后在wan侧转发时出现分片 | 已有 / X2027021；无正文，不推断漏测原因 | BUG-046；在原 DS-Lite IPv4 Endpoint 条件下分别发 TCP/UDP，区分握手成功、实际数据、分片与加速学习，保留 TCP 和 UDP 判据，不以1216583的 UDP结果替代。 | 纳入一级候选 | 关键字段一致 |
| 1221137 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1 (0.1.0 3.2.2 v614c.0 Build 260112 Rel.44228n) | 配测样机VX800v，PPPoE双栈拨号<br><br>样机拨号选用pppoe dslite<br><br>在lan-lan，lan-wan方向，ipv4+ipv6和udp+tcp上下行对wireguard vpn client进行测速 | VPN的endpoint使用ipv4进行连接时，在IPv4 UDP下行和IPv4上下行出现硬件加速，导致跑流失败<br><br>结果见附件 | dslite拨号，wg vpn client跑流正常（历史期望；本轮对照规格） | 研发评论 c8：设备作为VPN client，导入的配置endpoint为DDNS域名时，上层wgtool会查询ddns域名对应的ip地址。由于server是双栈拨号，wgtool优先获得域名的ipv6地址，后续所有交互报文经wg加密后均封装成ipv6报文交互，由于存在硬件加速导致报文无法正常通过隧道加解密 | 已有 / X2027267；无正文，不推断漏测原因 | BUG-047；保留原 IPv4 Endpoint 标题条件，同时独立核对最新评论中域名优选 IPv6 外层的路径；两种外层均检查实际加解密与持续通流，角色/根因变更需 R1 裁定。 | 纳入一级候选 | 关键字段一致 |
| 1289687 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.1 (0.1.0 3.2.2 v614c.0 Build 260604 Rel.74231n) | 1 样机在Vodafone线路下DS-Lite拨号并开启VPN Client。<br>2 陪测样机在DT线路下双栈拨号，开启VPN Server并新建条目。<br>3 导入VPN Client，建立连接成功。<br>4 绑定一台有线客户端进Client List，有线客户端进行上网操作。 | IPv6报文未正常通过VPN加密，无法正常访问外网 | 建立VPN 连接后，IPv4或v6应能正常访问外网。（历史期望；本轮对照规格） | 研发评论 c3：设备作为VPN<br>client，导入的配置endpoint为DDNS域名时，上层wgtool会查询ddns域名对应的ip地址。由于server是双栈拨号，wgtool优先获得域名的ipv6地址，后续所有交互报文经wg加密后均封装成ipv6报文交互，由于存在硬件加速导致报文无法正常通过隧道加解密 | 已有 / X2135309__de1und1_line_wg_vpn_tplinkddns5；无正文，不推断漏测原因 | BUG-048；在 DS-Lite/双栈 Client 导入配置并连接后发送 IPv6 业务，核对实际走 VPN、对端解密和返回；分开外层 IPv6 与内层 IPv6，不能凭 Connected 判通过。 | 纳入一级候选 | 关键字段一致 |
| 1302068 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.2 (0.2.0 3.2.2 v614c.0 Build 260703 Rel.6480n) | 1 样机在dt线路下双栈拨号，开启VPN Client。<br>2 陪测样机在1&1线路下pppoe双栈拨号，开启OpenVPN Server选择ipv6，Internet and Home Network。<br>3 导入到VPN Client样机中。<br>4 VPN Client绑定一台有线客户端作为device list。<br>5 客户端进行上网，访问vpn server 的DDNS域名等操作。 | 绑定前该客户端可正常上网，绑定后无法上网 | 绑定前该客户端可正常上网，绑定后能正常上网（历史期望；本轮对照规格） | 研发评论 c3：1、openvpn client针对IPv6 dns报文的dnat规则缺失。<br>openvpn server 在Vodafon线路下dslite拨号，属于ipv6单栈拨号，只有ipv6地址可通行<br>openvpn client设备在1&1线路下双栈拨号<br>因openvpn server选择了internet模式，openvpn client与openvpn server成功建立ipv6<br>openvpn隧道后，会推送ipv4和ipv6 dns信息给openvpn client，openvpn<br>client会将lanPc的dns请求通过隧道转到openvpn server侧，由openvpn server侧转发或完成dns response；<br>因openvpn server侧只有ipv6拨号，只有ipv6 dns地址可正常通行；而openvpn client未添加ipv6<br>dnat规则转成server推送的dns配置地址，导致lanPc的dns请求报文经过client后直接通过隧道转给openvpn<br>server，此时src地址是client的虚拟ipv6地址，dst地址是openvpn client设备拿到的dns地址，openvpn<br>server收到此报文后，因src地址是虚拟地址、非全局链路地址，无法转发到wan侧（就算成功转发，因为src地址是虚拟地址，response报文也无法成功返回）<br>2、OpenVPN Client的IPv6隧道报文（src地址为tunc<br>IPv6虚拟地址）无法转发到tunc接口，CD_Router_Rule规则在FORWARD链拦截了。<br>VX800v的IPv6 filter FORWARD<br>CD_ROUTER_RULE自定义链上有规则：拦截所有src地址为非global的IPv6报文泄露到Internet，OpenVPN<br>Client报文的FORWARD放行规则在CD_ROUTER_RULE之后，导致被拦截。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-049；DT 双栈 Client→DS-Lite OpenVPN Server 建连前后绑定有线终端，核对推送的 DNSv4/DNSv6、DNS 重定向及完整网页；正文不同 ISP/角色描述保留不一致。 | 纳入一级候选 | 关键字段一致 |
| 1052943 | VX800v(DE) 1.0 / SW:0.10.0 3.0.0 v603c.0 Build 250430 Rel.32033n | server设置域名解析：acs.fortest.com   A   10.0.0.100<br>                    acs.fortest.com   AAAA   2010::100<br>样机dslite拨号，使用域名注册acs，get根节点<br>样机双栈拨号，使用域名注册acs，get根节点 | 1.样机注册ACS后上报的connectionRequestURL为空，无法get根节点<br>2.双栈拨号，上报的connectionRequestURL为ipv4地址 | 1.dslite拨号能够正常上报connectionRequestURL（ipv6），正常get根节点<br>2.双栈拨号，上报的connectionRequestURL为ipv6地址（历史期望；本轮对照规格） | 研发评论 c5：> DUT连接ACS，上报的URL默认通过接口的IPV4地址再次填充（或修改）<br>> <br>> | 已有 / X1376800；无正文，不推断漏测原因 | BUG-050；CWMP 上报属于范围外远程管理，保留对地址族共性风险的参考，不生成本轮执行目标。 | 范围外保留 | 关键字段一致 |
| 922410 | VX800v(DE) 1.0 / SW:0.8.0 3.0.0 v603c.0 Build 240823 Rel.28351n | 1、dslite拨号（见附件），cwmp设置为tr098, CPEID选择为lan mac<br>2、尝试注册acs,（结果1：ACS无法发现样机）<br>3、切换为dual stack拨号，样机可以注册到ACS | 结果1：ACS无法发现样机 | DSLite拨号下，ACS注册无异常（历史期望；本轮对照规格） | 研发评论 c3：cwmp_startConnect时创建了socket后，会获取socket绑定的IPv6地址，通过inet_ntop转成字符形式，然后再根据得到的字符形式IPv6地址通过rdp_getSpecifiedObj去匹配DEV2_IP_INTF_V6ADDR，匹配到后设置pUserData->outPath->oid=OID_DEV2_IP_INTF_V6ADDR。出现问题时，DEV2_IP_INTF_V6ADDR的IPAddress为全写形式，如'2001:0001:0004:0000:b191:2d1a:8611:8d4d'，连接acs时通过inet_ntop转换得到的v6地址是简写形式，如'2001:1:4:0:b191:2d1a:8611:8d4d'，所以匹配不到DEV2_IP_INTF_V6ADDR，pUserData->outPath->oid未设置为OID_DEV2_IP_INTF_V6ADDR，pUserData->outPath->oid仍为0，后续流程中检查到pUserData->outPath->oid=0，则会结束连接，因此样机通过ipv6连不上ACS。 | 已有 / X1469669__de_feedback_dslite_acs_register；无正文，不推断漏测原因 | BUG-051；ACS/CWMP 历史地址压缩格式比较属于范围外兼容风险，保留证据与扩展建议。 | 范围外保留 | 关键字段一致 |
| 1304373 | TP-LinkBox 7(DE) 1.0【原：VB235v(DE) 1.0】 / SW:235.0.2 (0.2.0 3.2.2 v614c.0 Build 260703 Rel.6480n) | vodafone DSLite拨号下，样机完成拨号后，未主动更新样机时间，在Time页面点击Get time from internet后，时间正常 | vodafone DSLite拨号下，样机完成拨号后，未主动更新样机时间，在Time页面点击Get time from internet后，时间正常 | vodafone DSLite拨号下，样机完成拨号后，会主动更新样机时间（历史期望；本轮对照规格） | 研发评论 c5：Bug 1290793关联问题<br>由 http://rdgerrit.tp-link.com/c/access/bba/bba_3_0_platform/+/249967 引入问题，该提交在配置DEV2_ROUTER_V6FWD节点时会去获取对应的wan ipv6 address，从中计算出ipv6 prefix配置策略路由。在计算ipv6 prefix时，会对对应的wan ipv6 address的prefix length有限制，若prefix length大于等于128，则会返回错误。在某些线路下，若wan ipv6 address是通过IANA或IAPD获取，则prefix length会配置为128，这会导致配置策略路由时无法计算出对应的prefix，返回错误，最终导致配置DEV2_ROUTER_V6FWD节点失败，gateway没更新成功，页面显示没有gateway | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-052；Vodafone DS-Lite 上线时不手动点击同步，记录默认路由、自动 NTP 与证书/日志时间；再对照手动同步，不能用手动成功掩盖上线事件漏触发。 | 纳入一级候选 | 关键字段一致 |
| 766761 | VX231v(DE) 1.0 / SW:0.10.0 2.0.0 v606c.0 Build 230702 Rel.47339n | 1.样机IPv6拨号，开启Tunnel，选择DS-Lite，接入外线<br>2.点击System Tools-Time Settings，查看样机系统时间 | 样机系统时间没有与NTP服务器同步 | 样机系统时间能够与NTP服务器同步（历史期望；本轮对照规格） | 研发评论 c3：DS-Lite拨号时，WAN侧是IPv6单栈，对于LAN侧和样机本身的DNS查询都需要通过DNSv6进行查询，所以导致<br>ntp无法解析ntp server的ip地址 | 已有 / X546849__ipv6_wan_ds_lite_ntp_auto_sync；无正文，不推断漏测原因 | BUG-053；在 DS-Lite 下使用域名 NTP Server，抓取 DNSv6 查询和 NTP 请求/响应，区分与已知 IP NTP 的路径；同步时间窗口按正式要求确认。 | 纳入一级候选 | 关键字段一致 |
| 669977 | VX231v(DE) 1.0 / SW:0.9.0 2.0.0 v606c.0 Build 220914 Rel.70496n | 1、样机恢复出厂设置，选择IPv6 tunnel，进行DS-Lite拨号，配置类型选择Auto，点击保存（结果1） | 结果1：样机根据AFTR字段自动识别成双栈，IPv4获取不到地址，尝试重新拨号多次后，此时频繁擦写flash，导致样机管理页面无法加载 | 结果1：样机根据AFTR字段自动识别成双栈，成功获取IPv4地址（历史期望；本轮对照规格） | 研发评论 c4：添加DSLite和双栈自适应时，每次收到DHCPv6的上报都会配置DSLite节点和IP_INTF，保存flash，导致DHCPv6进行反复的拨号，如此反复。 | 无 / 未给出ID；无正文，不推断漏测原因 | BUG-054；DS-Lite/双栈自适应收到重复相同 DHCPv6 上报时，核对模式不反复切换、拨号稳定和管理面可用；flash 写入需专门计数能力，不能仅由页面响应推出。 | 纳入一级候选 | 关键字段一致 |
| 667853 | VX800v(EU1)_1.0 / SW:0.1.0 3.0.0 v603c.0 Build 220915 Rel.4974n_Beta | 1.样机恢复出厂，添加一条DSL PPPoE连接，设置DS-Lite隧道，等待拨号成功<br>2.ping Server的IPv4地址，查看结果（结果1）<br>3.ping 192.0.0.2，查看结果（结果2） | 结果1：可以ping通<br>结果2：无法ping通，说明样机作为B4，没有将192.0.0.2设置为自身的WAN端IP地址 | 结果1：可以ping通<br>结果2：可以ping通（历史期望；本轮对照规格） | 研发评论 c3：dslite接口缺少协议RFC-6333建议的周知地址192.0.0.2 | 已有 / X546850__ipv6_wan_ds_lite_wan_slaac_when_server_unreachable；无正文，不推断漏测原因 | BUG-055；DS-Lite 就绪后检查本地客户端对 192.0.0.2 的诊断能力，并与 RFC6333 §5.7 约束主体对照；不把该地址或抓包示例当作公网地址。 | 纳入一级候选 | 关键字段一致 |


所有历史用例ID均只有索引，不能凭“已有”或“无”字段判定漏测机制。报告中的X2138464、X2200473、X2214482等点评仅按邮件原文保留，后续表格修订过的ID单独查证。

## 一级候选与证据

| 候选 | 测试点 | 测试思想 | 来源与具体位置 | 覆盖单元 | 未知项 |
| --- | --- | --- | --- | --- | --- |
| BUG-001 | IPv6 Endpoint 方括号与配置可解析性 | DS-Lite 已连接且未绑定 DDNS，从 Tether 导出配置/二维码，核对 IPv6 主体用方括号包围，导入实际客户端并完成握手；区别 Web 与 App 路径。 | SRC-031: input/02_Buglist/Bugzilla_1293965.json / fields.重现步骤；form-data sections[bugs] row=a5e98cdf6227486f9506d8d2a7bdd364；SRC-031: input/02_Buglist/Bugzilla_1293965.json / comments.c3 / 2026-06-24 15:01:43 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-002 | IPv6 Endpoint 端口解析与空 WAN 地址处理 | 在未绑定 DDNS 的 DS-Lite/单 IPv6 下导出配置；对比 Web、App 文件与二维码中的完整 IPv6 和端口，WAN 地址为空时不得沿用无效地址；以实际导入/握手及当前规格判定。 | SRC-030: input/02_Buglist/Bugzilla_1292838.json / fields.重现步骤；form-data sections[bugs] row=6723e50ff34b4bb08efed50fbc5bfa9c；SRC-030: input/02_Buglist/Bugzilla_1292838.json / comments.c7 / 2026-07-09 10:26:17 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-003 | TR369 外联地址族分支 | TR369 WebSocket 与 MQTT 属于范围外外联服务回归，保留问题与证据供扩展决策，本轮不扩大成全 TR369 测试。 | SRC-045: input/02_Buglist/Bugzilla_1356639.json / fields.重现步骤；form-data sections[bugs] row=de30be9f7fdb424e9592d64578ebe566；SRC-045: input/02_Buglist/Bugzilla_1356639.json / comments.c5 / 2026-10-22 14:20:23 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-004 | WAN 已有 IPv6 而 DNS 尚未就绪时的引导判定 | 按原 M-net QS、Auto Addressing Type 条件制造先获得 IPv6 后获得 DNS 的顺序，分别观察业务就绪与 QS 终态，避免在 DNS 未就绪时提前判失败；当前检测策略待确认。 | SRC-060: input/02_Buglist/Bugzilla_997772.json / fields.重现步骤；form-data sections[bugs] row=67b01898fc904195b464486228454493；SRC-060: input/02_Buglist/Bugzilla_997772.json / comments.c4 / 2025-06-12 15:16:27 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-005 | IPv4 检测失败后的 IPv6 连通性检测 | DS-Lite 无原生 IPv4 WAN 时执行 QS，分别记录 IPv4/IPv6 DNS 与 HTTP 探测，IPv4 探测失败不能掩盖实际可用的 IPv6 链路；不固定历史探测域名。 | SRC-047: input/02_Buglist/Bugzilla_403394.json / fields.重现步骤；form-data sections[bugs] row=ec87513385564113a8e72762dab9d0b0；SRC-047: input/02_Buglist/Bugzilla_403394.json / comments.c4 / 2020-10-22 10:09:20 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-006 | M-Net 与 1&1 DS-Lite Profile 检测完成 | 使用历史 M-Net/1&1 Profile 的配置顺序，对照客户端真实上网与 QS Internet Connection Test 结果；与 403394 相关但保留 ISP/Profile 起点差异。 | SRC-046: input/02_Buglist/Bugzilla_317841.json / fields.重现步骤；form-data sections[bugs] row=8b6e98d487da4193bda5b39e4841de7a；SRC-046: input/02_Buglist/Bugzilla_317841.json / comments.c3 / 2019-10-11 14:21:52 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-007 | Vodafone 多 PD 无应答时的接入恢复 | 在 PPP 认证成功且 DHCPv6 同时请求 IA/PD 的原条件下，区分无 Advertise 与显式拒绝；验证按当前配置降级/重试并取得可用地址，恢复 VPN/DDNS/Voice。历史 3 次、约 7 秒不作为本轮固定阈值。 | SRC-020: input/02_Buglist/Bugzilla_1250202.json / fields.重现步骤；form-data sections[bugs] row=c5f1d87595ad4191b3c6acb71326ee7d；SRC-020: input/02_Buglist/Bugzilla_1250202.json / comments.c6 / 2026-04-21 19:33:56 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-008 | 多 PD 请求策略的固件差异 | 保留 Vodafone Phase6 对照 Phase4 的原失败条件，核对本轮是否已关闭多 PD；分别按实际支持策略验证 DHCPv6 请求与业务恢复，不把旧降级机制强加给新固件。 | SRC-021: input/02_Buglist/Bugzilla_1255271.json / fields.重现步骤；form-data sections[bugs] row=88fe57050602444092ae13ef124c5bd6；SRC-021: input/02_Buglist/Bugzilla_1255271.json / comments.c4 / 2026-04-17 11:53:12 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-009 | 修改已有 WAN 与新建 DS-Lite 的一致性 | 从恢复出厂后的默认 EWAN 动态连接修改为 DS-Lite，再与新建 DS-Lite 对照；核对保存值、AFTR 与实际地址族，避免意外退为双栈。 | SRC-007: input/02_Buglist/Bugzilla_1108396.json / fields.重现步骤；form-data sections[bugs] row=12847a819b98448aa457d5df9f5f76c8；SRC-007: input/02_Buglist/Bugzilla_1108396.json / comments.c3 / 2025-11-13 20:32:57 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-010 | PPP 无 MAC 与仅 PD 地址条件下的源地址可用性 | 在 IA-NA/RA 无地址而仅 PD 可用的原条件中核对 B4 源 IPv6、DUT 本机 IPv4 源选择及客户端地址；分开观察重连和客户端业务，不借历史 AVM 行为当规格。 | SRC-009: input/02_Buglist/Bugzilla_1117028.json / fields.重现步骤；form-data sections[bugs] row=f6ff2ec249ac46d99ae56d0243cbd8db；SRC-009: input/02_Buglist/Bugzilla_1117028.json / comments.c6 / 2025-10-24 09:40:45 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-011 | 手动 DS-Lite 的 IPv6 扩展头兼容 | 以原 PPPoEv6+手动 AFTR 条件对比封装头及服务端可解析性，区分新增 Destination Option 的影响；当前允许的扩展头策略需正式实现确认。 | SRC-049: input/02_Buglist/Bugzilla_661314.json / fields.重现步骤；form-data sections[bugs] row=5f10d0ca7f2d4e05b698d04f33482543；SRC-049: input/02_Buglist/Bugzilla_661314.json / comments.c2 / 2022-08-28 17:37:13 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-012 | 旧 A 记录残留下 VPN Endpoint 的产品策略 | 先双栈绑定 DDNS 再切 DS-Lite，保留旧 A 与新 AAAA，核对 Web/App 导出 WG/OpenVPN 的 Endpoint。历史修复为 IPv6 字面地址；不能将 DDNS 登录成功等同 VPN 可达，也不擅自要求删除第三方旧 A。 | SRC-038: input/02_Buglist/Bugzilla_1304139.json / fields.重现步骤；form-data sections[bugs] row=5d9a1e4762e146c58ccabfa1076ed2e9；SRC-038: input/02_Buglist/Bugzilla_1304139.json / comments.c3 / 2026-07-31 09:10:47 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-013 | LAN RA 生命周期与原生 IPv6 连通性 | 按原 1und1 DS-Lite 拨号、重拨/重启条件观察 LAN RA 与默认路由，核对有 IPv6 地址但不可达或丢包的现象，分别记录重复 RA 来源与端到端业务。 | SRC-058: input/02_Buglist/Bugzilla_954610.json / fields.重现步骤；form-data sections[bugs] row=79cf9f28dd6c4c28bde2bcd0603ef963；SRC-058: input/02_Buglist/Bugzilla_954610.json / comments.c5 / 2024-12-13 14:50:03 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-014 | IPv4 动态与 DS-Lite 并存时的自动网关选择 | 按原动态 IPv4+PPPoE IPv4 并存再将 PPPoE 改 DS-Lite 的顺序，检查选中出口与 IPv4/IPv6 通流及 DDNS/Voice 绑定；当前网关优先级需确认。 | SRC-059: input/02_Buglist/Bugzilla_987868.json / fields.重现步骤；form-data sections[bugs] row=b3867321d03243b795eaeb949d9dbf60；SRC-059: input/02_Buglist/Bugzilla_987868.json / comments.c3 / 2025-06-13 20:33:42 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-015 | 删除 IPv4 WAN 后 DS-Lite 默认路由接管 | 在 DS-Lite 与 IPv4 单栈均已连接时删除 IPv4 WAN，核对 IPv4 默认路由和既有 VPN/DDNS/Voice 恢复；与修改连接的事件分开保留。 | SRC-052: input/02_Buglist/Bugzilla_667846.json / fields.重现步骤；form-data sections[bugs] row=9e1a75b09bec49d3a87f2e7f44cc7154；SRC-052: input/02_Buglist/Bugzilla_667846.json / comments.c3 / 2022-10-11 10:43:27 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-016 | DS-Lite 路由状态对 DDNS DNS 下发的影响 | 在 Vodafone DS-Lite 下依次登录 DynDNS/NO-IP，核对 IPv6 默认路由、提供给 DDNS 的 DNS 地址与请求出口；页面无网关不直接等于无业务。 | SRC-033: input/02_Buglist/Bugzilla_1297751.json / fields.重现步骤；form-data sections[bugs] row=367a21e6883641e6ba699c53eba3dfd1；SRC-033: input/02_Buglist/Bugzilla_1297751.json / comments.c3 / 2026-06-30 10:57:28 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-017 | WAN IPv6 /128 时路由建立及 AFTR 就绪 | 在 Mnet/Vodafone 的 IA-NA/IA-PD /128 地址条件下检查默认路由、AFTR 封装通路及页面 gateway；区分前缀策略失败与实际默认路由失效。 | SRC-040: input/02_Buglist/Bugzilla_1304156.json / fields.重现步骤；form-data sections[bugs] row=8f7a12ada48748ccaca7c2d473ea3447；SRC-040: input/02_Buglist/Bugzilla_1304156.json / comments.c3 / 2026-07-23 21:33:48 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-018 | DS-Lite 与其他地址族切换后的 DDNS 状态清理 | 保留注册 IPv6 DynDNS 后 DS-Lite↔双栈的原操作，同时单列评论确认的 DS-Lite→IPv4 路径；观察旧 DNSv6 清理、重解析、注册退出/重试，不把历史几分钟当恢复时限。 | SRC-028: input/02_Buglist/Bugzilla_1291069.json / fields.重现步骤；form-data sections[bugs] row=126ac1d96f134f3298a99de62ea933c7；SRC-028: input/02_Buglist/Bugzilla_1291069.json / comments.c4 / 2026-09-01 22:03:06 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-019 | DDNS 使用 DNSv6 解析更新服务 | 在 DS-Lite 下分别登录 DynDNS/NO-IP，观察 DNSv6 上的 A/AAAA 查询、更新请求及权威解析结果；区分 DNS 传输地址族与业务记录地址族。 | SRC-022: input/02_Buglist/Bugzilla_1258487.json / fields.重现步骤；form-data sections[bugs] row=5bc9aa8acbc2409f8de428f76c717d4c；SRC-022: input/02_Buglist/Bugzilla_1258487.json / comments.c3 / 2026-04-22 19:46:33 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-020 | TP-Link DDNS 解析能力与远端地址族选择 | 在 TP-Link DDNS 联用 Wireguard VPN（服务端角色） 时记录真实 A/AAAA、客户端选路与可达性；历史 TP-Link DDNS IPv6 不支持结论只作版本风险，当前能力及 Phase7 状态待确认。 | SRC-018: input/02_Buglist/Bugzilla_1222427.json / fields.重现步骤；form-data sections[bugs] row=6f0426f828d14218a9ced6196c43ce13；SRC-018: input/02_Buglist/Bugzilla_1222427.json / comments.c3 / 2026-09-05 12:25:41 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-021 | 多 WAN 网关切回 Auto 后 DNS Relay 刷新 | 按原 VDSL DS-Lite、未接入 ADSL/EWAN 多连接与手动网关→Auto 顺序，观察 LAN DNS 是否被 REFUSED、是否转发到当前 DNS；检查实际业务而非只看 DNS 节点值。 | SRC-023: input/02_Buglist/Bugzilla_1270949.json / fields.重现步骤；form-data sections[bugs] row=4c340b235bd2403480dd8fe4c41981fe；SRC-023: input/02_Buglist/Bugzilla_1270949.json / comments.c12 / 2026-06-30 11:03:11 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-022 | 联网检测探测接口与 DS-Lite 通路一致 | Vodafone DS-Lite 成功后核对联网灯、检测目标地址族/绑定接口和客户端通流，验证避免用 IPv6 三层接口直接探测 IPv4 而误报。 | SRC-035: input/02_Buglist/Bugzilla_1301612.json / fields.重现步骤；form-data sections[bugs] row=a7df836f2ba9427a95f917d9809bc88a；SRC-035: input/02_Buglist/Bugzilla_1301612.json / comments.c3 / 2026-07-08 15:13:04 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-023 | Mnet /128 下联网灯与 gateway 一致性 | 在 Mnet /128 条件下核对联网灯、状态页和真实 IPv6/IPv4 业务，保留与纯探测接口错误不同的路由状态来源。 | SRC-034: input/02_Buglist/Bugzilla_1300604.json / fields.重现步骤；form-data sections[bugs] row=20408e8fdfda4b35801da64be9f9668c；SRC-034: input/02_Buglist/Bugzilla_1300604.json / comments.c3 / 2026-07-08 15:18:12 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-024 | 未连接 EWAN 条目对 DNS 检测的干扰 | 按先建断开的 EWAN PPPoE 再建 VDSL DS-Lite 的顺序，核对检测实际使用已连接的 DS-Lite 出口，不能因旧 PPPoE 条目存在而错误选路。 | SRC-011: input/02_Buglist/Bugzilla_1130638.json / fields.重现步骤；form-data sections[bugs] row=3ff9ca07063b4a05b60e86c53eff35df；SRC-011: input/02_Buglist/Bugzilla_1130638.json / comments.c3 / 2025-10-11 20:48:19 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-025 | VPN Client（WireGuard） IPv4 外层的 UDP 加速与 MTU 关联 | DS-Lite 下 VPN Client（WireGuard） 使用 IPv4 Endpoint，区分 IPv4 UDP 下行和双向流，观察加密报文、分片、吞吐及丢包；获取命中证据后才归因硬件加速，MTU 取当前路径测量值。 | SRC-015: input/02_Buglist/Bugzilla_1216583.json / fields.重现步骤；form-data sections[bugs] row=1992a289af0b4dce91cbc150de222d70；SRC-015: input/02_Buglist/Bugzilla_1216583.json / comments.c4 / 2026-04-09 15:28:23 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-026 | Wireguard VPN（服务端角色） IPv6 外层下的持续访问和加速风险 | Windows WG 客户端导入 DS-Lite Server 配置后访问 IPv4 站点，分别采集隧道、业务与加速计数，比较连接初期/持续传输；正式性能门限缺失时只记录测量。 | SRC-029: input/02_Buglist/Bugzilla_1291549.json / fields.重现步骤；form-data sections[bugs] row=47c99f8e008a4c5580d840068fe59e63；SRC-029: input/02_Buglist/Bugzilla_1291549.json / comments.c3 / 2026-07-03 09:14:11 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-027 | VPN Client 绑定有线终端及远端管理并行稳定性 | 保留 Vodafone DS-Lite Client→DT 双栈 Server、绑定有线终端并开启 remote ping/management 的原组合；观察握手、业务、日志和重启，当前加速适用性另确认。 | SRC-025: input/02_Buglist/Bugzilla_1282708.json / fields.重现步骤；form-data sections[bugs] row=9fb0b8ab1ee94bc1aa0538f46bad4b0c；SRC-025: input/02_Buglist/Bugzilla_1282708.json / comments.c3 / 2026-06-17 15:06:01 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-028 | DS-Lite 下行 L3 TTL 与加速学习后断流 | 针对 IPv4 网站往返流核对下行 TTL 和首次/学习后的业务变化，采集加速证据区分 L2 标记误用与一般路由失败；不能仅凭公网抓包断言内部 bridge_flag。 | SRC-024: input/02_Buglist/Bugzilla_1281947.json / fields.重现步骤；form-data sections[bugs] row=32ab38b915214e078a843b79cac7581a；SRC-024: input/02_Buglist/Bugzilla_1281947.json / comments.c3 / 2026-06-11 19:41:37 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-029 | 逆序 IPv4 分片重组后的稳定性与恢复 | 保留首片最后到达的独立时序，观察正确重组、资源回收、管理面和 VPN/Voice 持续业务，异常解除后核对恢复；持续窗口与负载待正式定义。 | SRC-051: input/02_Buglist/Bugzilla_666952.json / fields.重现步骤；form-data sections[bugs] row=c141fb23ffcf4ffcb5e8279b0399ff52；SRC-051: input/02_Buglist/Bugzilla_666952.json / comments.c3 / 2022-09-26 17:12:42 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-030 | DS-Lite 分片发生层与 UDP 回程可转发性 | 按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。 | SRC-050: input/02_Buglist/Bugzilla_666946.json / fields.重现步骤；form-data sections[bugs] row=8332cd30cef241ba9a136e24793082ee；SRC-050: input/02_Buglist/Bugzilla_666946.json / comments.c3 / 2022-09-26 17:15:18 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-031 | DS-Lite 分片发生层与 UDP 回程可转发性 | 按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。 | SRC-048: input/02_Buglist/Bugzilla_519703.json / fields.重现步骤；form-data sections[bugs] row=7fd995e454844366b0fb040c35d85e51；SRC-048: input/02_Buglist/Bugzilla_519703.json / comments.c3 / 2021-09-28 17:37:40 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-032 | DS-Lite 封装开销与 TCP MSS 网站可达性 | 在 Purtel 原失败路径及当前 MTU 条件下比较 TCP SYN MSS、小包与大响应，核对 PMTU 通知及数据完成，不能将某个历史 MSS 写成固定规格。 | SRC-056: input/02_Buglist/Bugzilla_769395.json / fields.重现步骤；form-data sections[bugs] row=d14f212b20cf4427a16c73d71d464434；SRC-056: input/02_Buglist/Bugzilla_769395.json / comments.c4 / 2023-08-11 19:38:09 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-033 | 内置 Speedtest 历史隐藏策略 | 输入报告记载该功能被隐藏且方案不支持；本轮不以可测速作为预期，留待确认当前可见性及范围。 | SRC-036: input/02_Buglist/Bugzilla_1301704.json / fields.重现步骤；form-data sections[bugs] row=610bc591a6274333bee7e1c31167abb5；SRC-036: input/02_Buglist/Bugzilla_1301704.json / comments.c3 / 2026-07-03 14:56:33 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-034 | DS-Lite 下 IPv4 SIP 注册触发 | DS-Lite 已获得 IPv6 且 IPv4 可经 AFTR 出网，选择 IPv4 语音注册；观察 REGISTER/响应、账号状态与实际通话，不能因为 WAN 无原生 IPv4 就阻止注册。 | SRC-044: input/02_Buglist/Bugzilla_1328050.json / fields.重现步骤；form-data sections[bugs] row=0b858b9c314949f99ef4631fdec6ac2f；SRC-044: input/02_Buglist/Bugzilla_1328050.json / comments.c3 / 2026-08-17 09:21:34 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-035 | DS-Lite 下 IPv6 SIP 注册触发 | Vodafone DS-Lite 对照双栈，选择 IPv6 语音注册；观察源地址、接口 UP 事件、REGISTER 与账号状态，和 IPv4 SIP 独立判定。 | SRC-043: input/02_Buglist/Bugzilla_1313990.json / fields.重现步骤；form-data sections[bugs] row=8d1c4b6e4b0d4c8e93ec0310d1637448；SRC-043: input/02_Buglist/Bugzilla_1313990.json / comments.c4 / 2026-07-24 14:21:33 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-036 | 跨 ISP 切换时 Voice 账号重绑定与资源回收 | O2 双栈切 Vodafone DS-Lite 后新增 Vodafone Voice Profile，核对旧接口清理、新地址绑定与注册失败退出；检查 pjsua/core/内存走势，历史两小时/7MB不作验收门限。 | SRC-042: input/02_Buglist/Bugzilla_1308217.json / fields.重现步骤；form-data sections[bugs] row=9b1eb143fe064b90b3a128a858ba082a；SRC-042: input/02_Buglist/Bugzilla_1308217.json / comments.c3 / 2026-07-27 18:05:45 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-037 | IPv4 SIP 成功后的 SDP 与双向 RTP 可达性 | DS-Lite 下 IPv4 SIP 注册，minisip 关闭媒体转发时核对 Contact/SDP 地址和双向 RTP；与开启媒体转发对照，避免注册成功但单通。 | SRC-014: input/02_Buglist/Bugzilla_1206755.json / fields.重现步骤；form-data sections[bugs] row=3c02053adae14ef486e0a0c2a26ae474；SRC-014: input/02_Buglist/Bugzilla_1206755.json / comments.c4 / 2026-04-13 09:33:54 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-038 | USB Internet 访问的地址族能力 | USB 远端访问属于本轮 VPN/DDNS/Voice 以外服务；旧固件不支持 IPv6 的结论不能推定本轮支持，保留扩展项。 | SRC-019: input/02_Buglist/Bugzilla_1238879.json / fields.重现步骤；form-data sections[bugs] row=31eebe4606dd4b83b3bea49e1940bfa2；SRC-019: input/02_Buglist/Bugzilla_1238879.json / comments.c4 / 2026-04-22 20:15:10 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-039 | 不支持 IPv6 的历史 OpenVPN 能力与导出反馈 | 核对本轮 OpenVPN IPv6 能力声明；支持时实际导出并导入连接，不支持时按正式定义拒绝且页面可恢复；历史不支持不推广到 BBA3.3.0。 | SRC-010: input/02_Buglist/Bugzilla_1122286.json / fields.重现步骤；form-data sections[bugs] row=4ff117843bae474a8bbab01101ee7618；SRC-010: input/02_Buglist/Bugzilla_1122286.json / comments.c6 / 2026-02-11 16:12:21 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-040 | OpenVPN IPv6 导出异步完成与退出 | DS-Lite 选择 IPv6 后导出，核对下载完成、exporting 退出与页面可继续操作；保留异步锁和地址族状态判断两类历史机制，等待上限需当前规格。 | SRC-013: input/02_Buglist/Bugzilla_1191459.json / fields.重现步骤；form-data sections[bugs] row=a18516126f54412fa4069254e80e0ee6；SRC-013: input/02_Buglist/Bugzilla_1191459.json / comments.c4 / 2026-02-26 10:21:38 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-041 | OpenVPN IPv4 导出错误反馈与页面解锁 | DS-Lite 选择 IPv4 服务导出，区分有效配置与不支持组合，检查错误弹窗可关闭、页面不挂起、后续合法导出可完成；不将 IPv4 入站可达作必然期望。 | SRC-012: input/02_Buglist/Bugzilla_1191437.json / fields.重现步骤；form-data sections[bugs] row=d32a6c188c0b42dc8a5da67a4c3aed60；SRC-012: input/02_Buglist/Bugzilla_1191437.json / comments.c4 / 2026-02-27 17:23:24 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-042 | Wireguard VPN（服务端角色） 内层 IPv6 策略路由与加密 | 在配置可导入且握手完成后单独访问 IPv6 资源，核对内层 IPv6 进入 WG、策略路由和密文外层；最新 c4 指向多路由表能力，和报告的硬件加速猜测分开。 | SRC-039: input/02_Buglist/Bugzilla_1304148.json / fields.重现步骤；form-data sections[bugs] row=f4348f016a7140b2897807f54404bf8f；SRC-039: input/02_Buglist/Bugzilla_1304148.json / comments.c4 / 2026-08-28 10:19:21 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-043 | 无原生 IPv4 WAN 时 VPN 导出就绪判断 | DS-Lite/单 IPv6 已连接时导出 WG/OpenVPN，核对页面不以 IPv4 未连接误报断网；同时检查文件实际有有效 Endpoint。 | SRC-008: input/02_Buglist/Bugzilla_1116519.json / fields.重现步骤；form-data sections[bugs] row=70c8f679bd874f98bff119a47fd68b2b；SRC-008: input/02_Buglist/Bugzilla_1116519.json / comments.c3 / 2025-08-30 16:40:56 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-044 | 设备导入 IPv6/域名 Endpoint 的显示与转发 | 保留 Vodafone DS-Lite Server→DT 双栈设备 Client 的导入条件，分别核对 Endpoint 显示、解析得到地址族及绑定终端通流；标题与 c4 角色描述不一致，原始两种方向待确认。 | SRC-026: input/02_Buglist/Bugzilla_1289686.json / fields.重现步骤；form-data sections[bugs] row=fe2278a9cc584faaacf6b62aeb1a00f3；SRC-026: input/02_Buglist/Bugzilla_1289686.json / comments.c4 / 2026-06-15 09:57:51 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-045 | VPN 绑定终端链路本地 DNS 请求的转发 | 按 Vodafone DS-Lite Client→O2 Server 并绑定有线终端，触发原 fe80 源 DNS 请求，核对中继/源地址处理避免把链路本地源跨路由转发；观察两端 DNS 应答。 | SRC-032: input/02_Buglist/Bugzilla_1297394.json / fields.重现步骤；form-data sections[bugs] row=616663a515b241f09b42f4f5b672d72e；SRC-032: input/02_Buglist/Bugzilla_1297394.json / comments.c4 / 2026-06-30 10:57:24 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-046 | VPN Client（WireGuard） IPv4 Endpoint 的 TCP 与 UDP 通流 | 在原 DS-Lite IPv4 Endpoint 条件下分别发 TCP/UDP，区分握手成功、实际数据、分片与加速学习，保留 TCP 和 UDP 判据，不以1216583的 UDP结果替代。 | SRC-017: input/02_Buglist/Bugzilla_1222418.json / fields.重现步骤；form-data sections[bugs] row=7239586d82fd47a1892786a52e892bf0；SRC-017: input/02_Buglist/Bugzilla_1222418.json / comments.c3 / 2026-04-27 19:40:00 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-047 | VPN Client（WireGuard） 历史 IPv4 标题与 IPv6 根因的差异回归 | 保留原 IPv4 Endpoint 标题条件，同时独立核对最新评论中域名优选 IPv6 外层的路径；两种外层均检查实际加解密与持续通流，角色/根因变更需 R1 裁定。 | SRC-016: input/02_Buglist/Bugzilla_1221137.json / fields.重现步骤；form-data sections[bugs] row=be5ff936421b43c8bdc7ffcb75d0c921；SRC-016: input/02_Buglist/Bugzilla_1221137.json / comments.c8 / 2026-06-29 21:49:08 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-048 | VPN Client（WireGuard） IPv6 业务的加密与旁路检查 | 在 DS-Lite/双栈 Client 导入配置并连接后发送 IPv6 业务，核对实际走 VPN、对端解密和返回；分开外层 IPv6 与内层 IPv6，不能凭 Connected 判通过。 | SRC-027: input/02_Buglist/Bugzilla_1289687.json / fields.重现步骤；form-data sections[bugs] row=efa7fcf3af3644caa2b6cee2430e60b4；SRC-027: input/02_Buglist/Bugzilla_1289687.json / comments.c3 / 2026-06-15 14:38:36 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-049 | OpenVPN Client 绑定终端后的 DNSv6 规则 | DT 双栈 Client→DS-Lite OpenVPN Server 建连前后绑定有线终端，核对推送的 DNSv4/DNSv6、DNS 重定向及完整网页；正文不同 ISP/角色描述保留不一致。 | SRC-037: input/02_Buglist/Bugzilla_1302068.json / fields.重现步骤；form-data sections[bugs] row=07c79916d914455f928ccd2928c41f1a；SRC-037: input/02_Buglist/Bugzilla_1302068.json / comments.c3 / 2026-07-09 10:28:26 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-050 | CWMP IPv6 ConnectionRequestURL | CWMP 上报属于范围外远程管理，保留对地址族共性风险的参考，不生成本轮执行目标。 | SRC-006: input/02_Buglist/Bugzilla_1052943.json / fields.重现步骤；form-data sections[bugs] row=8e6b0eaa0b4845f5aa4787819e1f4cef；SRC-006: input/02_Buglist/Bugzilla_1052943.json / comments.c5 / 2025-06-09 11:31:28 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-051 | ACS 注册地址规范化 | ACS/CWMP 历史地址压缩格式比较属于范围外兼容风险，保留证据与扩展建议。 | SRC-057: input/02_Buglist/Bugzilla_922410.json / fields.重现步骤；form-data sections[bugs] row=6b47bf36062a403abef3b57ae49f3627；SRC-057: input/02_Buglist/Bugzilla_922410.json / comments.c3 / 2024-09-24 10:32:34 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-052 | DS-Lite 上线自动 NTP 同步与 VPN 时间依赖 | Vodafone DS-Lite 上线时不手动点击同步，记录默认路由、自动 NTP 与证书/日志时间；再对照手动同步，不能用手动成功掩盖上线事件漏触发。 | SRC-041: input/02_Buglist/Bugzilla_1304373.json / fields.重现步骤；form-data sections[bugs] row=826d4bd1c45a4adc83c633100e8834ca；SRC-041: input/02_Buglist/Bugzilla_1304373.json / comments.c5 / 2026-09-04 14:38:15 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-053 | Purtel 下 NTP 域名的 DNSv6 解析 | 在 DS-Lite 下使用域名 NTP Server，抓取 DNSv6 查询和 NTP 请求/响应，区分与已知 IP NTP 的路径；同步时间窗口按正式要求确认。 | SRC-055: input/02_Buglist/Bugzilla_766761.json / fields.重现步骤；form-data sections[bugs] row=81b7d2089508475584979aecce2f42e4；SRC-055: input/02_Buglist/Bugzilla_766761.json / comments.c3 / 2023-07-31 08:49:32 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-054 | 重复 DHCPv6 上报时模式识别与配置幂等 | DS-Lite/双栈自适应收到重复相同 DHCPv6 上报时，核对模式不反复切换、拨号稳定和管理面可用；flash 写入需专门计数能力，不能仅由页面响应推出。 | SRC-054: input/02_Buglist/Bugzilla_669977.json / fields.重现步骤；form-data sections[bugs] row=adc70e3e07654ffc936edbfd53ea7708；SRC-054: input/02_Buglist/Bugzilla_669977.json / comments.c4 / 2022-10-08 18:45:09 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |
| BUG-055 | B4 周知 IPv4 地址的本地诊断 | DS-Lite 就绪后检查本地客户端对 192.0.0.2 的诊断能力，并与 RFC6333 §5.7 约束主体对照；不把该地址或抓包示例当作公网地址。 | SRC-053: input/02_Buglist/Bugzilla_667853.json / fields.重现步骤；form-data sections[bugs] row=c2acdd22138642fa8821657523db7bb0；SRC-053: input/02_Buglist/Bugzilla_667853.json / comments.c3 / 2022-10-19 15:00:20 +0800 | — | 历史状态不代表 BBA3.3.0 本轮验证通过；已有用例正文未提供，不能判断实际覆盖充分性。 |


## 交接

本方向为一级测试点提炼，尚未实际执行。相关候选并入一级汇总，方向缺口随R1评审；没有提前展开二级点或批量用例。


## 本次书写修订的候选与说明

### BUG-001 · IPv6 Endpoint 方括号与配置可解析性

DS-Lite 已连接且未绑定 DDNS，从 Tether 导出配置/二维码，核对 IPv6 主体用方括号包围，导入实际客户端并完成握手；区别 Web 与 App 路径。

说明：VPN 配置里的 Endpoint 是远端连接地址。IPv6 地址本身包含冒号，因此与端口组合时需要无歧义的格式，例如方括号包住地址主体；不仅要看导出文本，还要由真实客户端导入并尝试握手。

### BUG-002 · IPv6 Endpoint 端口解析与空 WAN 地址处理

在未绑定 DDNS 的 DS-Lite/单 IPv6 下导出配置；对比 Web、App 文件与二维码中的完整 IPv6 和端口，WAN 地址为空时不得沿用无效地址；以实际导入/握手及当前规格判定。

说明：VPN 配置里的 Endpoint 是远端连接地址。IPv6 地址本身包含冒号，因此与端口组合时需要无歧义的格式，例如方括号包住地址主体；不仅要看导出文本，还要由真实客户端导入并尝试握手。 WAN 地址还没取得时，导出的 VPN 配置不能悄悄引用空值或上一次的旧地址。检查该条件下的明确反馈及后续地址就绪后的重新导出，防止用户拿到表面成功、实际无法连接的文件。

### BUG-003 · TR369 外联地址族分支

TR369 WebSocket 与 MQTT 属于范围外外联服务回归，保留问题与证据供扩展决策，本轮不扩大成全 TR369 测试。

说明：这项发现保留在原分析记录中，当前未纳入本轮一级目标。原有边界是：TR369 WebSocket 与 MQTT 属于范围外外联服务回归，保留问题与证据供扩展决策，本轮不扩大成全 TR369 测试。 不据此增加当前执行范围，也不把历史不支持结论当成目标版本的能力声明。

### BUG-004 · WAN 已有 IPv6 而 DNS 尚未就绪时的引导判定

按原 M-net QS、Auto Addressing Type 条件制造先获得 IPv6 后获得 DNS 的顺序，分别观察业务就绪与 QS 终态，避免在 DNS 未就绪时提前判失败；当前检测策略待确认。

说明：有 IPv6 地址不代表 DNS 服务已可用。引导过程中故意让 DNS 晚一些就绪，核对页面是按定义等待或反馈，而不是过早给出最终断网结论；待解析就绪后还要继续观察后续流程。

### BUG-005 · IPv4 检测失败后的 IPv6 连通性检测

DS-Lite 无原生 IPv4 WAN 时执行 QS，分别记录 IPv4/IPv6 DNS 与 HTTP 探测，IPv4 探测失败不能掩盖实际可用的 IPv6 链路；不固定历史探测域名。

说明：DS-Lite 环境中 IPv4 探测失败时，原生 IPv6 可能仍然可用。本点防止联网检测只试了 IPv4 就提前结束；应分别核对实际 IPv4、IPv6 通路，再按产品定义给出联网状态。

### BUG-006 · M-Net 与 1&1 DS-Lite Profile 检测完成

使用历史 M-Net/1&1 Profile 的配置顺序，对照客户端真实上网与 QS Internet Connection Test 结果；与 403394 相关但保留 ISP/Profile 起点差异。

说明：不同运营商及其 AFTR 可能有不同的接入行为。要在实际指定线路和对端组合中验证 DS-Lite 与 VPN、DDNS、语音的互通；实验室模拟成功只能证明模拟条件，不能直接替代真实线路的结论。

### BUG-007 · Vodafone 多 PD 无应答时的接入恢复

在 PPP 认证成功且 DHCPv6 同时请求 IA/PD 的原条件下，区分无 Advertise 与显式拒绝；验证按当前配置降级/重试并取得可用地址，恢复 VPN/DDNS/Voice。历史 3 次、约 7 秒不作为本轮固定阈值。

说明：PD 是运营商下发给用户网络的 IPv6 前缀。这里分别模拟“请求没有得到答复”和“对端明确拒绝多个前缀”，因为超时和拒绝可能走不同的重试或降级逻辑；具体采用哪条规则仍以目标版本设计为准。

### BUG-008 · 多 PD 请求策略的固件差异

保留 Vodafone Phase6 对照 Phase4 的原失败条件，核对本轮是否已关闭多 PD；分别按实际支持策略验证 DHCPv6 请求与业务恢复，不把旧降级机制强加给新固件。

说明：PD 是运营商下发给用户网络的 IPv6 前缀。这里分别模拟“请求没有得到答复”和“对端明确拒绝多个前缀”，因为超时和拒绝可能走不同的重试或降级逻辑；具体采用哪条规则仍以目标版本设计为准。

### BUG-009 · 修改已有 WAN 与新建 DS-Lite 的一致性

从恢复出厂后的默认 EWAN 动态连接修改为 DS-Lite，再与新建 DS-Lite 对照；核对保存值、AFTR 与实际地址族，避免意外退为双栈。

说明：验证“修改已有上网连接”和“新建一条连接”这两个入口最终产生相同的 DS-Lite 运行配置。不能只看保存成功，还要确认旧连接确实切换了运行方式，运营商隧道对端也使用新配置，否则可能出现页面已改、实际仍按旧模式上网的问题。

### BUG-010 · PPP 无 MAC 与仅 PD 地址条件下的源地址可用性

在 IA-NA/RA 无地址而仅 PD 可用的原条件中核对 B4 源 IPv6、DUT 本机 IPv4 源选择及客户端地址；分开观察重连和客户端业务，不借历史 AVM 行为当规格。

说明：某些 PPP 接入只给前缀，没有直接给设备接口地址。本点验证设备能否按设计取得可用的 IPv6 源地址，而不是错误依赖以太网 MAC 地址生成一个不能用的地址；最终需要看到真实接入报文和通流结果。

### BUG-011 · 手动 DS-Lite 的 IPv6 扩展头兼容

以原 PPPoEv6+手动 AFTR 条件对比封装头及服务端可解析性，区分新增 Destination Option 的影响；当前允许的扩展头策略需正式实现确认。

说明：IPv6 扩展头是基本报头之外的附加信息。手工指定 AFTR 后，需要确认设备发出的封装报文和支持的对端能够互相识别；不能仅因设备发出了报文，就认为对端已经正确接收并建立业务。

### BUG-012 · 旧 A 记录残留下 VPN Endpoint 的产品策略

先双栈绑定 DDNS 再切 DS-Lite，保留旧 A 与新 AAAA，核对 Web/App 导出 WG/OpenVPN 的 Endpoint。历史修复为 IPv6 字面地址；不能将 DDNS 登录成功等同 VPN 可达，也不擅自要求删除第三方旧 A。

说明：切到 DS-Lite 后，域名可能仍保留旧的 IPv4 A 记录。VPN Client如果继续选旧地址就可能失败，因此需要核对当前产品的选址策略及实际握手；DDNS 后台显示成功不等于 VPN Endpoint 一定可达。

### BUG-013 · LAN RA 生命周期与原生 IPv6 连通性

按原 1und1 DS-Lite 拨号、重拨/重启条件观察 LAN RA 与默认路由，核对有 IPv6 地址但不可达或丢包的现象，分别记录重复 RA 来源与端到端业务。

说明：RA 是路由器向终端通告 IPv6 路由及地址寿命的信息。连续通告或寿命变化后，终端的地址和默认路由应与实际转发保持一致，不能反复收到 RA 就持续掉网。

### BUG-014 · IPv4 动态与 DS-Lite 并存时的自动网关选择

按原动态 IPv4+PPPoE IPv4 并存再将 PPPoE 改 DS-Lite 的顺序，检查选中出口与 IPv4/IPv6 通流及 DDNS/Voice 绑定；当前网关优先级需确认。

说明：多条上网连接存在时，自动网关需要遵循本轮已确认的优先级。本点检查普通上网、DDNS 更新和语音是否真正走了应走的出口；页面显示某个网关名称，不等于所有业务实际都使用了它。

### BUG-015 · 删除 IPv4 WAN 后 DS-Lite 默认路由接管

在 DS-Lite 与 IPv4 单栈均已连接时删除 IPv4 WAN，核对 IPv4 默认路由和既有 VPN/DDNS/Voice 恢复；与修改连接的事件分开保留。

说明：删除原有 IPv4 WAN 后，检查默认路由是否交给 DS-Lite，并让依赖出口的业务重新工作。重点是旧路由和依赖状态是否被清理，而不是只检查配置列表中那条连接已经消失。

### BUG-016 · DS-Lite 路由状态对 DDNS DNS 下发的影响

在 Vodafone DS-Lite 下依次登录 DynDNS/NO-IP，核对 IPv6 默认路由、提供给 DDNS 的 DNS 地址与请求出口；页面无网关不直接等于无业务。

说明：DDNS 更新任务需要可用的解析服务和路由。核对设备真正交给更新任务的 DNS 及出口，再检查更新结果；某个页面未显示传统网关并不一定意味着 DS-Lite 无法发起更新。

### BUG-017 · WAN IPv6 /128 时路由建立及 AFTR 就绪

在 Mnet/Vodafone 的 IA-NA/IA-PD /128 地址条件下检查默认路由、AFTR 封装通路及页面 gateway；区分前缀策略失败与实际默认路由失效。

说明：/128 表示 WAN 上获得一个单独的 IPv6 地址，不能据此假设网关处于同一普通子网。本点检查默认路由及到 AFTR 的实际路径，防止地址已显示出来却仍然无法到达隧道对端。

### BUG-018 · DS-Lite 与其他地址族切换后的 DDNS 状态清理

保留注册 IPv6 DynDNS 后 DS-Lite↔双栈的原操作，同时单列评论确认的 DS-Lite→IPv4 路径；观察旧 DNSv6 清理、重解析、注册退出/重试，不把历史几分钟当恢复时限。

说明：从双栈、IPv4 和 DS-Lite 模式间切换，可能遗留旧 DNS、地址及更新任务。本点检查旧状态按当前策略退出，新模式可以重新解析和更新；不是要求一律删除所有旧 DNS 记录。

### BUG-019 · DDNS 使用 DNSv6 解析更新服务

在 DS-Lite 下分别登录 DynDNS/NO-IP，观察 DNSv6 上的 A/AAAA 查询、更新请求及权威解析结果；区分 DNS 传输地址族与业务记录地址族。

说明：使用 IPv6 发送 DNS 查询和发布 AAAA 记录不是同一件事。本点分别检查解析通信、更新请求及权威端实际保存的记录，避免看到“更新成功”就认定发布的是期望地址族。

### BUG-020 · TP-Link DDNS 解析能力与远端地址族选择

在 TP-Link DDNS 联用 Wireguard VPN（服务端角色） 时记录真实 A/AAAA、客户端选路与可达性；历史 TP-Link DDNS IPv6 不支持结论只作版本风险，当前能力及 Phase7 状态待确认。

说明：TP-Link DDNS 记录类型和远端优选地址族要依据当前版本能力。核对实际发布及远端解析、连接过程；历史版本不支持某种能力，只能作为线索，不能直接替当前版本下结论。

### BUG-021 · 多 WAN 网关切回 Auto 后 DNS Relay 刷新

按原 VDSL DS-Lite、未接入 ADSL/EWAN 多连接与手动网关→Auto 顺序，观察 LAN DNS 是否被 REFUSED、是否转发到当前 DNS；检查实际业务而非只看 DNS 节点值。

说明：DNS Relay 是终端向路由器查询、再由路由器转发解析的过程。网关从手动改回自动后，要确认中继使用了新的 DNS 和有效出口，而不是继续使用旧状态并长期拒绝终端查询。

### BUG-022 · 联网检测探测接口与 DS-Lite 通路一致

Vodafone DS-Lite 成功后核对联网灯、检测目标地址族/绑定接口和客户端通流，验证避免用 IPv6 三层接口直接探测 IPv4 而误报。

说明：联网指示灯应反映被检测的实际出口。对于 /128 地址或特殊网关条件，需要核对检测所用接口、地址族和报文能否解释灯的状态；灯亮或灯灭本身都不能替代实际连通性检查。

### BUG-023 · Mnet /128 下联网灯与 gateway 一致性

在 Mnet /128 条件下核对联网灯、状态页和真实 IPv6/IPv4 业务，保留与纯探测接口错误不同的路由状态来源。

说明：联网指示灯应反映被检测的实际出口。对于 /128 地址或特殊网关条件，需要核对检测所用接口、地址族和报文能否解释灯的状态；灯亮或灯灭本身都不能替代实际连通性检查。

### BUG-024 · 未连接 EWAN 条目对 DNS 检测的干扰

按先建断开的 EWAN PPPoE 再建 VDSL DS-Lite 的顺序，核对检测实际使用已连接的 DS-Lite 出口，不能因旧 PPPoE 条目存在而错误选路。

说明：配置里残留一条已断开的 WAN，不代表它还能作为当前检测或 DNS 的出口。保留该条目作对照，检查设备是否仍选择真正可用的连接，防止历史配置抢占默认路径。

### BUG-025 · VPN Client（WireGuard） IPv4 外层的 UDP 加速与 MTU 关联

DS-Lite 下 VPN Client（WireGuard） 使用 IPv4 Endpoint，区分 IPv4 UDP 下行和双向流，观察加密报文、分片、吞吐及丢包；获取命中证据后才归因硬件加速，MTU 取当前路径测量值。

说明：硬件或软件加速可能改变数据转发路径，MTU 又限制报文尺寸。在加速学习前后和不同实际尺寸条件下比较业务，检查加密、解密和返回是否仍然完整，不能只看速度提高。

### BUG-026 · Wireguard VPN（服务端角色） IPv6 外层下的持续访问和加速风险

Windows WG 客户端导入 DS-Lite Server 配置后访问 IPv4 站点，分别采集隧道、业务与加速计数，比较连接初期/持续传输；正式性能门限缺失时只记录测量。

说明：Windows 上 WireGuard 能导入文件、能握手、能持续访问业务是三个层次。记录实际系统和客户端版本，分别验证内层 IPv4/IPv6 访问；功能是否可用与性能是否达标要分开评价。

### BUG-027 · VPN Client 绑定有线终端及远端管理并行稳定性

保留 Vodafone DS-Lite Client→DT 双栈 Server、绑定有线终端并开启 remote ping/management 的原组合；观察握手、业务、日志和重启，当前加速适用性另确认。

说明：受控终端上网时同时进行远程管理，检查 VPN Client和管理通道是否相互干扰。需要观察握手、真实业务以及异常重启记录，防止只证明管理页面能打开而遗漏数据断流。

### BUG-028 · DS-Lite 下行 L3 TTL 与加速学习后断流

针对 IPv4 网站往返流核对下行 TTL 和首次/学习后的业务变化，采集加速证据区分 L2 标记误用与一般路由失败；不能仅凭公网抓包断言内部 bridge_flag。

说明：加速规则通常在观察到流量后才建立，因此刚开始能上网不代表学习后仍正常。比较学习前后的下行 TTL、实际网页及持续流量，检查规则进入快速转发后是否出现持续断流。

### BUG-029 · 逆序 IPv4 分片重组后的稳定性与恢复

保留首片最后到达的独立时序，观察正确重组、资源回收、管理面和 VPN/Voice 持续业务，异常解除后核对恢复；持续窗口与负载待正式定义。

说明：IPv4 分片可能乱序到达，本点故意让首片最后出现。观察数据能否正确重组、失败资源能否释放以及设备是否稳定，异常解除后还需检查 VPN 和语音是否恢复。

### BUG-030 · DS-Lite 分片发生层与 UDP 回程可转发性

按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。

说明：UDP 回包可能在隧道内层或外层发生分片。需要先区分是哪一层的分片，再核对对应重组和最终终端收到的完整 UDP 内容；不能把抓到部分片段当成业务完整到达。

### BUG-031 · DS-Lite 分片发生层与 UDP 回程可转发性

按原服务端 UDP 分片回包条件核对封装前后的 IPv4/IPv6 分片、重组及客户端接收；RFC6333 §5.3 为机制依据，不复制历史固件结论。

说明：UDP 回包可能在隧道内层或外层发生分片。需要先区分是哪一层的分片，再核对对应重组和最终终端收到的完整 UDP 内容；不能把抓到部分片段当成业务完整到达。

### BUG-032 · DS-Lite 封装开销与 TCP MSS 网站可达性

在 Purtel 原失败路径及当前 MTU 条件下比较 TCP SYN MSS、小包与大响应，核对 PMTU 通知及数据完成，不能将某个历史 MSS 写成固定规格。

说明：MSS 限制 TCP 数据段大小，PMTU 用于发现路径可承载的尺寸。检查较大的网页响应能否完整返回，定位“小请求正常、大响应卡死”的路径黑洞，而不是只用 ping 或首页连接成功判断。

### BUG-033 · 内置 Speedtest 历史隐藏策略

输入报告记载该功能被隐藏且方案不支持；本轮不以可测速作为预期，留待确认当前可见性及范围。

说明：这项发现保留在原分析记录中，当前未纳入本轮一级目标。原有边界是：输入报告记载该功能被隐藏且方案不支持；本轮不以可测速作为预期，留待确认当前可见性及范围。 不据此增加当前执行范围，也不把历史不支持结论当成目标版本的能力声明。

### BUG-034 · DS-Lite 下 IPv4 SIP 注册触发

DS-Lite 已获得 IPv6 且 IPv4 可经 AFTR 出网，选择 IPv4 语音注册；观察 REGISTER/响应、账号状态与实际通话，不能因为 WAN 无原生 IPv4 就阻止注册。

说明：REGISTER 是 SIP 账号向语音服务器登记的请求。本点确认设备没有原生 IPv4 WAN 时，合法 IPv4 SIP 注册仍能经 DS-Lite 发出去，并把实际响应对应到正确账号，而不是只检查页面状态。

### BUG-035 · DS-Lite 下 IPv6 SIP 注册触发

Vodafone DS-Lite 对照双栈，选择 IPv6 语音注册；观察源地址、接口 UP 事件、REGISTER 与账号状态，和 IPv4 SIP 独立判定。

说明：IPv6 SIP 注册需要有效的源地址及正确的接口事件触发。检查设备真正用了哪个地址、是否发出注册以及服务器如何响应，不能只凭页面显示“已注册”判断流程完整。

### BUG-036 · 跨 ISP 切换时 Voice 账号重绑定与资源回收

O2 双栈切 Vodafone DS-Lite 后新增 Vodafone Voice Profile，核对旧接口清理、新地址绑定与注册失败退出；检查 pjsua/core/内存走势，历史两小时/7MB不作验收门限。

说明：语音账号换到另一运营商线路时，要释放旧接口相关状态并绑定新接口。重复操作关注失效对象、崩溃或资源累积，不能把一次切换成功当成多次切换都不会泄漏的证明。

### BUG-037 · IPv4 SIP 成功后的 SDP 与双向 RTP 可达性

DS-Lite 下 IPv4 SIP 注册，minisip 关闭媒体转发时核对 Contact/SDP 地址和双向 RTP；与开启媒体转发对照，避免注册成功但单通。

说明：SIP 注册只证明账号登记，不证明通话能双向传声音。本点分别检查直接媒体和经服务器转发的媒体，核对协商地址及双向 RTP，暴露注册成功但只能听到一侧声音的情况。

### BUG-038 · USB Internet 访问的地址族能力

USB 远端访问属于本轮 VPN/DDNS/Voice 以外服务；旧固件不支持 IPv6 的结论不能推定本轮支持，保留扩展项。

说明：这项发现保留在原分析记录中，当前未纳入本轮一级目标。原有边界是：USB 远端访问属于本轮 VPN/DDNS/Voice 以外服务；旧固件不支持 IPv6 的结论不能推定本轮支持，保留扩展项。 不据此增加当前执行范围，也不把历史不支持结论当成目标版本的能力声明。

### BUG-039 · 不支持 IPv6 的历史 OpenVPN 能力与导出反馈

核对本轮 OpenVPN IPv6 能力声明；支持时实际导出并导入连接，不支持时按正式定义拒绝且页面可恢复；历史不支持不推广到 BBA3.3.0。

说明：OpenVPN 的导出操作需要有明确结束状态。支持所选 IPv6 场景时应取得有效配置，不支持时应说明并退出；不能一直停在 exporting，导致用户无法继续使用页面。

### BUG-040 · OpenVPN IPv6 导出异步完成与退出

DS-Lite 选择 IPv6 后导出，核对下载完成、exporting 退出与页面可继续操作；保留异步锁和地址族状态判断两类历史机制，等待上限需当前规格。

说明：OpenVPN 的导出操作需要有明确结束状态。支持所选 IPv6 场景时应取得有效配置，不支持时应说明并退出；不能一直停在 exporting，导致用户无法继续使用页面。

### BUG-041 · OpenVPN IPv4 导出错误反馈与页面解锁

DS-Lite 选择 IPv4 服务导出，区分有效配置与不支持组合，检查错误弹窗可关闭、页面不挂起、后续合法导出可完成；不将 IPv4 入站可达作必然期望。

说明：导出过程中报错后，用户应能关闭错误提示，并继续进行下一次合法操作。这里检验的是错误退出与恢复能力，而不是要求不支持的 IPv4 入站场景也必须导出成功。

### BUG-042 · Wireguard VPN（服务端角色） 内层 IPv6 策略路由与加密

在配置可导入且握手完成后单独访问 IPv6 资源，核对内层 IPv6 进入 WG、策略路由和密文外层；最新 c4 指向多路由表能力，和报告的硬件加速猜测分开。

说明：VPN 的外层地址是设备之间承载密文的地址，内层是被保护的业务地址。本点专门检查 Wireguard VPN（服务端角色）内层 IPv6 是否按策略进入加密通路并能返回，不能用 Connected 或握手成功代替业务检查。

### BUG-043 · 无原生 IPv4 WAN 时 VPN 导出就绪判断

DS-Lite/单 IPv6 已连接时导出 WG/OpenVPN，核对页面不以 IPv4 未连接误报断网；同时检查文件实际有有效 Endpoint。

说明：WAN 地址还没取得时，导出的 VPN 配置不能悄悄引用空值或上一次的旧地址。检查该条件下的明确反馈及后续地址就绪后的重新导出，防止用户拿到表面成功、实际无法连接的文件。 只有原生 IPv6 的 WAN 仍可能支持 IPv6 VPN 连接。本点防止导出功能把“没有 IPv4 地址”简单当成“没有网络”；是否允许导出要以目标协议和版本明确支持的能力为前提。

### BUG-044 · 设备导入 IPv6/域名 Endpoint 的显示与转发

保留 Vodafone DS-Lite Server→DT 双栈设备 Client 的导入条件，分别核对 Endpoint 显示、解析得到地址族及绑定终端通流；标题与 c4 角色描述不一致，原始两种方向待确认。

说明：这里是设备作为 VPN Client导入配置，不只是电脑导入文件。核对 IPv6 地址或域名 Endpoint 在页面显示、解析和实际连接中的一致性，再让受控终端完成业务，避免只验证了配置能保存。

### BUG-045 · VPN 绑定终端链路本地 DNS 请求的转发

按 Vodafone DS-Lite Client→O2 Server 并绑定有线终端，触发原 fe80 源 DNS 请求，核对中继/源地址处理避免把链路本地源跨路由转发；观察两端 DNS 应答。

说明：IPv6 链路本地地址只能在本链路范围内使用。终端以这类地址查询 DNS 时，路由器需要按合法中继方式处理；不能把原始源地址直接跨路由转发到远端后再把无响应当作服务器故障。

### BUG-046 · VPN Client（WireGuard） IPv4 Endpoint 的 TCP 与 UDP 通流

在原 DS-Lite IPv4 Endpoint 条件下分别发 TCP/UDP，区分握手成功、实际数据、分片与加速学习，保留 TCP 和 UDP 判据，不以1216583的 UDP结果替代。

说明：WireGuard 握手使用的通信并不能证明隧道里的 TCP、UDP 业务都正常。本点在 IPv4 Endpoint 条件下分别发送两类真实业务，核对完整响应，防止只测了一类协议就泛化结论。

### BUG-047 · VPN Client（WireGuard） 历史 IPv4 标题与 IPv6 根因的差异回归

保留原 IPv4 Endpoint 标题条件，同时独立核对最新评论中域名优选 IPv6 外层的路径；两种外层均检查实际加解密与持续通流，角色/根因变更需 R1 裁定。

说明：域名可能同时解析出 IPv4 和 IPv6 地址，设备实际选择的外层由解析及选路结果决定。先用抓包确认真正使用了哪种地址，再判断加密和通流，不从配置标题猜测实际传输路径。

### BUG-048 · VPN Client（WireGuard） IPv6 业务的加密与旁路检查

在 DS-Lite/双栈 Client 导入配置并连接后发送 IPv6 业务，核对实际走 VPN、对端解密和返回；分开外层 IPv6 与内层 IPv6，不能凭 Connected 判通过。

说明：终端有 IPv6 时，可能从普通 IPv6 出口绕过只保护 IPv4 的 VPN 规则。本点确认受控的 IPv6 业务真正进入 WireGuard，在对端解密并正确返回，不能只因 IPv4 测试成功就认为没有旁路。

### BUG-049 · OpenVPN Client 绑定终端后的 DNSv6 规则

DT 双栈 Client→DS-Lite OpenVPN Server 建连前后绑定有线终端，核对推送的 DNSv4/DNSv6、DNS 重定向及完整网页；正文不同 ISP/角色描述保留不一致。

说明：OpenVPN 推送的 DNS 和设备重定向规则需要相互配合。分别让终端进行 IPv4/IPv6 DNS 解析及完整网页访问，定位“VPN 已连上但网页打不开”的问题，不能把握手成功当作解析和数据都成功。

### BUG-050 · CWMP IPv6 ConnectionRequestURL

CWMP 上报属于范围外远程管理，保留对地址族共性风险的参考，不生成本轮执行目标。

说明：这项发现保留在原分析记录中，当前未纳入本轮一级目标。原有边界是：CWMP 上报属于范围外远程管理，保留对地址族共性风险的参考，不生成本轮执行目标。 不据此增加当前执行范围，也不把历史不支持结论当成目标版本的能力声明。

### BUG-051 · ACS 注册地址规范化

ACS/CWMP 历史地址压缩格式比较属于范围外兼容风险，保留证据与扩展建议。

说明：这项发现保留在原分析记录中，当前未纳入本轮一级目标。原有边界是：ACS/CWMP 历史地址压缩格式比较属于范围外兼容风险，保留证据与扩展建议。 不据此增加当前执行范围，也不把历史不支持结论当成目标版本的能力声明。

### BUG-052 · DS-Lite 上线自动 NTP 同步与 VPN 时间依赖

Vodafone DS-Lite 上线时不手动点击同步，记录默认路由、自动 NTP 与证书/日志时间；再对照手动同步，不能用手动成功掩盖上线事件漏触发。

说明：NTP 用于同步设备时间。DS-Lite 真正上线后，应按设计自动触发校时并更新实际时钟；只看到设置里填了时间服务器，不能说明证书、日志或 VPN 所依赖的时间已经正确。

### BUG-053 · Purtel 下 NTP 域名的 DNSv6 解析

在 DS-Lite 下使用域名 NTP Server，抓取 DNSv6 查询和 NTP 请求/响应，区分与已知 IP NTP 的路径；同步时间窗口按正式要求确认。

说明：时间服务器填域名时，设备通常需要先解析，再发送校时请求。本点沿着 DNSv6 解析到 NTP 响应检查整个过程；用服务器 IP 直接同步只作为定位解析问题的对照，不能替代域名场景。

### BUG-054 · 重复 DHCPv6 上报时模式识别与配置幂等

DS-Lite/双栈自适应收到重复相同 DHCPv6 上报时，核对模式不反复切换、拨号稳定和管理面可用；flash 写入需专门计数能力，不能仅由页面响应推出。

说明：同一条 DHCPv6 信息可能被重复通知。本点检查重复消息是否只更新必要状态，而不会每来一次就重新切换模式、断开业务或使管理页面不可用；判断依据是持续业务和设备状态，不能只统计收到的消息数。

### BUG-055 · B4 周知 IPv4 地址的本地诊断

DS-Lite 就绪后检查本地客户端对 192.0.0.2 的诊断能力，并与 RFC6333 §5.7 约束主体对照；不把该地址或抓包示例当作公网地址。

说明：B4 可能使用协议规定的特殊 IPv4 地址作本地诊断。该地址并不是分配给用户的公网地址；本点检查诊断响应与角色约束，避免把特殊地址当成普通公网出口或要求外网直接访问它。
