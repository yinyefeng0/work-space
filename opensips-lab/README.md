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

容器使用 host 网络，`30.0.0.10` 来自 `wan` 网卡。项目的 [opensips.cfg](opensips.cfg) 与容器内实际使用的 `/etc/opensips/opensips.cfg` 已同步，包含跨栈 INVITE 和 UPDATE 的修复。账号样例见 [opensipsdb/subscriber](opensipsdb/subscriber)。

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

## SRTP

SRTP 的密钥和加密方式由终端协商，例如 SDP 中的 `a=crypto` 或 DTLS-SRTP。现网 OpenSIPS 在跨栈呼叫中改写 SDP 的媒体地址和端口，由 RTPProxy 转发媒体包。SRTP 终止和会议混音需要相应的媒体服务。

## IPv4 与 IPv6 呼叫修复

### 初始 INVITE 返回 Bad SDP

`200` 走 IPv4、`100` 走 IPv6 时，OpenSIPS 已能跨栈转发 SIP，但发往 `100` 的 SDP 仍可能保留 IPv4 的会话级 `c=` 和 `o=`。复现时，原配置只改写了媒体级 `c=`，IPv6 终端收到的 SDP 地址族不一致。实验环境的 RTPProxy 1.2.1 也不支持 OpenSIPS 自动桥接所需的协议扩展。

- RTPProxy 通过 Unix socket `/var/run/rtpproxy/rtpproxy.sock` 接收控制命令。桥接参数为 `-l 30.0.0.10 -6 /2010::1 -m 30000 -M 39999`，其中 `i` 是 IPv4 媒体接口，`e` 是 IPv6 媒体接口。
- 初始带 SDP 的 INVITE 在 `lookup("location", "method-filtering")` 后设置 `t_on_branch("RTPPROXY_OFFER")`。分支按来源地址和实际目标 URI 的地址族选用桥接方向。
- IPv4→IPv6 使用 `rtpproxy_offer("iesco")`，回程 SDP 使用 `rtpproxy_answer("eisco")`。IPv6→IPv4 反向使用这组参数。`s` 强制对称 RTP，`c` 同步改写会话级 `c=`，`o` 改写 `o=`。RTPProxy 同时更新媒体地址和端口。同栈呼叫沿现网原有路径转发。 [OpenSIPS 3.4 RTPProxy 文档](https://docs.opensips.org/manual/3-4/modules/rtpproxy/)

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

另一个方案是在 OpenSIPS 启用 `nathelper`，注册时保留实际收到的 TLS 地址和端口作为送达目标，并处理对话内的 Contact。隔离测试中，该方案通过了呼叫、UPDATE 和双向 RTP 验证。正式环境尚未部署这项服务端 TLS NAT 修复。 [OpenSIPS 3.4 NATHELPER 文档](https://docs.opensips.org/manual/3-4/modules/nathelper/)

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

