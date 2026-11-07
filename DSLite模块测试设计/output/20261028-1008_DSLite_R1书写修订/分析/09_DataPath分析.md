> 沿用已完成的 v2 分析；本次仅修改表述并补充说明，原文引证与历史记录保真。当前候选表述以文末修订节和设计记录为准。

> v2 继承原始分析与证据；其中具体发现保留为展开依据。当前一级目标以本目录《一级测试点汇总表》为准，原文旧一级编号通过《层级调整映射》追溯。

# 09_DataPath分析 · DSLite v1 草稿

状态：部分完成。已解析7张原始路径和参考图，保留20个方向/角色/地址族单元；NAT66、链路本地地址和端口协议冲突待裁定。

## 路径区分因素

| 因素 | 取值 | 改变的处理段 | 保留理由 |
| --- | --- | --- | --- |
| 业务发起者 | LAN/DUT本机/远端VPN Client | 入口及源地址策略 | DUT本机Voice不能按LAN受控设备推定 |
| 外层地址族 | IPv4经DS-Lite、原生IPv6 | B4/AFTR是否封装和NAT44 | 不是等价路径 |
| VPN角色/内层族 | Server/Client；IPv4/IPv6 | 解密/策略路由/目标端 | 分别保留 |
| 方向 | 请求/回程 | NAT映射、加密解密、归属 | 不可互相代表 |
| 加速/MTU | 实际规则未给全 | 学习后流、分片、PMTU | 通流不能证明加速命中 |


## 原图路径与覆盖全集

