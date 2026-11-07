> 沿用已完成的 v2 分析；本次仅修改表述并补充说明，原文引证与历史记录保真。当前候选表述以文末修订节和设计记录为准。

> v2 继承原始分析与证据；其中具体发现保留为展开依据。当前一级目标以本目录《一级测试点汇总表》为准，原文旧一级编号通过《层级调整映射》追溯。

# 08_WorkFlow分析 · DSLite v1 草稿

状态：部分完成。已解析DNS成功泳道，并基于真实范围和缺陷推导4条组合流程；后者标AI推导待确认。

## 原泳道节点与有限业务路径

| 节点/边 | 原文 | 角色/连接 |
| --- | --- | --- |
| v103 | LAN Client / 192.168.1.100 |  →  |
| v107 | ① DNS 查询发起 192.168.1.100:1234 → 8.8.8.8:53 |  →  |
| v116 | ⑩ LAN 客户端收到应答 8.8.8.8:53 → 192.168.1.100:1234 |  →  |
| v104 | DUT / B4 |  →  |
| v108 | ② br0 接收 IPv4 报文 路由到 DS-Lite 接口 |  →  |
| v109 | ③ B4 IPv4-in-IPv6 封装 通过 ppp1 发往 AFTR |  →  |
| v115 | ⑨ B4 IPv6 解封装 经 br0 转发 IPv4 |  →  |
| v105 | AFTR Server |  →  |
| v110 | ④ AFTR 解封装 + NAT44 记录 B4 标识与端口映射 |  →  |
| v111 | ⑤ 经 WAN 发送 IPv4 30.0.0.40:3234 → 8.8.8.8:53 |  →  |
| v113 | ⑦ WAN 接收回包 查 NAT44 映射表 |  →  |
| v114 | ⑧ 反向 NAT + IPv6 封装 发往 B4 的 WAN IPv6 |  →  |
| v106 | Internet / DNS 8.8.8.8 |  →  |
| v112 | ⑥ DNS 服务处理 返回 DNS 应答 |  →  |
| e117 | 原始 IPv4 | v107 → v108 |
| e118 | br0 → dslite | v108 → v109 |
| e119 | 报文② IPv4-in-IPv6 | v109 → v110 |
| e120 | 建立 NAT44 映射 | v110 → v111 |
| e121 | 报文③ | v111 → v112 |
| e122 | 报文④ | v112 → v113 |
| e123 | NAT 查表 | v113 → v114 |
| e124 | 报文⑤ IPv4-in-IPv6 | v114 → v115 |
| e125 | 报文⑥ | v115 → v116 |
| v126 | 范围：一次 UDP/53 DNS 查询；PPPoE 已完成、AFTR 地址已知。未画：地址获取和重拨、多客户端与多 B4、NAT 会话过期、TCP、入站 VPN 和异常流程。 |  →  |


输入成功路线：v107→v108→v109→v110→v111→v112→v113→v114→v115→v116，唯一主路径FLOW:P01。零次DNS请求不能完成一次DNS业务目标，参考图没有循环/失败/取消/重试定义，不机械补分支。

## AI推导的组合场景与初态

| 单元 | 起点与完整顺序 | 差异/等价结论 |
| --- | --- | --- |
| FLOW:P02 | 先在DS-Lite注册DDNS，再导出并导入WG/OpenVPN配置，建立VPN业务，同时分别进行IPv4/IPv6 SIP注册及双向通话；核对发布地址、握手、内层资源和SIP/RTP彼此独立成功，不能用任一页面Connected替代其他结果。 | 顺序、起态或业务出口不同，独立保留；当前规则待确认 |
| FLOW:P03 | 从VPN数据和语音已工作的初态，登录/注销/切换DDNS 供应商，观察Endpoint策略、VPN既有/新连接及Voice是否被错误重启；对旧任务与新地址更新的先后仅提出测试目标，产品行为待确认。 | 顺序、起态或业务出口不同，独立保留；当前规则待确认 |
| FLOW:P04 | 三业务运行时发生WAN断开并重新获取不同IPv6/PD，分别核对DDNS新AAAA、VPN新Endpoint/客户端重连、SIP重新注册及RTP；旧IPv6字面配置不能自动跟随地址变化，自动重连能力和时限需确认。 | 顺序、起态或业务出口不同，独立保留；当前规则待确认 |
| FLOW:P05 | DDNS保持启用，Voice使用IPv4 SIP及双向RTP，同时VPN传送IPv4/IPv6业务；按当前QoS策略观察信令、媒体、吞吐、重传和资源，不发明通话质量/吞吐数值门限。 | 顺序、起态或业务出口不同，独立保留；当前规则待确认 |


