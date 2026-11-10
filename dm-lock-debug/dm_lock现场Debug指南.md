# dm lock 现场 Debug 指南

适用场景：嵌入式 Linux 样机出现 `Failed to acquire dm lock`，并可能伴随 `cos` 异常、进程间消息发送失败、cloud 连接错误或监控重启。

编写日期：2026-11-10。依据：本次提供的串口日志和截图。尚未取得厂商源码、锁实现及故障调用栈；下文涉及根因的路径均需验证。

## 1. 现场目标与最快操作

**先找到持锁者，再确认它在等待什么；同时保留请求锁失败方和监控进程的证据。** 只有 `dm lock` 超时日志，不能判定死锁，也不能直接归因到 cloud。

复现前准备：

1. 在电脑端开启完整串口日志保存，确认能保留设备重启前后的连续输出。
2. 记录型号、硬件版本、固件版本/构建号、触发步骤、网络拓扑、cloud 绑定状态。
3. 通过 `ps`、`pidof cos` 确认实际进程名称及 PID；若 `pidof` 不存在，使用 `ps` 人工核对。记录 ProcMonitor 对应 PID。
4. 把同目录的 [collect_dm_lock.sh](collect_dm_lock.sh) 提前放到样机。确认 `sh`、`mktemp`、`awk`、`cat`、`tr`、`ls`、`readlink` 等工具是否可用，并准备空间充足的输出目录。

首次发现锁异常，按优先级执行：

| 优先级 | 操作 | 要回答的问题 |
|---|---|---|
| P0 | 保留原始串口日志和当前 `/proc/uptime` | 什么时候首次异常，是否已进入重启倒计时？ |
| P0 | 核对日志里的 owner，保存 owner、cos、ProcMonitor 的身份和线程快照 | owner 对应谁，进程还在不在，线程在做什么？ |
| P1 | 保存系统日志、内存信息、socket/IPC 信息 | 是否先发生崩溃、OOM、IPC 接收端退出或资源异常？ |
| P2 | 取证仍不足时，在实验环境短时使用 strace / GDB | 等待发生在哪个系统调用和用户态调用链？ |

**已经进入“30 秒后重启”时，优先取 P0，勿把完整采集必然在倒计时内完成作为前提。** 大量线程、日志或慢存储都会延长采集时间。不要在取证前重启服务、删除锁文件或强制解锁，这些操作会改变现场。

## 2. 本次日志如何解读

### 2.1 已确认的现象

```text
[1431.510][ProcMonitor] ... Failed to acquire dm lock:Resource temporarily unavailable
...
[1800.150][ProcMonitor] ... Failed to acquire dm lock (5 times) with timeout(120), owner of lock is (966)
...
Send diagnostics start message to diag failed.
[1800.793][ProcMonitor] ... Process (cos) is critical. Reboot after 30 seconds ...
```

- ProcMonitor 多次获取 `dm` 锁失败，后续日志报告 owner 为 966。
- 监控程序针对关键进程 `cos` 输出了重启策略；这解释了重启决策的直接触发点，尚未解释 `cos` 为什么异常。
- 还出现了 `sendto: Connection refused`、诊断消息发送失败和 cloud 错误。
- 不能从这些日志确认 `cos` 已崩溃退出，还是仍存活但无响应；也不能确认这是仅重启进程还是最终整机重启。需结合后续启动日志、uptime、boot ID、进程启动时间判断。

### 2.2 必须保留的不确定项