| 单元 | 原图页 | 业务/分支 | 方向 | 角色顺序 | 外部观察 | 候选 | 保留依据 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DATA:D01-REQ | 1 | LAN IPv4 DNS | REQ | LAN→B4 IPv4-in-IPv6→AFTR解封装/NAT44→DNSv4 | UDP查询标识、内外层地址、AFTR B4标识和往返端口 | DATA-001 | 非等价方向，独立保留 |
| DATA:D01-RESP | 1 | LAN IPv4 DNS | RESP | DNSv4→AFTR反NAT/IPv4-in-IPv6→B4解封装→LAN | UDP查询标识、内外层地址、AFTR B4标识和往返端口 | DATA-002 | 非等价方向，独立保留 |
| DATA:D02-REQ | 2 | LAN 原生 IPv6 DNS | REQ | LAN IPv6→DUT原生IPv6转发→DNSv6 | A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44 | DATA-003 | 非等价方向，独立保留 |
| DATA:D02-RESP | 2 | LAN 原生 IPv6 DNS | RESP | DNSv6→DUT原生IPv6转发→LAN | A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44 | DATA-004 | 非等价方向，独立保留 |
| DATA:D03-REQ | 3 | DUT DDNS IPv4 Update URL | REQ | DUT本机IPv4更新连接→B4→AFTR NAT44→DDNSv4 | 更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新 | DATA-005 | 非等价方向，独立保留 |
| DATA:D03-RESP | 3 | DUT DDNS IPv4 Update URL | RESP | DDNSv4响应→AFTR反NAT→B4→DUT | 更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新 | DATA-006 | 非等价方向，独立保留 |
| DATA:D04-REQ | 4 | DUT DDNS IPv6 Update URL | REQ | DUT原生IPv6更新连接→DDNSv6 | 核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应 | DATA-007 | 非等价方向，独立保留 |
| DATA:D04-RESP | 4 | DUT DDNS IPv6 Update URL | RESP | DDNSv6响应→DUT原生IPv6 | 核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应 | DATA-008 | 非等价方向，独立保留 |
| DATA:D05-4-REQ | 5 | VPN Server/IPv4 | REQ | 远端Client→DUT解密→LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-009 | 角色/内外层/方向差异均不合并 |
| DATA:D05-4-RESP | 5 | VPN Server/IPv4 | RESP | LAN资源→DUT加密→远端Client | 内层业务、外层密文、对端解密、回程归属 | DATA-010 | 角色/内外层/方向差异均不合并 |
| DATA:D05-6-REQ | 5 | VPN Server/IPv6 | REQ | 远端Client→DUT解密→LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-011 | 角色/内外层/方向差异均不合并 |
| DATA:D05-6-RESP | 5 | VPN Server/IPv6 | RESP | LAN资源→DUT加密→远端Client | 内层业务、外层密文、对端解密、回程归属 | DATA-012 | 角色/内外层/方向差异均不合并 |
| DATA:D06-4-REQ | 6 | VPN Client/IPv4 | REQ | LAN→DUT VPN封装→对端Server解密→对端LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-013 | 角色/内外层/方向差异均不合并 |
| DATA:D06-4-RESP | 6 | VPN Client/IPv4 | RESP | 对端LAN资源→Server加密→DUT解密/还原→LAN | 内层业务、外层密文、对端解密、回程归属 | DATA-014 | 角色/内外层/方向差异均不合并 |
| DATA:D06-6-REQ | 6 | VPN Client/IPv6 | REQ | LAN→DUT VPN封装→对端Server解密→对端LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-015 | 角色/内外层/方向差异均不合并 |
| DATA:D06-6-RESP | 6 | VPN Client/IPv6 | RESP | 对端LAN资源→Server加密→DUT解密/还原→LAN | 内层业务、外层密文、对端解密、回程归属 | DATA-016 | 角色/内外层/方向差异均不合并 |
| DATA:D07-4-REQ | 7 | VPN Client/IPv4 | REQ | LAN→DUT VPN封装→对端Server解密→对端LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-017 | 角色/内外层/方向差异均不合并 |
| DATA:D07-4-RESP | 7 | VPN Client/IPv4 | RESP | 对端LAN资源→Server加密→DUT解密/还原→LAN | 内层业务、外层密文、对端解密、回程归属 | DATA-018 | 角色/内外层/方向差异均不合并 |
| DATA:D07-6-REQ | 7 | VPN Client/IPv6 | REQ | LAN→DUT VPN封装→对端Server解密→对端LAN资源 | 内层业务、外层密文、对端解密、回程归属 | DATA-019 | 角色/内外层/方向差异均不合并 |
| DATA:D07-6-RESP | 7 | VPN Client/IPv6 | RESP | 对端LAN资源→Server加密→DUT解密/还原→LAN | 内层业务、外层密文、对端解密、回程归属 | DATA-020 | 角色/内外层/方向差异均不合并 |


总计20个方向/角色/地址族单元，全部保留。示例DNS图与原始第1图同机制只用作辅助出处，不重复计数；反向、VPN角色或内层族变化不等价。Voice数据路径当前只有历史缺陷文字，未伪造原图。

观察点：LAN端、DUT隧道/IPv6出口（若可用）、AFTR两侧及对端VPN/应用。内部加速/资源计数须另取诊断证据；抓包和HTTP结果仅证明相应可见链路。

## 一级候选与证据

