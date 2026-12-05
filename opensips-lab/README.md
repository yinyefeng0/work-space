# OpenSIPS SIP 实验环境

本项目记录 `accel-ppp-lab-legacy` 中 OpenSIPS 3.4.3 的安装、使用和故障处理。
实验服务地址为 IPv4 `30.0.0.10` 和 IPv6 `2010::1`。本地账号样例包含 `100`、`200`、`300`，现网另有 `400`、`500`、`600`。

## 服务端口

| 用途 | 地址 |
| --- | --- |
| SIP over UDP | `sip:30.0.0.10:5060` |
| SIP over TCP | `sip:30.0.0.10:5060;transport=tcp` |
| SIP over TLS | `sips:30.0.0.10:5061;transport=tls` |
| IPv6 SIP over UDP | `sip:[2010::1]:5060` |
| IPv6 SIP over TCP | `sip:[2010::1]:5060;transport=tcp` |
| IPv6 SIP over TLS | `sips:[2010::1]:5061;transport=tls` |

容器使用 host 网络，`30.0.0.10` 来自 `wan` 网卡。项目的 [opensips.cfg](opensips.cfg) 与容器内实际使用的 `/etc/opensips/opensips.cfg` 已同步，包含跨栈 INVITE 和 UPDATE 的修复，以及 TLS 注册连接复用。账号样例见 [opensipsdb/subscriber](opensipsdb/subscriber)。

## 安装和迁移

源容器 `ubuntu22` 已包含经过验证的 OpenSIPS 3.4.3 安装。迁移时复制以下目录和文件，并保留相同的绝对路径。

```sh
docker exec ubuntu22 tar -C /usr/local -cf - sbin/opensips lib64/opensips share/opensips \
  | docker exec -i accel-ppp-lab-legacy tar -C /usr/local -xf -
docker exec accel-ppp-lab-legacy mkdir -p /etc/opensips/opensipsdb /etc/opensips-tls /run/opensips
```

将证书和私钥放到 `/etc/opensips-tls/opensips.crt`、`/etc/opensips-tls/opensips.key`，并设置私钥权限为 `600`。迁移时同时按下文的桥接参数准备 RTPProxy，确认其控制 socket 可用，再启动 OpenSIPS。使用本项目配置前先检查语法。

```sh
/usr/local/sbin/opensips -C -f /etc/opensips/opensips.cfg
/usr/local/sbin/opensips -f /etc/opensips/opensips.cfg -P /run/opensips/opensips.pid
```

## 基本使用

软电话新增三个 SIP 账户。

```text
服务器: 30.0.0.10
账号: 100 / 200 / 300
密码: 与账号相同
UDP/TCP 端口: 5060
TLS 端口: 5061
```

注册成功后，`100`、`200`、`300` 可以互相呼叫。INVITE、ACK、BYE、CANCEL 和基本的订阅通知按注册位置转发。三台终端可以分别建立两方通话。真正的三方混音会议需要会议服务器或媒体服务器，OpenSIPS 本身负责 SIP 信令代理。

## TLS 和 SIPS

`tls_openssl`、`tls_mgm` 和 `proto_tls` 提供 SIP over TLS。SIPS 是 SIP URI 和路由语义，客户端使用 `sips:100@30.0.0.10:5061`，传输选择 TLS。

服务端使用证书和私钥配置 TLS 域。生产环境应替换为带有 `30.0.0.10` 或实际域名 SAN 的证书。客户端校验证书时，把签发 CA 导入软电话信任库。

OpenSSL 3 支持 TLS 版本范围配置。为了兼容常见软电话，同时拒绝不安全的 TLS 1.0 和 1.1，建议使用 TLS 1.2 到 TLS 1.3 的范围。OpenSIPS 3.4 的参数写法如下，若本地构建不接受范围，使用 `TLSv1_2` 作为兼容回退值。

```opensips
modparam("tls_mgm", "tls_method", "[default]TLSv1_2-TLSv1_3")
```

验证 TLS 监听和版本。