| 字段/现象 | 不能直接下的结论 | 应如何确认 |
|---|---|---|
| `owner (966)` | 966 一定是 cos 的 PID | 查源码字段定义，再核对 `/proc/966/status`；可能记录 PID、TID 或自定义标识。 |
| `timeout(120)` | 一定表示等待 120 秒 | 查打印位置、单位和重试逻辑；可能是毫秒、tick 或参数值。 |
| `dm` | 一定是 Linux device-mapper | 查厂商模块和锁封装定义，不能仅凭缩写判断。 |
| `pid(4508)` 等消息字段 | 一定是接收方 PID | 查消息封装的日志格式，字段可能表示发送者或其他对象。 |
| `Resource temporarily unavailable` | 一定是死锁或内存不足 | 确认失败 API 和返回值，区分暂时竞争、超时、持锁者退出及错误打印。 |
| `getty ... exited` | 整机已重启 | 它只能直接说明该 getty 实例退出，需查启动日志/uptime/boot ID。 |

两次锁异常打印之间的间隔，不能当作同一次连续持锁时长；需要中间日志或 acquire/release 事件证明。

## 3. 在样机上采集现场

以下均为**样机 Linux shell** 命令，不是在电脑 Windows PowerShell 中执行。

### 3.1 重启倒计时内的最小采集

先用本次现场的 owner 值替换 966。如果源码尚未确认 owner 是 Linux 任务标识，记录这一限制，不要把 PID 匹配当成结论。

```sh
owner_id=966
cat /proc/uptime
ps
cat /proc/$owner_id/status
cat /proc/$owner_id/stat
tr '\000' ' ' < /proc/$owner_id/cmdline
printf '\n'
readlink /proc/$owner_id/exe
cat /proc/$owner_id/wchan
cat /proc/$owner_id/stack
```