| 候选 | 测试点 | 测试思想 | 来源与具体位置 | 覆盖单元 | 未知项 |
| --- | --- | --- | --- | --- | --- |
| DATA-001 | LAN IPv4 DNS请求路径 | 按路径 LAN→B4 IPv4-in-IPv6→AFTR解封装/NAT44→DNSv4 定位各段观察点；UDP查询标识、内外层地址、AFTR B4标识和往返端口。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-081: input/10_数据转发路径图/DSLITE261022_01_DSLITE_via_IPv4.drawio / 第1类原始路径 / DSLITE via IPv4 | DATA:D01-REQ | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-002 | LAN IPv4 DNS回程路径 | 按路径 DNSv4→AFTR反NAT/IPv4-in-IPv6→B4解封装→LAN 定位各段观察点；UDP查询标识、内外层地址、AFTR B4标识和往返端口。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-081: input/10_数据转发路径图/DSLITE261022_01_DSLITE_via_IPv4.drawio / 第1类原始路径 / DSLITE via IPv4 | DATA:D01-RESP | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-003 | LAN 原生 IPv6 DNS请求路径 | 按路径 LAN IPv6→DUT原生IPv6转发→DNSv6 定位各段观察点；A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-082: input/10_数据转发路径图/DSLITE261022_02_DSLITE_via_IPv6.drawio / 第2类原始路径 / DSLITE via IPv6 | DATA:D02-REQ | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-004 | LAN 原生 IPv6 DNS回程路径 | 按路径 DNSv6→DUT原生IPv6转发→LAN 定位各段观察点；A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-082: input/10_数据转发路径图/DSLITE261022_02_DSLITE_via_IPv6.drawio / 第2类原始路径 / DSLITE via IPv6 | DATA:D02-RESP | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-005 | DUT DDNS IPv4 Update URL请求路径 | 按路径 DUT本机IPv4更新连接→B4→AFTR NAT44→DDNSv4 定位各段观察点；更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-083: input/10_数据转发路径图/DSLITE261022_03_DSLITE+DDNS_via_IPv4.drawio / 第3类原始路径 / DSLITE+DDNS via IPv4 | DATA:D03-REQ | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-006 | DUT DDNS IPv4 Update URL回程路径 | 按路径 DDNSv4响应→AFTR反NAT→B4→DUT 定位各段观察点；更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-083: input/10_数据转发路径图/DSLITE261022_03_DSLITE+DDNS_via_IPv4.drawio / 第3类原始路径 / DSLITE+DDNS via IPv4 | DATA:D03-RESP | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-007 | DUT DDNS IPv6 Update URL请求路径 | 按路径 DUT原生IPv6更新连接→DDNSv6 定位各段观察点；核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-084: input/10_数据转发路径图/DSLITE261022_04_DSLITE+DDNS_via_IPv6.drawio / 第4类原始路径 / DSLITE+DDNS via IPv6 | DATA:D04-REQ | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-008 | DUT DDNS IPv6 Update URL回程路径 | 按路径 DDNSv6响应→DUT原生IPv6 定位各段观察点；核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应。正向与反向独立核对，抓包与终端实际结果对应。 | SRC-084: input/10_数据转发路径图/DSLITE261022_04_DSLITE+DDNS_via_IPv6.drawio / 第4类原始路径 / DSLITE+DDNS via IPv6 | DATA:D04-RESP | 图示地址/端口只作样例；标注冲突见G04 |
| DATA-009 | VPN Server 外层IPv6承载IPv4的请求 | 沿 远端Client→DUT解密→LAN资源 验证内层IPv4与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-085: input/10_数据转发路径图/DSLITE261022_05_DSLITE+VPN_Server_via_IPv6.drawio / diagram=DSLITE+VPN Server via IPv6 / IPv4分支 | DATA:D05-4-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-010 | VPN Server 外层IPv6承载IPv4的回程 | 沿 LAN资源→DUT加密→远端Client 验证内层IPv4与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-085: input/10_数据转发路径图/DSLITE261022_05_DSLITE+VPN_Server_via_IPv6.drawio / diagram=DSLITE+VPN Server via IPv6 / IPv4分支 | DATA:D05-4-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-011 | VPN Server 外层IPv6承载IPv6的请求 | 沿 远端Client→DUT解密→LAN资源 验证内层IPv6与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-085: input/10_数据转发路径图/DSLITE261022_05_DSLITE+VPN_Server_via_IPv6.drawio / diagram=DSLITE+VPN Server via IPv6 / IPv6分支 | DATA:D05-6-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-012 | VPN Server 外层IPv6承载IPv6的回程 | 沿 LAN资源→DUT加密→远端Client 验证内层IPv6与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-085: input/10_数据转发路径图/DSLITE261022_05_DSLITE+VPN_Server_via_IPv6.drawio / diagram=DSLITE+VPN Server via IPv6 / IPv6分支 | DATA:D05-6-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-013 | VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv4的请求 | 沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv4与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-086: input/10_数据转发路径图/DSLITE261022_06_DSLITE+VPN_Client_via_IPv4.drawio / diagram=DSLITE+VPN Client via IPv4 / IPv4分支 | DATA:D06-4-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-014 | VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv4的回程 | 沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv4与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-086: input/10_数据转发路径图/DSLITE261022_06_DSLITE+VPN_Client_via_IPv4.drawio / diagram=DSLITE+VPN Client via IPv4 / IPv4分支 | DATA:D06-4-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-015 | VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv6的请求 | 沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv6与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-086: input/10_数据转发路径图/DSLITE261022_06_DSLITE+VPN_Client_via_IPv4.drawio / diagram=DSLITE+VPN Client via IPv4 / IPv6分支 | DATA:D06-6-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-016 | VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv6的回程 | 沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv6与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-086: input/10_数据转发路径图/DSLITE261022_06_DSLITE+VPN_Client_via_IPv4.drawio / diagram=DSLITE+VPN Client via IPv4 / IPv6分支 | DATA:D06-6-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-017 | VPN Client 外层原生IPv6承载IPv4的请求 | 沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv4与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-087: input/10_数据转发路径图/DSLITE261022_07_DSLITE+VPN_Client_via_IPv6.drawio / diagram=DSLITE+VPN Client via IPv6 / IPv4分支 | DATA:D07-4-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-018 | VPN Client 外层原生IPv6承载IPv4的回程 | 沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv4与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-087: input/10_数据转发路径图/DSLITE261022_07_DSLITE+VPN_Client_via_IPv6.drawio / diagram=DSLITE+VPN Client via IPv6 / IPv4分支 | DATA:D07-4-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-019 | VPN Client 外层原生IPv6承载IPv6的请求 | 沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv6与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-087: input/10_数据转发路径图/DSLITE261022_07_DSLITE+VPN_Client_via_IPv6.drawio / diagram=DSLITE+VPN Client via IPv6 / IPv6分支 | DATA:D07-6-REQ | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |
| DATA-020 | VPN Client 外层原生IPv6承载IPv6的回程 | 沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv6与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。 | SRC-087: input/10_数据转发路径图/DSLITE261022_07_DSLITE+VPN_Client_via_IPv6.drawio / diagram=DSLITE+VPN Client via IPv6 / IPv6分支 | DATA:D07-6-RESP | 图中IPv6链路本地隧道地址、NAT66、TCP/UDP标记需确认；不推定实测成立 |