这些是一级组合思想，不是人工指定的典型用例，也不是已确认业务流程。

## 一级候选与证据

| 候选 | 测试点 | 测试思想 | 来源与具体位置 | 覆盖单元 | 未知项 |
| --- | --- | --- | --- | --- | --- |
| FLOW-001 | LAN DNS 查询完整业务闭环 | 按原泳道 LAN Client→B4→AFTR→DNS Server→AFTR→B4→LAN Client，关联同一查询的标识、NAT映射及最终应答；流程仅含成功路径，不代替异常/账号业务流程。 | SRC-080: input/09_业务流程泳道图/示例_业务流程泳道图.drawio / diagram=2-业务流程泳道图 / v107–v116,e117–e125 | FLOW:P01 | 参考示例待确认；取消、DNS失败及重试未定义 |
| FLOW-002 | 先 DDNS 后 VPN 并行 Voice 的端到端组合 | 先在DS-Lite注册DDNS，再导出并导入WG/OpenVPN配置，建立VPN业务，同时分别进行IPv4/IPv6 SIP注册及双向通话；核对发布地址、握手、内层资源和SIP/RTP彼此独立成功，不能用任一页面Connected替代其他结果。 | SRC-001: input/form-data.json / project.本轮模块边界；SRC-038: input/02_Buglist/Bugzilla_1304139.json / fields.Summary；SRC-044: input/02_Buglist/Bugzilla_1328050.json / fields.Summary；SRC-043: input/02_Buglist/Bugzilla_1313990.json / fields.Summary；SRC-014: input/02_Buglist/Bugzilla_1206755.json / fields.Summary | FLOW:P02 | AI基于范围与缺陷推导的组合流程；不是输入中已有的已确认泳道图 |
| FLOW-003 | 先 VPN/Voice 后更新 DDNS 的事件作用范围 | 从VPN数据和语音已工作的初态，登录/注销/切换DDNS 供应商，观察Endpoint策略、VPN既有/新连接及Voice是否被错误重启；对旧任务与新地址更新的先后仅提出测试目标，产品行为待确认。 | SRC-001: input/form-data.json / project.本轮模块边界；SRC-028: input/02_Buglist/Bugzilla_1291069.json / fields.Summary；SRC-038: input/02_Buglist/Bugzilla_1304139.json / fields.Summary；SRC-042: input/02_Buglist/Bugzilla_1308217.json / fields.Summary | FLOW:P03 | AI基于范围与缺陷推导的组合流程；不是输入中已有的已确认泳道图 |
| FLOW-004 | 三业务运行中 WAN 重拨及地址更新的恢复 | 三业务运行时发生WAN断开并重新获取不同IPv6/PD，分别核对DDNS新AAAA、VPN新Endpoint/客户端重连、SIP重新注册及RTP；旧IPv6字面配置不能自动跟随地址变化，自动重连能力和时限需确认。 | SRC-001: input/form-data.json / project.本轮模块边界；SRC-038: input/02_Buglist/Bugzilla_1304139.json / fields.Summary；SRC-042: input/02_Buglist/Bugzilla_1308217.json / fields.Summary；SRC-040: input/02_Buglist/Bugzilla_1304156.json / fields.Summary | FLOW:P04 | AI基于范围与缺陷推导的组合流程；不是输入中已有的已确认泳道图 |
| FLOW-005 | IPv4 SIP/RTP 与 VPN 数据并发的资源竞争 | DDNS保持启用，Voice使用IPv4 SIP及双向RTP，同时VPN传送IPv4/IPv6业务；按当前QoS策略观察信令、媒体、吞吐、重传和资源，不发明通话质量/吞吐数值门限。 | SRC-001: input/form-data.json / project.本轮模块边界；SRC-014: input/02_Buglist/Bugzilla_1206755.json / fields.Summary；SRC-015: input/02_Buglist/Bugzilla_1216583.json / fields.Summary；SRC-029: input/02_Buglist/Bugzilla_1291549.json / fields.Summary | FLOW:P05 | AI基于范围与缺陷推导的组合流程；不是输入中已有的已确认泳道图 |


