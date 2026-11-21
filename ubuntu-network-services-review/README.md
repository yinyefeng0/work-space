# 样机拨号上网服务评估

日期：2026-11-18（Asia/Shanghai）。目标：`192.168.250.20`，Docker 容器 `ubuntu22`。

本目录保存本轮六项服务的只读评估。未安装替代软件、重启服务、修改配置或触发样机重拨。

2026-11-21 更新：已在目标主机新增隔离候选容器 `accel-ppp-lab`（Ubuntu 22.04 + accel-ppp 1.14.0 + BIND9 + dnsmasq），状态 healthy，完成私有虚拟链路双栈拨号、DHCPv6 IA_NA/PD 与重拨回收测试。现有 `ubuntu22` 未重启，现网两条 PPPoE 会话进程保持不变。候选使用 `network=none`，尚未接入物理样机/外网，AFTR 与 DNS 同步轮换仍待实施。部署及管理见 [旁路容器说明](accel-ppp-lab/README.md)。以下评估内容保留 11 月 18 日的检查基线。

同日后续切换已完成。`ubuntu22` 已停止，新 `accel-ppp-lab` 使用宿主机网络，运行同步后的 PPPoE/pppd、AFTR、BIND9、Dibbler、radvd 和 dnsmasq。原隔离容器保留为停止状态的 `accel-ppp-lab-isolated`。接管使用约 67 MB 的可传输镜像，配置包单独保存。见 [宿主机网络接管记录](accel-ppp-lab/宿主机网络接管.md)。

现网最终切换至 accel-ppp 1.14.0。当前 `accel-ppp-lab` 启动 `accel-pppd`，上一段的过渡容器已改名为 `accel-ppp-lab-legacy` 并停机保留。见 [accel-ppp 接管现网](accel-ppp-lab/accel-ppp-接管.md)。

- [现网检查与优化建议](现网检查与优化建议.md)：PPPoE、Dibbler、dnsmasq、radvd、BIND9、AFTR 的现状及处理优先级。
- [替代方案对比](替代方案对比.md)：保留组合、accel-ppp、Kea、VPP 的适用范围及验证要求。
- [AFTR NAT 地址建议](AFTR-NAT地址建议.md)：推荐 `30.0.0.50`，以及未来切换时必须同步考虑的配置。
- `evidence/`：检查时的配置摘录和运行状态，不包含 PPP 认证文件或 SSH 密码。

推荐方向：少量样机功能测试先处理地址冲突、重复实例和重拨恢复；需要长期多样机并行时，优先旁路验证 **accel-ppp + BIND9 + 独立 AFTR**。IPoE/DHCPv4 可继续使用 dnsmasq。需要更复杂 DHCP 选项或 API 管理时，再评估 Kea。

**当前最优先问题：`30.0.0.40` 同时是本机 DNS 地址和 AFTR NAT 池地址。** 这一冲突在前次新增 IPv4 DNS 时未被识别。本次确认实际路由优先走 `table local`，而不是 `aftr0`。建议保留用户要求的 DNS 地址，把 AFTR NAT 池另行规划为 `30.0.0.50`；尚未执行迁移。