## 交接

本方向为一级测试点提炼，尚未实际执行。相关候选并入一级汇总，方向缺口随R1评审；没有提前展开二级点或批量用例。


## 本次书写修订的候选与说明

### DATA-001 · LAN IPv4 DNS请求路径

按路径 LAN→B4 IPv4-in-IPv6→AFTR解封装/NAT44→DNSv4 定位各段观察点；UDP查询标识、内外层地址、AFTR B4标识和往返端口。正向与反向独立核对，抓包与终端实际结果对应。

说明：终端发出的 IPv4 DNS 查询和返回要关联为同一次解析事务。沿 LAN、设备及需要经过的 DS-Lite 路径观察请求和应答，确认答复回到原终端；只抓到出站查询不能说明解析完成。

### DATA-002 · LAN IPv4 DNS回程路径

按路径 DNSv4→AFTR反NAT/IPv4-in-IPv6→B4解封装→LAN 定位各段观察点；UDP查询标识、内外层地址、AFTR B4标识和往返端口。正向与反向独立核对，抓包与终端实际结果对应。

说明：终端发出的 IPv4 DNS 查询和返回要关联为同一次解析事务。沿 LAN、设备及需要经过的 DS-Lite 路径观察请求和应答，确认答复回到原终端；只抓到出站查询不能说明解析完成。

