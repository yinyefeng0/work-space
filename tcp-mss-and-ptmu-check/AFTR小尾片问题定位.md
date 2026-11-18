# AFTR下行IPv4小尾片问题：配置与源码定位

日期：2026-11-17（Asia/Shanghai）。

## 结论

当前现象不能靠已知的`defmtu`、`defmss`、`deftoobig`或`eqfrag`配置根治。已核对ISC发布的AFTR 1.1rc1参考源码，发现重组前统一按IPv4最小长度28字节丢弃的代码，与用户反馈的边界完全吻合。用户实际安装版本尚未提供，需在其源码或日志中核对后确认同一根因。

本次只读取参考源码、整理定位结果；没有修改AFTR配置、运行程序或部署补丁。

## 用户反馈

- LAN PC MTU1500，样机PPPoE DS-Lite WAN MTU1480。
- AFTR截图配置为`defmtu 1420`、`defmss on`、`deftoobig off`；是否已按后续建议修改及加载，未确认。
- Server回复1472、1480、1600有回复；1473～1479失败。用户后续将“1500可以”更正为“1480可以”，采用更正后的边界。
- AFTR虚拟接口可看到1473对应的IPv4回包`30.0.0.100 → 30.0.0.40`，但未观察到后续反向NAT及IPv6封装；1480正常。
- 逐片的IP ID、MF、偏移及长度还应在原始PCAP中复核。

`30.0.0.40`如为NAT池地址，回包到该地址是正常的NAT前形态；这里不能说“没有NAT映射”，而是未观察到下行反向NAT及封装输出。

## 长度对应

假设Server MTU1500、IPv4头20字节，允许IPv4分片且按最大片长输出：

| UDP数据长度 | 原IPv4总长 | 尾片数据长度 | 尾片IPv4总长 |
| ---: | ---: | ---: | ---: |
| 1472 | 1500 | 不分片 | 不适用 |
| 1473～1479 | 1501～1507 | 1～7 | 21～27 |
| 1480 | 1508 | 8 | 28 |
| 1600 | 1628 | 128 | 148 |

非首尾片没有独立UDP头。末片数据为1～7字节是合法IPv4分片，不能因为不足8字节直接丢弃。注意区分Server侧的IPv4分片，与AFTR封装后的IPv6分片。

## ISC AFTR 1.1rc1源码证据

来源：[ISC官方AFTR源码包](https://downloads.isc.org/isc/aftr/aftr-1.1rc1.tar.gz)，文件`aftr-1.1rc1/aftr.c`。下列行号仅对应该参考版本，不保证与用户安装版本相同。

### 1. 固定最小长度

第735行：

```c
#define IPMINLEN 28
```

### 2. 虚拟接口读入IPv4后，先按28字节筛选

第12654行附近：

```c
/* IPv4 packet: probably NATed packet for AFTR client */
if ((buf[0] & IPVERMSK) == IP4V) {
    statsrcv4++;
    len = cc;
    if (len < IPMINLEN) {
        logerr("short IPv4 packet\n");
        statsdropped[DR_BADOUT]++;
        return 0;
    }
    memcpy(buf4, buf, len);
    switch (filterout()) {
        /* 成功后才进入natout()、encap() */
```

尾片实际输入长度为21～27时，这里就会返回，不会进入重组、反向NAT和IPv6封装。如果虚拟接口读入长度包含填充而超过28，后面的IP Total Length检查还可能再次丢弃。

### 3. filterout()中还有相同门限，位于重组之前

第12181行附近，根据IPv4 Total Length检查：

```c
l = buf4[IPLENH] << 8;
l |= buf4[IPLENL];
if ((l < IPMINLEN) || (l > len)) {
    logerr("short(filterout)\n");
    statsdropped[DR_BADOUT]++;
    return 0;
}
```

第12241行附近才识别分片并重组：

```c
if ((buf4[IPOFFH] & (IPMF|IPOFFMSK)) || (buf4[IPOFFL] != 0)) {
    if (defrag(NULL))
        goto again;
    return 0;
}
```

因此只修复入口一处还不够；实际修复应审查整个重组前路径。

## 为什么现有配置项无效

| 配置项 | 作用范围 | 与本问题的关系 |
| --- | --- | --- |
| `defmtu` | 默认隧道IPv6 MTU | 后续封装/分片预算，不能解除前面的固定IPv4长度检查 |
| `defmss` | TCP MSS改写 | 当前是UDP及其IPv4分片，不适用 |
| `deftoobig` | 隧道超限/DF相关处理策略 | 不是IPv4小尾片接收开关 |
| `eqfrag` | IPv6输出分片长度均衡 | 不能改变Server已经发出的IPv4尾片 |
| `default fragment ... maxcount` | 重组队列容量 | 不改变编译进程序的28字节最小长度门限 |

以上配置含义也已核对同一官方源码包中的`man/aftr.conf.5`。

## 在用户AFTR上确认

在实际AFTR源码目录执行只读搜索（有rg时）：

```bash
rg -n 'IPMINLEN|short IPv4 packet|short\(filterout\)|filterout\(|defrag\(NULL\)' aftr.c
```

没有rg时：

```bash
grep -nE 'IPMINLEN|short IPv4 packet|short\(filterout\)|filterout\(|defrag\(NULL\)' aftr.c
```

分别发送1473和1480回复，结合虚拟接口抓包及日志检查`short IPv4 packet`或`short(filterout)`；如当前日志策略不输出该错误，也需比较AFTR相应bad IPv4 out计数。不能把没有日志单独视为代码不存在。

## 修复方向及回归

真正修复需要调整源码或采用已修复的版本：

1. 重组前按IPv4头部实际长度及报文边界做合法性检查，允许合法的小尾片。
2. 重组完成后再按TCP/UDP/ICMP实际头部长度检查，并保留所有后续字段访问的边界保护。
3. 同时审查主循环及filterout等前置门限。

不能简单把全局`IPMINLEN`从28改为20就部署；该宏还有其他调用点，可能存在随后直接访问传输层字段的路径，应逐处核查。

回归至少覆盖1472、1473～1479、1480、1600，核对IPv4片输入、重组、反向NAT、IPv6输出、LAN应用长度及SHA256；同时确认非法短包仍被安全拒绝。当前未修改或编译任何源码，也未执行上述回归。

如果仅为了继续测试样机，可先使用已正常的1472或1480以上测试长度，但这是绕过当前触发条件，不能记录为AFTR小尾片问题已修复。修改Server MTU可能移动失败区间，同样不能证明问题根治。
