# accel-ppp 旁路容器

以下记录的是第一次隔离部署。当前现网容器运行 accel-ppp，配置、运维命令和导出包见 [accel-ppp 接管现网](accel-ppp-接管.md)。

目标主机 `192.168.250.20`，部署目录 `/opt/accel-ppp-lab-20261121`，容器 `accel-ppp-lab`，镜像 `accel-ppp-lab:1.14.0-20261121`。

2026-11-21 14:22（Asia/Shanghai）部署验收：**healthy**。运行版本 Ubuntu 22.04.5 LTS、accel-ppp 1.14.0、BIND 9.18.39、dnsmasq 2.91。Docker 报告镜像约 62.3 MB（62,274,490 bytes），容器根文件系统 `du -xsm /` 约 167 MiB，空闲时容器内存约 33.5 MiB。Docker 镜像大小与展开文件系统大小统计口径不同，构建缓存另外占用磁盘。

私有 veth 上两次拨号均成功：PAP、IPCP、IPv6CP、IPv4/IPv6 ping 和 DNS 查询、DHCPv6 IA_NA、DNS Option 23、IA_PD `/56`、断线与重拨路由回收通过。两次 PD 分别为 `fd42:250:200::/56`、`fd42:250:200:100::/56`。临时客户端已删除，候选当前无会话。未进行外网或真实样机验收。

部署前后现网 `ubuntu22` PID 均为 17197、启动时间均为 `2026-11-16T11:33:26.649849702Z`、restart count 均为 0；原 PPPoE server PID 89551、两条 PPP 会话 PID 199069/216431 及原 AFTR/DNS/RA/Dibbler PID 均保持一致。原始证据在上级 `evidence/accel-lab-20261121/`（按现有规则不纳入 Git），目标主机保存 `before.txt`、`smoke-test.log`。

这是《替代方案对比》中首选接入方案的隔离验证环境。Ubuntu 22.04 LTS 用户态，源码构建 accel-ppp 1.14.0，配套 BIND9 和仅 DHCPv4 的 dnsmasq。编译工具留在构建阶段，不进入运行镜像。Ubuntu 基础镜像本次摘要为 `sha256:f64b2ffc2f10ab8f8505aa56b2664bd846cbb9df87c7e2532e30f7667021c0e6`。

## 与现网隔离

- `--network none`，无端口映射、无 host 网络、无 privileged、无 Docker socket 或宿主机网络配置挂载。
- `lab0` 是容器内部桥，不连接宿主机 `wan`、`control`、`sniffer` 或其他物理接口。
- `198.18.250.0/24` 用于内部 DHCPv4；PPP 地址池 `198.18.251.10–25`；IPv6 IA 池 `fd42:250:100::/48`，PD 池 `fd42:250:200::/48`，分配 `/56`。
- CPU 上限 0.5 核，内存 384 MiB，禁用容器额外 swap，进程数 128。日志单文件 10 MiB、最多三份。
- 不修改或重启 `ubuntu22`，不调整现网路由、iptables、Docker daemon、认证文件和 AFTR 地址。
- 使用现有 `/dev/ppp`；宿主机增加加载 `pppoe`/`pppox` 协议模块以支持新服务，不卸载或重载现有 PPP 模块。

同一宿主机仍共享 CPU、内存、磁盘和内核；上述限制降低资源争用，并不构成独立硬件。

## 运行与管理

在宿主机执行：

```sh
docker ps --filter name=accel-ppp-lab
docker exec accel-ppp-lab accel-cmd show stat
docker exec accel-ppp-lab accel-cmd show sessions
docker exec accel-ppp-lab /usr/local/sbin/healthcheck.sh
docker logs --tail 60 accel-ppp-lab
```

候选 PPP 用户为 `lab`，随机生成的密码仅保存在宿主机 `/opt/accel-ppp-lab-20261121/secrets/chap-secrets`（目录 700、文件 600），以只读方式挂载，未复制现网账号，未写入 Git 或镜像。

需要停止候选时，只执行 `docker stop accel-ppp-lab`。恢复用 `docker start accel-ppp-lab`。候选配置包含在镜像中，修改本目录配置后需要重新构建镜像和创建候选容器；不要对整个 Docker 服务执行 restart/prune。

## 复现与测试

本机 `deploy.py` 复用项目已有 `lab_ssh.py`，凭据通过 `TASK_SSH_PASSWORD` 提供。`prepare` 仅适用于首次创建全新部署目录；`build` 异步构建；`status` 查进度；`start` 首次创建容器；`verify` 保存隔离检查证据。源码包需先下载到宿主机 `/tmp/accel-ppp-1.14.0.tar.gz`。

源码来自 [accel-ppp 1.14.0](https://github.com/accel-ppp/accel-ppp/releases/tag/1.14.0)，包 SHA256：`9386c0b34ae9dd35e61c254980fd9f4e64c510f38fc97fe939b51625418f89f7`。

`smoke-test.py` 在宿主机运行，临时创建同镜像客户端 `accel-ppp-lab-smoke`，仅用 veth 连接到候选内部 `lab0`；完成后删除该客户端。验证 PPPoE PAP、IPCP、IPv6CP、IPv4/IPv6 DNS、DHCPv6 IA_NA/PD 和重拨回收。`dhcpv6-probe.py` 仅供该临时客户端使用。不要把测试客户端连接到现网。

## 当前功能边界

该容器尚未接入物理样机或互联网，DNS 只提供 `lab.test` 本地区域，不提供外网递归。这样可在完全隔离条件下验证协议与会话管理。

AFTR 数据面尚未部署，也未下发虚假的 AFTR Name。独立 AFTR、两组 IPv4/IPv6 DNS 按 MAC 持久化同步轮换、RPZ/现有测试域迁移、真实样机兼容性、两台交错重拨和外网上网回归，仍需后续实施及验收。没有使用修改全局配置的方式冒充每会话 DNS 轮换。

真实样机接入前应指定一个独立物理口或已隔离 VLAN，并规划独立上联；当前容器不会响应现网 `wan` 上的拨号、DHCP 或 RA。