### DATA-003 · LAN 原生 IPv6 DNS请求路径

按路径 LAN IPv6→DUT原生IPv6转发→DNSv6 定位各段观察点；A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44。正向与反向独立核对，抓包与终端实际结果对应。

说明：这里检查终端使用原生 IPv6 的 DNS 往返，路径与通过 DS-Lite 传送 IPv4 的情况不同。要用同一查询标识关联请求和返回，确认终端真正收到结果，而不是混用另一条查询的答复。

### DATA-004 · LAN 原生 IPv6 DNS回程路径

按路径 DNSv6→DUT原生IPv6转发→LAN 定位各段观察点；A/AAAA查询与传输族分开；图中AFTR仅可能兼任普通路由，不执行DS-Lite解封装/NAT44。正向与反向独立核对，抓包与终端实际结果对应。

说明：这里检查终端使用原生 IPv6 的 DNS 往返，路径与通过 DS-Lite 传送 IPv4 的情况不同。要用同一查询标识关联请求和返回，确认终端真正收到结果，而不是混用另一条查询的答复。

### DATA-005 · DUT DDNS IPv4 Update URL请求路径

按路径 DUT本机IPv4更新连接→B4→AFTR NAT44→DDNSv4 定位各段观察点；更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新。正向与反向独立核对，抓包与终端实际结果对应。

说明：设备本机发起的 IPv4 DDNS 更新与 LAN 终端转发是不同来源。沿更新请求经过的 DS-Lite 和 AFTR 路径追踪响应回到更新任务，再核对服务端记录，防止只看到 HTTP 请求发出。

### DATA-006 · DUT DDNS IPv4 Update URL回程路径

按路径 DDNSv4响应→AFTR反NAT→B4→DUT 定位各段观察点；更新连接使用IPv4不意味着应发布AFTR IPv4；核对应用返回与权威AAAA实际更新。正向与反向独立核对，抓包与终端实际结果对应。

说明：设备本机发起的 IPv4 DDNS 更新与 LAN 终端转发是不同来源。沿更新请求经过的 DS-Lite 和 AFTR 路径追踪响应回到更新任务，再核对服务端记录，防止只看到 HTTP 请求发出。

### DATA-007 · DUT DDNS IPv6 Update URL请求路径

按路径 DUT原生IPv6更新连接→DDNSv6 定位各段观察点；核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应。正向与反向独立核对，抓包与终端实际结果对应。

说明：设备使用原生 IPv6 访问 DDNS 更新服务时，需要检查 IPv6 请求和响应的完整往返。这里的传输使用 IPv6 不自动证明服务端发布 AAAA 记录，记录内容仍要另行核对。

### DATA-008 · DUT DDNS IPv6 Update URL回程路径

按路径 DDNSv6响应→DUT原生IPv6 定位各段观察点；核对IPv6源地址和端口一致；不增加NAT44，HTTP200只证明收到响应。正向与反向独立核对，抓包与终端实际结果对应。

说明：设备使用原生 IPv6 访问 DDNS 更新服务时，需要检查 IPv6 请求和响应的完整往返。这里的传输使用 IPv6 不自动证明服务端发布 AAAA 记录，记录内容仍要另行核对。

### DATA-009 · VPN Server 外层IPv6承载IPv4的请求

沿 远端Client→DUT解密→LAN资源 验证内层IPv4与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：外层 IPv6 是远端 VPN Client到设备之间运送密文的网络，内层 IPv4 是被保护的实际业务。关联同一次业务在两侧的请求和响应，证明不只是握手成功，而是内层内容完整到达并返回。

### DATA-010 · VPN Server 外层IPv6承载IPv4的回程

沿 LAN资源→DUT加密→远端Client 验证内层IPv4与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：外层 IPv6 是远端 VPN Client到设备之间运送密文的网络，内层 IPv4 是被保护的实际业务。关联同一次业务在两侧的请求和响应，证明不只是握手成功，而是内层内容完整到达并返回。