优先保留 `Name`、`Pid`、`Tgid`、`State`、`TracerPid`、命令行、可执行文件路径及原始 `stat`。`Pid` 与 `Tgid` 不同可帮助识别线程 ID；重启或进程退出后，旧 PID/TID 可能被复用。Linux `/proc` 文档说明了这些任务信息入口及 PID 复用问题。[参考：Linux /proc](https://docs.kernel.org/filesystems/proc.html)

**owner 所在线程并不一定等于主线程。** 对 owner 的 Tgid，以及 cos 和 ProcMonitor 对应进程，读取所有线程：

```sh
# 用 status 中的实际 Tgid 替换；不要直接沿用示例数字。
target_pid=966
for task_dir in /proc/$target_pid/task/[0-9]*; do
    [ -d "$task_dir" ] || continue
    printf '\nTHREAD %s\n' "$task_dir"
    cat "$task_dir/comm"
    cat "$task_dir/wchan"
    cat "$task_dir/stack"
done
```

`wchan` 提供内核等待位置，`stack` 提供内核栈，**不能替代用户态调用栈**。文件可能因内核配置或权限而不可读，`wchan` 为 0 也不能单独证明线程无阻塞问题。保留错误输出即可，不必临时修改内核配置。[参考：Linux /proc 字段](https://www.kernel.org/doc/html/latest/filesystems/proc.html)

### 3.2 使用配套采集脚本

脚本读取诊断信息，只在指定目录下新增采集文件。它不会发送信号、附加调试器、重启服务或修改锁；仍会占用 CPU、内存及存储 I/O。

使用方法：

```sh
# 参数依次为：已有输出目录、当前 owner、cos PID、ProcMonitor PID。
# 966 / 1234 / 5678 均是示例，执行前替换成现场值。
sh /tmp/collect_dm_lock.sh /tmp 966 1234 5678
```

脚本先执行三轮任务快照，轮间隔 1 秒，再保存系统日志和 IPC 信息；仅有 owner 时，也可只传 owner。它不会自动猜测 cos PID。输出目录使用唯一名称，终端会显示实际路径。系统不支持的 `/proc` 项或命令会在文件中记录错误。

`/tmp` 在很多固件中重启即丢失。若使用 `/tmp`，必须在重启前导出；也可指定预先确认可写、空间足够的持久化挂载目录。串口在电脑端持续保存仍是第一保障。不要把归档成功等同于已导出设备。

先确认空间，再按实际输出目录打包：

```sh
df -k /tmp
# 以下目录名是占位示例，替换为脚本实际打印的目录名。
tar -czf /tmp/dm-lock-evidence.tgz -C /tmp dm-lock.ABC123
```

存储紧张时直接导出原始目录。归档、日志、调用栈或后续抓包可能包含设备标识和认证信息，对外提交前脱敏，并保留内部原始副本。

### 3.3 连续取样与时间对齐

对比三轮中的身份、`stat`、线程等待位置、FD 和关键日志。单次 `S` 状态、单次 futex 等待，均不足以判断死锁；跨轮无变化也只是线索。

串口日志可能混用开机时间和墙上时间。每轮同时记录 `date` 与 `/proc/uptime`，跨日志源对齐后再排列事件；日志缓冲和线程交错也可能改变打印顺序。

## 4. 判断持锁者为什么没有释放锁

### 4.1 首先查清锁类型

有源码时，在固件源码根目录搜索：

```sh
rg -n 'Failed to acquire dm lock|owner of lock|Process \(.*\) is critical|Reboot after' .
```

确认：锁创建位置、锁 ID/地址/文件路径、加解锁封装、owner 更新规则、递归能力、超时单位、异常退出恢复机制，以及 ProcMonitor 判定 cos 异常的条件。

| 可能的锁实现 | 主要证据 | 注意事项 |
|---|---|---|
| 文件锁（flock/fcntl） | `/proc/locks`、FD 指向的文件、系统调用 | 文件路径和锁记录需关联起来。 |
| pthread mutex / futex | 全线程用户态栈、锁地址、owner 记录 | futex 等待不等于死锁；用户态快路径可能没有系统调用。 |
| SysV semaphore | `ipcs -s`、`ipcs -s -i SEMID`（如支持）、`/proc/sysvipc/sem`、semop 跟踪 | semaphore ID 与 dm 锁的关系需源码证明。 |
| 自定义共享内存/RPC 锁 | 厂商锁元数据、共享内存布局、服务端状态 | 日志 owner 字段可能过时，必须结合实际持锁状态。 |

`/proc/locks` 用于文件锁信息，**不是所有用户态锁的统一列表**。列表为空不能排除 dm 锁问题。[参考：Linux /proc 的 locks](https://docs.kernel.org/filesystems/proc.html#locks)

### 4.2 根据证据选择下一步

| 现场证据 | 候选方向 | 下一步验证 |
|---|---|---|
| owner 仍存在，反复停在锁等待 | 锁顺序反转、递归加锁、等待另一个持锁者 | 建立“线程 → 等待的锁 → 持锁线程”关系，寻找闭环。 |
| owner 在网络/IPC 等待，同时有证据表明仍持 dm 锁 | 持锁期间执行阻塞调用 | 查具体请求、超时及回调依赖，确认是否等待反向获取 dm 锁的线程。 |
| owner 为 `D` 状态，内核栈指向存储/驱动 | 内核 I/O 或驱动等待 | 结合 dmesg、驱动状态；不能直接归因于 cloud。 |
| owner 持续运行，CPU 时间增长明显 | 循环、计算过长或忙等 | 获取多次用户态栈，定位热点，并核对临界区范围。 |
| owner 不存在，但锁元数据仍报告它 | owner 信息残留、异常退出、任务 ID 语义不明 | 查退出日志和锁恢复逻辑，不能仅凭记录断言内核锁仍由已退出任务持有。 |
| owner 在不同请求中变化，业务仍有进展 | 高竞争或临界区过长 | 统计等待/持锁耗时及频率，定位慢操作。 |
| cos 已退出，有信号/退出码/OOM 记录 | 崩溃或被终止 | 优先查 core、退出原因，区分锁异常是原因还是后果。 |

认定死锁需要明确的等待依赖及持续无进展证据；若暂时只有超时，应在问题单中写“锁获取超时，原因待查”。

## 5. 深入定位：strace、GDB 与 core

### 5.1 短时 strace

先完成基础快照，再考虑跟踪。strace 可观察系统调用、信号和返回值，附加会改变运行时序；故障只在附加后出现时，要把调试影响列为变量。[参考：strace 官方说明](https://strace.io/)

在样机上另开调试终端，使用实际进程 PID：

```sh
target_pid=966
strace -f -tt -T -s 128 -p "$target_pid" -o /tmp/dm-owner.strace
```

采集约 5～10 秒后，在该终端按 Ctrl+C 停止 strace 并脱离；不要将这个步骤当作无人值守采集。`-f` 用于覆盖附加进程的线程，`-tt` 和 `-T` 分别保留时间及调用耗时；按样机版本的 `strace -h` 核对支持情况。[参考：strace 官方手册](https://github.com/strace/strace/blob/master/doc/strace.1.in)

关注：长时间未返回的 futex/semop/recv/poll 等等待、反复超时、失败的发送目标、进程退出信号。完整调用跟踪并不自动说明 dm 锁状态，需与锁地址/ID及用户态栈关联。

对于 `Connection refused`，确认目标是 Unix socket、本机 IP 端口还是远端地址。可结合 `/proc/PID/fd` 的 socket inode 与 `/proc/net/unix`、`/proc/net/tcp*`、`/proc/net/udp*`，或使用设备支持的 `ss -anp` / `netstat -anp`。不要把所有 sendto 失败都归为 cloud。

### 5.2 GDB 获取用户态全线程栈

GDB attach 会先暂停目标进程，可能触发监控超时，因此适用于已规划好的实验环境。需要暂停重启策略时，应使用厂家正式调试开关，并记录变更；本指南不提供绕过监控的通用操作。[参考：GDB attach 与 detach](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Attach.html)

```sh
# 需设备有兼容 GDB；将 966 换成确认后的进程 PID/Tgid。
gdb -q -nx -batch \
    -ex 'set pagination off' \
    -ex 'info threads' \
    -ex 'thread apply all bt' \
    -ex 'detach' \
    -p 966 > /tmp/dm-owner.gdb.txt 2>&1
```

全线程 backtrace 可用于建立等待关系。分析端需配套同构建的未剥离 ELF、调试符号及共享库；仅有地址时还应保存 maps/加载地址，处理 PIE/ASLR，避免直接按裸地址误定位。[参考：GDB 全线程栈](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Threads.html)

strace 与 GDB 不要同时附加同一进程。若已存在 tracer，先识别其来源再操作。

### 5.3 区分活进程卡住与崩溃 core

- **活进程卡住**：优先线程快照和用户态栈，记录持锁/等待关系。
- **进程崩溃**：保留退出信号、退出码、core、对应 ELF/库及构建号。可预先只读检查 `ulimit -c`、`cat /proc/sys/kernel/core_pattern` 和 `/proc/COS_PID/limits`，再按固件支持流程配置崩溃转储。
- **只有监控重启策略**：不能假定一定产生 core。整机重启也可能清掉 RAM 中的现场；复现前就要确定诊断文件保存和导出路径。

## 6. 如何验证是否与 cloud 有关

本次可确认 cloud 有 `socket closed by peer`、握手失败、SEF 连接失败，以及 `Device token invalid`。它们证明云相关功能异常，尚未建立到 dm 锁或 cos 异常的因果链。

建议形成以下证据链：

1. 锁日志明确记录持锁者与锁 ID，确认 owner 所属线程/进程。
2. 持锁者用户态栈显示处于 cloud 请求/握手/重试路径。
3. acquire/release 记录证明网络等待期间 dm 锁仍未释放。
4. 若怀疑死锁，继续证明对端或回调正在等待同一把锁或形成循环依赖。
5. 在相同固件和触发步骤下做受控对比，比较首次锁异常前后的行为和耗时。

| 实验组 | 条件 | 主要观察项 |
|---|---|---|
| A | 正常外网、有效绑定及凭据 | 基线持锁时长、cos 健康状态、复现次数/运行时长。 |
| B | 实验环境使云服务不可达，其余条件尽量一致 | 失败/重试路径是否显著延长持锁时间，是否触发相同栈。 |
| C | 固件支持时关闭 cloud，其他触发步骤一致 | 锁异常是否仍复现；记录功能变化，避免把负载变化误当修复。 |
| D | 有证据涉及 token 后，比较有效/无效测试凭据 | 是否仅认证失败分支存在漏解锁或无界重试。 |

断外网可能同时影响 DNS、NTP、路由等，证据较弱；条件允许时优先针对云目标做实验。单次“不复现”不能排除 cloud。TLS 抓包通常无法直接给出应用握手或 token 语义，应结合应用日志。

## 7. 源码与调试版本应增加什么

建议在统一锁封装层增加有频率限制的事件日志，使用单调时钟计算等待/持锁耗时，墙上时间只用于跨系统对齐。

| 事件 | 建议字段 |
|---|---|
| 请求锁 | 锁 ID/名称、请求 PID/TID、调用位置、超时参数及明确单位、请求关联 ID。 |
| 获取成功 | 获取时刻、等待耗时、实际持锁 PID/TID、获取位置。 |
| 释放锁 | 释放位置、持锁耗时、返回值、关联 ID。 |
| 超时/失败 | API 名称、API 返回值、适用时的 errno、owner 快照及获取位置、获取时刻；信息未知时明确标记。 |
| cos 健康检查失败 | 判定依据、心跳最后成功时刻、PID及启动身份、退出码/信号、重启策略。 |

示意格式如下，具体字段按实际实现选择：

```text
dm_lock event=acquire lock=dm_global pid=966 tid=972 site=module.c:123 wait_ms=4
dm_lock event=timeout lock=dm_global requester_pid=1200 requester_tid=1201 timeout_ms=500 owner_pid=966 owner_tid=972 owner_site=module.c:123 owner_hold_ms=1800
dm_lock event=release lock=dm_global pid=966 tid=972 hold_ms=1850
```

这些是建议日志，不是本次已经采到的证据。owner 等元数据也需要同步保护，避免调试日志读到不一致状态。

代码重点检查：错误/提前返回路径是否解锁；非递归锁重复加锁；跨模块锁顺序；持锁期间网络/磁盘/IPC 阻塞；持锁回调重入；无限重试；异常退出恢复。pthread 等接口可能直接返回错误码，系统调用则通常通过失败返回值配合 errno；必须按具体 API 契约记录，避免统一读取残留 errno。

不要仅通过加长锁超时或重启延时宣称修复。修复需要解释阻塞机制，并用同一触发条件验证等待/持锁耗时和进程健康状态。

## 8. 提交研发的问题单模板

```text
标题：<型号/固件> 在 <触发步骤> 后 dm lock 获取超时，伴随 <cos 异常/监控重启>

环境：型号、硬件版本、固件/构建号、运行时长、网络拓扑、cloud 状态
复现：操作步骤、复现次数/总次数、每次观察时长、首次异常时刻
影响：业务现象；仅 cos 重启还是整机重启，判断依据

锁证据：锁实现/ID、owner 字段语义、请求者、持锁者 PID/TID、任务启动身份
等待证据：多轮线程快照、持锁者/等待者用户态栈、锁获取/释放位置及耗时
进程证据：cos 是否存活、健康检查条件、退出码/信号、core/OOM 信息
关联证据：IPC 目标、cloud 调用链及受控实验结果

附件：重启前后原始串口日志、采集目录、strace/GDB/core（如有）、匹配构建符号
结论：已确认事实 / 候选机制 / 尚缺证据 / 下一步负责人
```

**本次可写入的问题结论：ProcMonitor 多次获取 dm 锁失败并记录 owner=966，随后因关键进程 cos 异常宣布 30 秒后重启；同时存在 IPC 发送及 cloud 连接/认证错误。需补齐 owner 身份、全线程栈、锁实现和 cos 异常判定依据，才能确认根因。**