## 交接

本方向为一级测试点提炼，尚未实际执行。相关候选并入一级汇总，方向缺口随R1评审；没有提前展开二级点或批量用例。


## 本次书写修订的候选与说明

### FLOW-001 · LAN DNS 查询完整业务闭环

按原泳道 LAN Client→B4→AFTR→DNS Server→AFTR→B4→LAN Client，关联同一查询的标识、NAT映射及最终应答；流程仅含成功路径，不代替异常/账号业务流程。

说明：终端发出的 IPv4 DNS 查询和返回要关联为同一次解析事务。沿 LAN、设备及需要经过的 DS-Lite 路径观察请求和应答，确认答复回到原终端；只抓到出站查询不能说明解析完成。

### FLOW-002 · 先 DDNS 后 VPN 并行 Voice 的端到端组合

先在DS-Lite注册DDNS，再导出并导入WG/OpenVPN配置，建立VPN业务，同时分别进行IPv4/IPv6 SIP注册及双向通话；核对发布地址、握手、内层资源和SIP/RTP彼此独立成功，不能用任一页面Connected替代其他结果。

说明：按 DDNS 发布、VPN 连接、语音注册及通话的顺序建立组合业务，验证上一个阶段确实为下一个阶段提供了可用条件。每一环保留独立结果，不能因为最后某个页面正常而倒推所有中间环节成功。

### FLOW-003 · 先 VPN/Voice 后更新 DDNS 的事件作用范围

从VPN数据和语音已工作的初态，登录/注销/切换DDNS 供应商，观察Endpoint策略、VPN既有/新连接及Voice是否被错误重启；对旧任务与新地址更新的先后仅提出测试目标，产品行为待确认。

说明：VPN 和语音已经运行时，再更新 DDNS，检查更新事件的影响范围。既有 VPN 会话和新建连接可能有不同表现，需要分开看；不能无依据要求每次域名更新都重启所有相关服务。

### FLOW-004 · 三业务运行中 WAN 重拨及地址更新的恢复

三业务运行时发生WAN断开并重新获取不同IPv6/PD，分别核对DDNS新AAAA、VPN新Endpoint/客户端重连、SIP重新注册及RTP；旧IPv6字面配置不能自动跟随地址变化，自动重连能力和时限需确认。

说明：WAN 地址或下发前缀变化后，DDNS、VPN 连接地址和 SIP 账号都可能需要更新。分别检查旧连接、新建连接及三个业务的恢复，不用其中一个业务重新可用来代表全部恢复。

### FLOW-005 · IPv4 SIP/RTP 与 VPN 数据并发的资源竞争

DDNS保持启用，Voice使用IPv4 SIP及双向RTP，同时VPN传送IPv4/IPv6业务；按当前QoS策略观察信令、媒体、吞吐、重传和资源，不发明通话质量/吞吐数值门限。

说明：语音和 VPN 并发时可能竞争转发、带宽或处理资源。分别检查语音媒体和两类内层 VPN 业务是否仍可服务，质量及资源只按已有门限评价；未定义的吞吐或时延不编造通过标准。