### DATA-011 · VPN Server 外层IPv6承载IPv6的请求

沿 远端Client→DUT解密→LAN资源 验证内层IPv6与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：本点外层和内层都用 IPv6，但二者承担不同职责：外层运密文，内层访问授权资源。要证明内层请求及回包走了 VPN，且未从普通 IPv6 出口明文绕行。

### DATA-012 · VPN Server 外层IPv6承载IPv6的回程

沿 LAN资源→DUT加密→远端Client 验证内层IPv6与外层IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：本点外层和内层都用 IPv6，但二者承担不同职责：外层运密文，内层访问授权资源。要证明内层请求及回包走了 VPN，且未从普通 IPv6 出口明文绕行。

### DATA-013 · VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv4的请求

沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv4与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：设备作为 VPN Client，用 IPv4 地址连接对端时，外层还可能经过 DS-Lite 及 AFTR 的 IPv4 转换。检查 IPv4 内层业务在这条多层路径中的请求和返回，不能把某一层已连接当成端到端成功。

### DATA-014 · VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv4的回程

沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv4与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：设备作为 VPN Client，用 IPv4 地址连接对端时，外层还可能经过 DS-Lite 及 AFTR 的 IPv4 转换。检查 IPv4 内层业务在这条多层路径中的请求和返回，不能把某一层已连接当成端到端成功。

### DATA-015 · VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv6的请求

沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv6与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：这里保护的是 IPv6 业务，但 VPN 对端地址采用 IPv4，外层通过 DS-Lite 和 AFTR。要分别识别“被保护的 IPv6”和“承载它的 IPv4”，核对对端解密后的业务及返回，避免按地址族名称混淆路径。

### DATA-016 · VPN Client 外层IPv4经DS-Lite/AFTR NAT44承载IPv6的回程

沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv6与外层IPv4经DS-Lite/AFTR NAT44各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：这里保护的是 IPv6 业务，但 VPN 对端地址采用 IPv4，外层通过 DS-Lite 和 AFTR。要分别识别“被保护的 IPv6”和“承载它的 IPv4”，核对对端解密后的业务及返回，避免按地址族名称混淆路径。

### DATA-017 · VPN Client 外层原生IPv6承载IPv4的请求

沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv4与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：VPN 外层直接走原生 IPv6，内部承载 IPv4 业务。用实际报文确认没有错误绕到 IPv4 外联路径，再关联业务请求和回包，证明这组内外地址族组合确实可用。

### DATA-018 · VPN Client 外层原生IPv6承载IPv4的回程

沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv4与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：VPN 外层直接走原生 IPv6，内部承载 IPv4 业务。用实际报文确认没有错误绕到 IPv4 外联路径，再关联业务请求和回包，证明这组内外地址族组合确实可用。

### DATA-019 · VPN Client 外层原生IPv6承载IPv6的请求

沿 LAN→DUT VPN封装→对端Server解密→对端LAN资源 验证内层IPv6与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：VPN 外层直接使用原生 IPv6，内部也是 IPv6 业务。分别观察外层密文及两端内层流量，确认回程和受控策略一致；不能仅凭两处都出现 IPv6 地址就认定业务经过 VPN。

### DATA-020 · VPN Client 外层原生IPv6承载IPv6的回程

沿 对端LAN资源→Server加密→DUT解密/还原→LAN 验证内层IPv6与外层原生IPv6各段地址、加密及返回归属；通过HTTP实际响应/内容和两端抓包判定。图示NAT66和fe80隧道地址不作为已确认实现，按当前路由策略另核对。

说明：VPN 外层直接使用原生 IPv6，内部也是 IPv6 业务。分别观察外层密文及两端内层流量，确认回程和受控策略一致；不能仅凭两处都出现 IPv6 地址就认定业务经过 VPN。