```sh
ss -lntup | grep -E '5060|5061'
openssl s_client -connect 30.0.0.10:5061 -tls1_2
openssl s_client -connect 30.0.0.10:5061 -tls1_3
```

### Linphone 的 TLS 注册证书校验失败

Windows 上的 Linphone 通过 UDP 可以注册 `600`，改用 `sips:30.0.0.10:5061` 后显示连接失败。OpenSIPS 在 TLS 握手阶段收到 `bad certificate`。原证书是 `CN=lwy` 的自签名证书，缺少 SAN。用 OpenSSL 验证时，默认信任链检查返回 `self-signed certificate`，指定信任原证书后，校验 IP `30.0.0.10` 仍返回 `IP address mismatch`。

现网已换成实验 CA 签发的服务端证书，SAN 包含 `30.0.0.10`、`2010::1` 和 `sip.local`。重启 OpenSIPS 后，使用实验 CA 对 IPv4 和 IPv6 的 `5061` 做了严格的证书链和 IP 校验，并使用 `600` 对现网完成带鉴权的零有效期 REGISTER，收到 `200 OK`。此探测用于验证鉴权，不创建长期注册。原证书和私钥备份在容器的 `/etc/opensips-tls/backup-linphone.pix8iLGY`。 [Linphone 证书校验设置](https://download.linphone.org/snapshots/docs/liblinphone/latest/c%2B%2B/group__group__provisioning__configuration__key.html)

`192.168.250.50` 上的 Linphone 使用 `C:\Program Files\Linphone\share\linphone\rootca.pem` 作为 CA 文件。退出 Linphone（包括托盘进程），备份这个文件，用管理员权限将 [实验 CA 公共证书](opensips-lab-root-ca.pem) 的完整 PEM 文本追加到文件末尾，再启动 Linphone。注册保留 **Transport** `TLS`、**Domain** `30.0.0.10` 和 **Registrar URI** `sips:30.0.0.10:5061`。客户端手动配置后，OpenSIPS 确认 Linphone Desktop 6.2.5 的 `600` 已在 `tls:30.0.0.10:5061` 上注册。

Linphone 第一次通过 TLS 注册时，Contact 为 `sip:600@30.0.0.50:9447;transport=tls`。当时 `linphonerc` 中 `[proxy_0]` 的 `reg_proxy` 已使用 `sips:`，`reg_identity` 仍使用 `sip:`。完全退出 Linphone 并备份 `%LOCALAPPDATA%\linphone\linphonerc` 后，可以将该节中的账号身份改为 `reg_identity="600" <sips:600@30.0.0.10>`，再重新打开 Linphone。切换账号身份为 `sips:` 后，现网查询到 `600` 的新 Contact 为 `sips:600@30.0.0.50:5481`，`Socket` 是 `tls:30.0.0.10:5061`。端口会随重连变化，复测时以 `opensips-cli -x mi ul_show_contact location 600` 返回的 URI 前缀和传输为准。 [Liblinphone 账号配置](https://download.linphone.org/snapshots/docs/liblinphone/5.5/c/group__group__provisioning__configuration__key.html)

### PhonerLite 的 REGISTER URI 测试

在隔离 OpenSIPS 监听端口上测试了 PhonerLite 3.46 的 `sipper.ini`。基线配置用 `ConnectionType=2` 发起 TLS 连接。随后分别给 `Gateway` 或 `Realm` 加 `sips:` 前缀，并打开 `ContactFromRequestURI=1` 做单项和组合测试。所有测试均通过 TLS 送出 REGISTER，但 Request-URI、From、To 和 Contact 仍使用 `sip:`，Contact 继续携带 `transport=tls`。目前未找到 PhonerLite 3.46 支持把注册 Contact 切换到 `sips:` 的配置项。这组测试可用 PhonerLite 作为 SIP over TLS 的对照，SIPS 注册已在 Linphone 验证。 [PhonerLite 配置说明](https://lite.phoner.de/config_en.htm) · [PhonerLite 配置文件说明](https://lite.phoner.de/provisioning_en.htm)

### 100 与 400 的 UDP、TLS 和 SIPS 呼叫测试

2026 年 12 月 5 日在 `accel-ppp-lab-legacy` 的 OpenSIPS 3.4.3 上测试。`100` 的 TP-Link SIP 栈通过 TLS 登记 `sips:100@31.0.0.66:5061;transport=TLS`，`400` 的 PhonerLite 通过 UDP 登记 `sip:400@30.0.0.100:6054`。测试客户端使用这两个账号发起呼叫，被叫是实际注册的终端。三组呼叫都收到 `180 Ringing`，随后由测试端发送 CANCEL，INVITE 以 `487 Request Terminated` 结束。测试覆盖 INVITE、振铃和取消的 SIP 信令，通话和 SRTP 未验证。

| 呼叫 | 主叫到 OpenSIPS | OpenSIPS 到被叫 | 结果 |
| --- | --- | --- | --- |
| `400` 拨 `sip:100` | UDP 明文到 `30.0.0.10:5060` | TLS 到 `31.0.0.66:5061` | `100` 振铃。用相同配置隔离复测并在 TLS 被叫端读取报文，转发的 Request-URI 被改为 `sips:`。 |
| `100` 拨 `sip:400` | TLS 到 `30.0.0.10:5061` | UDP 明文到 `30.0.0.100:6054` | `400` 振铃。现网抓到 `INVITE sip:400@30.0.0.100:6054`，符合普通 SIP 呼叫的传输要求。 |
| `100` 拨 `sips:400` | TLS 到 `30.0.0.10:5061` | UDP 明文到 `30.0.0.100:6054` | `400` 振铃。现网抓到相同的 `INVITE sip:400@30.0.0.100:6054`，确认发生了 SIPS 降级。 |

按 RFC 5630，普通 `sip:` 呼叫可以在不同跳使用 UDP 和 TLS。`400` 拨 `sip:100` 时，代理应将登记的 `sips:` Contact 转成 `sip:` Request-URI，并通过 TLS 发给 `100`。`100` 拨 `sips:400` 时，400 只有 `sip:` Contact，代理应返回 `480 Temporarily Unavailable`，建议附带 `Warning: 380 "SIPS Not Allowed"`。SIPS 注册支持接收 SIPS 呼叫，是否拒绝普通 `sip:` 呼叫取决于终端或代理的策略。 [RFC 5630 §5.1](https://www.rfc-editor.org/rfc/rfc5630.html#section-5.1) · [RFC 5630 §5.3](https://www.rfc-editor.org/rfc/rfc5630.html#section-5.3)

在 Linphone 的 `600` 改用 SIPS 注册后，客户端日志记录了 `INVITE sips:400@30.0.0.10 SIP/2.0`。使用同一账号和目标复测时，测试客户端经 TLS 1.3 发出该 INVITE，现网抓到 OpenSIPS 从 `30.0.0.10:5060` 以 UDP 明文发送 `INVITE sip:400@30.0.0.100:6054 SIP/2.0`。出站报文的 `To` 仍为 `sips:400@30.0.0.10`，降级发生在 Request-URI 和传输上。`400` 返回 `180 Ringing` 后取消了测试呼叫。

### 100 与 400 在不同注册方式下的协议预期

以下矩阵按 RFC 5630 推导。`100` 固定登记 `sips:` Contact，`400` 每次只使用表中的一种注册方式。注册方式与 INVITE 的 Request-URI 分开判断。表中的振铃表示信令满足转发条件，仍取决于终端在线状态和本地策略。实际测试结果见上一节。 [RFC 5630 §5.1](https://www.rfc-editor.org/rfc/rfc5630.html#section-5.1) · [RFC 5630 §5.3](https://www.rfc-editor.org/rfc/rfc5630.html#section-5.3)

#### 400 呼叫 100

| 400 的注册方式 | 400 → OpenSIPS | OpenSIPS → 100 | 协议预期 |
| --- | --- | --- | --- |
| UDP 明文，`sip:` Contact | `INVITE sip:100@…`，UDP 明文 | 保持 `sip:` Request-URI，TLS 加密 | `100` 接受普通 SIP 时可振铃。`100` 只接受 SIPS 时应返回 `480`，建议附带 `381 SIPS Required`。 |
| SIP over TLS，`sip:` Contact | `INVITE sip:100@…`，TLS 加密 | 保持 `sip:` Request-URI，TLS 加密 | 两跳都加密。`100` 接受普通 SIP 时可振铃，严格要求 SIPS 时应返回 `480`。 |
| SIPS，`sips:` Contact | `INVITE sips:100@…`，TLS 加密 | 保持 `sips:` Request-URI，TLS 加密 | 两跳均能使用 TLS 时可振铃。若任一跳无法使用 TLS，呼叫应失败。 |

#### 100 呼叫 400

`100` 在以下两种呼叫中均通过 TLS 向 OpenSIPS 发送 INVITE。

| 400 的注册方式 | 100 拨 `sip:400` | 100 拨 `sips:400` |
| --- | --- | --- |
| UDP 明文，`sip:` Contact | OpenSIPS 通过 UDP 明文转发 `sip:` INVITE，`400` 可振铃。 | 代理应拒绝并返回 `480`，建议附带 `380 SIPS Not Allowed`。 |
| SIP over TLS，`sip:` Contact | 若代理复用 400 的 TLS 注册连接，两跳都加密，转发的 Request-URI 保持 `sip:`，`400` 可振铃。 | 代理应返回 `480`，建议附带 `380 SIPS Not Allowed`。可用的 TLS 连接本身无法替代 `sips:` Contact。 |
| SIPS，`sips:` Contact | OpenSIPS 应用 TLS 转发 `sip:` INVITE。若 `400` 只接受 SIPS，应返回 `480`，建议附带 `381 SIPS Required`。 | OpenSIPS 应用 TLS 转发 `sips:` INVITE。两跳均能使用 TLS 时，`400` 可振铃。 |

现网只完成了 `400` 使用 UDP 注册时的双向测试，包含 `100` 分别拨 `sip:400` 和 `sips:400`。两张表中 `400` 使用 SIP over TLS 或 SIPS 注册的组合仍待实机验证。

## SRTP

SRTP 的密钥和加密方式由终端协商，例如 SDP 中的 `a=crypto` 或 DTLS-SRTP。现网 OpenSIPS 在跨栈呼叫中改写 SDP 的媒体地址和端口，由 RTPProxy 转发媒体包。SRTP 终止和会议混音需要相应的媒体服务。

## IPv4 与 IPv6 呼叫修复

### 初始 INVITE 返回 Bad SDP

`200` 走 IPv4、`100` 走 IPv6 时，OpenSIPS 已能跨栈转发 SIP，但发往 `100` 的 SDP 仍可能保留 IPv4 的会话级 `c=` 和 `o=`。复现时，原配置只改写了媒体级 `c=`，IPv6 终端收到的 SDP 地址族不一致。实验环境的 RTPProxy 1.2.1 也不支持 OpenSIPS 自动桥接所需的协议扩展。

- RTPProxy 通过 Unix socket `/var/run/rtpproxy/rtpproxy.sock` 接收控制命令。桥接参数为 `-l 30.0.0.10 -6 /2010::1 -m 30000 -M 39999`，其中 `i` 是 IPv4 媒体接口，`e` 是 IPv6 媒体接口。
- 初始带 SDP 的 INVITE 在 `lookup("location", "method-filtering")` 后设置 `t_on_branch("RTPPROXY_OFFER")`。分支按来源地址和实际目标 URI 的地址族选用桥接方向。
- IPv4→IPv6 使用 `rtpproxy_offer("iesco")`，回程 SDP 使用 `rtpproxy_answer("eisco")`。IPv6→IPv4 反向使用这组参数。`s` 强制对称 RTP，`c` 同步改写会话级 `c=`，`o` 改写 `o=`。RTPProxy 同时更新媒体地址和端口。直连的同栈呼叫沿用原来的媒体路径，TLS NAT 场景需要时也会启用媒体中继。 [OpenSIPS 3.4 RTPProxy 文档](https://docs.opensips.org/manual/3-4/modules/rtpproxy/)

验证时，发往 `100` 实机的 INVITE 中两级 `c=` 和 `o=` 都是 IPv6，媒体地址为 `2010::1`。`100` 返回 `180 Ringing` 后取消了这次测试呼叫。`500` 和 `600` 的自动测试覆盖 IPv4→IPv6、IPv6→IPv4 和两种同栈组合，双向 RTP 全部通过。`400`、`500`、`600` 均分别通过了 IPv4 和 IPv6 的注册测试。

### 接通后 UPDATE 保留 IPv4，通话中断

初始 INVITE 修好后，`400`（IPv4）拨 `300`（IPv6）仍在接通后发出带 IPv4 SDP 的 UPDATE。原因是对话内请求完成 `loose_route()` 后直接转发，绕过了 RTPProxy。

现网在对话内路由中也让**带 SDP 的 UPDATE 和 re-INVITE**进入 `RTPPROXY_OFFER`，由同一套分支逻辑处理请求及带 SDP 的应答。无 SDP 的 UPDATE 按原路转发。BYE 和初始 CANCEL 按现网路由调用 `rtpproxy_unforce()` 释放媒体会话。

实机复测中，发往 `300` 的 UPDATE 中 `c=`、`o=` 和 `a=rtcp` 均为 IPv6。`300` 返回 `200 OK`，回给 `400` 的 SDP 改为 IPv4。抓包确认 UPDATE 后双向 RTP 持续，检查时通话已超过一分钟。两次路由修复均已在现网热加载，已有 SIP 注册得到保留。

## TLS 来电与 STUN

### 400 拨 600 返回 477 的原因

`600` 所在电脑的内网地址是 `192.168.1.102`，通过 `192.168.1.1` 后，OpenSIPS 看到的 TLS 对端地址是 `31.0.0.73`。原来 `600` 的 TLS 注册虽然返回 `200 OK`，但 `Contact` 仍是 `sip:600@192.168.1.102:65049;transport=tls`。OpenSIPS 查到该记录后尝试连接内网地址，INVITE 返回 `477 Send failed`。同一客户端使用 UDP 时，曾登记为可达的 `sip:600@31.0.0.73:5075`。这次排查未确认 UDP Contact 是由客户端自己填写还是由路由器 SIP ALG 改写。

### 已部署的 STUN 服务

| 项目 | 现网值 |
| --- | --- |
| Windows 主机 | 管理地址 `192.168.250.30`，实验网地址 `30.0.0.100` |
| STUN 端点 | `30.0.0.100:3479/UDP` |
| 程序与服务 | Stuntman 1.2.16，Windows 服务 `LabStun`，自动启动 |
| 安装路径 | `C:\ProgramData\Stuntman` |
| 防火墙来源范围 | `30.0.0.0/24`、`31.0.0.0/24` |

UDP `3478` 由 `TACS.exe` 占用，测试响应没有提供标准 STUN 客户端需要的映射地址。新服务使用 `3479`，原有进程仍在监听 `3478`。从 OpenSIPS 主机和测试 PC 发出真实的 Binding 请求，均收到 `Binding Success` 和正确的 `XOR-MAPPED-ADDRESS`。 [Stuntman 官方文档](https://www.stunprotocol.org/) [STUN 标准 RFC 8489](https://www.rfc-editor.org/rfc/rfc8489.html#section-6.3.2)

需要在这台 Windows PC 上重装时，按 [Windows STUN 部署手册](stun-windows/README.md) 下载并校验 Stuntman、注册 `LabStun` 服务、配置防火墙，再从另一台机器发 Binding 请求验证。服务启动源码也已归档到项目中。

在 `600` 的 PhonerLite 配置档中，打开 **Configuration → Server → STUN Server**，填写 `30.0.0.100:3479`，保存后重新注册。`Proxy/Registrar` 仍使用原来的 OpenSIPS 地址。调试日志中的 STUN 目标应显示 `30.0.0.100:3479`，只填 IP 时会使用默认的 `3478`。 [PhonerLite 配置说明](https://lite.phoner.de/config_en.htm) [PhonerLite 作者关于 STUN 端口的说明](https://forum.phoner.de/cgi-bin/yabb2/YaBB.pl?num=1495698023)

### 启用 STUN 后的验证结果

用户确认启用 STUN 后，`400` 已能拨通 `600`。随后查询到 `600` 仍使用 TLS，注册 `Contact` 为 `sip:600@31.0.0.73:52923;transport=tls`，正好对应 OpenSIPS 已建立的 TLS 连接 `30.0.0.10:5061 ↔ 31.0.0.73:52923`。动态端口会随重连变化，排查时以当时的 `Contact` 和连接记录为准。

服务端记录了 INVITE 的 `200 OK`。同一时段还出现过向 `31.0.0.73:5076` 发送 TLS 报文失败，日志无法单独确定是哪种 SIP 请求。若再出现接通后断线，应对照 PhonerLite 日志中 INVITE 的 `200 OK` 所携带的 `Contact`、随后 ACK 或 BYE 的目标，以及原始 SDP 的 `c=` 和 `m=audio`。`Contact` 用于 SIP 信令，`c=` 和 `m=audio` 用于媒体地址和端口。是否改写原始 SDP 需看客户端实际发包。

### DS-Lite 切换后恢复 TLS 来电

`600` 的上游改用 DS-Lite 后，IPv4 流量经同一容器中的 AFTR 送达 OpenSIPS。AFTR 为 TLS 连接分配的 TCP 源端口可能与 PhonerLite 登记的 Contact 端口不同。故障时，`600` 登记了 `30.0.0.50:60112`，服务端的实际 TLS 对端是 `30.0.0.50:12288`。日志确认 OpenSIPS 尝试向 `60112` 发送 INVITE 时失败。 [DS-Lite 标准 RFC 6333](https://www.rfc-editor.org/rfc/rfc6333.html)

现网 OpenSIPS 已加载 `nathelper`。TLS REGISTER 的 Contact 与连接源地址或端口不一致时，`fix_nated_register()` 将实际来源保存为 `Received`。后续来电按 `Received` 复用已建立的 TLS 连接。对话建立和更新时也会处理 Contact，同栈 TLS NAT 呼叫通过 RTPProxy 中继媒体。此次新增模块通过单独重启 OpenSIPS 生效，AFTR 保持运行。 [OpenSIPS 3.4 NATHELPER 文档](https://docs.opensips.org/manual/3-4/modules/nathelper/)

隔离测试复现了同 IP、不同 TLS 端口导致的 `477`，并验证修复后的 INVITE、ACK、UPDATE、BYE 和双向 RTP。部署后，`600` 的注册记录中 `Contact` 为 `30.0.0.50:49683`，`Received` 为 `30.0.0.50:14437`，后者与服务端的已建立 TLS 连接一致。使用 `400` 账号发起实机测试时，`600` 返回了 `180 Ringing`，随后取消了测试呼叫。上述端口仅为本次观测值。

### DS-Lite 下的 UDP 注册与来电

抓包中，`600` 从 `192.168.1.102:5078` 向 `30.0.0.100:3479` 发 STUN Binding 请求时，AFTR 分配了 `30.0.0.50:19840`。同一个本地端口发往 `30.0.0.10:5060` 的 SIP REGISTER 则使用了 `30.0.0.50:36873`。PhonerLite 在首次 REGISTER 中填写了 STUN 映射，收到 `401` 后发送的带鉴权 REGISTER 又填写了内网地址。因此以 OpenSIPS 实际收到 REGISTER 的地址和端口为来电目标。 [NAT 映射行为和端口重用](https://www.rfc-editor.org/rfc/rfc4787.html#section-4.1)

现网 OpenSIPS 已热加载新规则。UDP 和 TLS 的 REGISTER 只要 Contact 与收到报文的源地址或源端口不一致，`fix_nated_register()` 就将实际来源保存到注册记录的 `Received`。终端刷新注册后，可以通过 `opensips-cli -x mi ul_show_contact location 600` 核对 `Contact` 和 `Received`。经过 NAT 的对话使用 RTPProxy，同时处理对话请求与响应里的 Contact。媒体地址仍以对应 SIP 对话的 SDP 为准。 [OpenSIPS 3.4 NATHELPER 文档](https://docs.opensips.org/manual/3-4/modules/nathelper/)

隔离验证覆盖 UDP Contact 填错端口、UDP Contact 填内网地址，以及 TLS Contact 端口与实际连接不一致三种情况。各组均完成 INVITE、ACK、UPDATE 和 BYE，并验证了 UPDATE 前后的双向 RTP。当前 AFTR 按包含目标 IP 和端口的五元组查找动态映射，部署时保留了它的映射策略。

现网验证时，`600` 保持 UDP 和 STUN，刷新后登记的 `Contact` 为 `sip:600@192.168.1.102:5078`，OpenSIPS 记录的 `Received` 为 `sip:30.0.0.50:31333`。`400` 拨打 `600` 后，服务端记录了 INVITE 的 `200 OK`，终端确认接通并保持 30 秒未断线。

### 200 在 DS-Lite 路由器上注册时的 UDP 映射过期

`200` 由 TP-Link 路由器的 SIP 栈直接注册。故障时，OpenSIPS 仍有有效期未到的 `Contact` `30.0.0.50:14311`，但 AFTR 活动表已无对应 UDP 映射。抓包确认 INVITE 已进入 `aftr0`，随后没有对应的 DS-Lite 隧道出包，呼叫返回 `408 Request Timeout`。同一路由器多次发出的 UDP 保活包使用了不同的 AFTR 端口。抓到的保活报文只有 `CRLF`，没有收到响应，也没有更新 SIP 注册。

修复 AFTR 前，已收到回包的 UDP 映射使用 300 秒超时。OpenSIPS 曾针对从 `30.0.0.50` 通过 UDP 鉴权注册的 `200`，把 `200 OK` 中返回的注册有效期限制为 120 秒。路由器按服务端返回的时间刷新，每次 REGISTER 的响应都会延长对应的 AFTR 映射。通过隔离测试确认 `200` 返回 120 秒，`400` 提交的 1800 秒仍正常接受。 [OpenSIPS registrar 的 max-expires](https://docs.opensips.org/manual/3-4/modules/registrar/#save)

重新启用 `200` 后，OpenSIPS 在 REGISTER 的 `200 OK` 中返回 `expires=120`，注册地址变为 `30.0.0.50:12335`。随后 400 拨 200，服务端抓到路由器返回 `180 Ringing`，终端也确认来电恢复。约 108 秒后，路由器用同一 AFTR 端口自动续注册，再次收到 `200 OK` 和 `expires=120`。

### ISC AFTR 的 UDP 续期补丁

实验容器正在使用的 `aftr.c` 与 ISC 1.1 正式版逐字节一致。ISC 已停止维护 AFTR，最后一次发布是 2010 年 12 月。[ISC 项目状态](https://www.isc.org/othersoftware/#aftr) · [ISC 发布归档](https://downloads.isc.org/isc/aftr/)

[UDP 续期补丁](aftr-1.1-udp-refresh.patch)让新建 UDP 映射直接使用完整 UDP 生命周期，收到同一映射的出站 UDP 包时按该生命周期续期。补丁沿用现有的端口分配和映射匹配规则。隔离测试用 IPv4-in-IPv6 隧道模拟 DS-Lite，用短超时重现旧版在单向保活期间更换端口的情况。补丁版保留了端口，停止发包后仍能回收空闲映射，TCP 请求和响应也通过了验证。

获取并解压 ISC 的 `aftr-1.1.tar.gz`，在源码目录中执行以下命令。`-fgnu89-inline` 用于保留旧源码所依赖的 GNU89 内联函数语义。

```sh
patch -p1 < /path/to/aftr-1.1-udp-refresh.patch
./configure
make aftr CFLAGS='-g -O2 -fgnu89-inline'
./aftr -t -c /etc/aftr/conf/aftr.conf
```

2026 年 12 月 5 日已将补丁版部署到 `accel-ppp-lab-legacy`。只重启 AFTR，OpenSIPS 和 PPPoE 服务继续运行。原程序、源码和配置备份在容器的 `/etc/aftr/upgrade-backup.XdMNPdxG`。切换后确认 IPv4 池和 IPv6 隧道路由、动态 NAT 映射重建、200 和 600 TLS 重注册，以及 400 呼叫 600 返回 `180 Ringing`。

AFTR 补丁部署后，OpenSIPS 已通过热加载移除 `200` 经 AFTR 使用 UDP 时的临时上限，所有注册恢复使用全局 3600 秒上限。隔离验证中，`200` 经 UDP 分别请求 600、3600 和 7200 秒，OpenSIPS 返回 600、3600 和 3600 秒。已有登记记录在下一次注册时按恢复后的规则更新。

## 运维检查

```sh
/usr/local/sbin/opensips -C -f /etc/opensips/opensips.cfg
pgrep -a opensips
ss -lntup | grep -E '5060|5061'
tail -f /var/log/opensips.log
```

## 官方运维接口和常用命令

OpenSIPS 的官方运维接口是 Management Interface，当前配置通过 `mi_fifo` 暴露在 `/run/opensips/opensips_fifo`。推荐安装与 OpenSIPS 版本匹配的 `opensips-cli`，然后在容器中执行以下命令。

容器现在已经安装 `opensips-cli 0.4.2`，并使用默认的 `/run/opensips/opensips_fifo` 连接当前 OpenSIPS 3.4.3。官方安装方式可以使用 OpenSIPS CLI 仓库或官方 APT 仓库。源码安装示例。

```sh
apt-get update
apt-get install -y python3 python3-pip python3-pymysql python3-sqlalchemy python3-openssl git
git clone https://github.com/OpenSIPS/opensips-cli /usr/local/src/opensips-cli
python3 -m pip install /usr/local/src/opensips-cli
```

```sh
# 查看所有在线 AOR、Contact、注册 IP、端口、传输协议和过期时间
opensips-cli -x mi ul_dump

# 简洁查看在线号码和 Contact（OpenSIPS 3.4 CLI 用 1 表示 brief）
opensips-cli -x mi ul_dump 1

# 查询单个号码的注册 Contact 和来源地址
opensips-cli -x mi ul_show_contact location 100

# 删除某个号码的全部注册
opensips-cli -x mi ul_rm location 100

# 查看当前注册统计
opensips-cli -x mi get_statistics usrloc:

# 对照 600 的 Contact 和已建立的 TLS 对端，后者在 Docker 宿主机上也可查看
opensips-cli -x mi ul_show_contact location 600
ss -tnp '( sport = :5061 )'

# 查看进程、监听端口和日志
pgrep -a opensips
ss -lntup | grep -E '5060|5061'
tail -f /var/log/opensips.log
```

在 Docker 宿主机上使用时，把命令加上容器前缀。

```sh
docker exec accel-ppp-lab-legacy opensips-cli -x mi ul_dump
docker exec accel-ppp-lab-legacy opensips-cli -x mi ul_show_contact location 100
docker exec accel-ppp-lab-legacy opensips-cli -x mi ul_rm location 100
```

`Contact` 是终端登记的 SIP 送达地址。`Received` 有值时用于记录实际收到报文的地址。注册表缺少 `Received` 时，可用 TLS 连接列表或抓包核对实际来源。

容器启动脚本在已有网络服务启动后拉起 OpenSIPS。仅修改路由时，可先执行 `opensips -C -f /etc/opensips/opensips.cfg`，再执行 `opensips-cli -x mi reload_routes`。新增模块或修改启动参数时需要重启，现网 `usrloc` 使用内存注册，重启后终端需要重新注册。 [OpenSIPS 3.4 核心 MI 文档](https://docs.opensips.org/manual/3-4/interface-coremi/#reload-routes)

