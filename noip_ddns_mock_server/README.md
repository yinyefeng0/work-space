# No-IP DDNS Mock Server

用于路由器/CPE 的 No-IP DDNS Client 黑盒测试。

## 1. 功能

- `GET /nic/update`
- Basic Authentication
- `hostname`
- `myip`
- `myipv6`
- 更新接口支持 IPv4 和 IPv6 连接，可在同一次请求中模拟更新 A 和 AAAA 记录
- 省略 `myip` 时使用 TCP 连接的来源 IP
- No-IP 响应：
  - `good`
  - `nochg`
  - `nohost`
  - `badauth`
  - `badagent`
  - `!donator`
  - `abuse`
  - `911`
- HTTP 状态码：
  - 400/401/403/404/408/409/429
  - 500/502/503/504
- 空 Body / 非法 Body / 1 MB Body
- Delay / Timeout / TCP Reset
- Web 控制台
- `/control` API
- 请求日志 JSONL
- 模拟 A/AAAA 更新记录

## 2. Ubuntu 启动

```bash
sudo apt update
sudo apt install -y python3
sudo python3 noip_ddns_mock.py --update-port 80 --control-port 8080
```

默认：

```text
username = testuser
password = testpass
```

控制台：

```text
http://<SERVER_IP>:8080/
```

DDNS：

```text
http://<SERVER_IPV4>/nic/update
http://[<SERVER_IPV6>]/nic/update
```

两个地址共用更新端口。系统不支持双栈监听时，更新端口使用 IPv4。

如果不想使用 root，可以使用：

```bash
python3 noip_ddns_mock.py --update-port 8080 --control-port 8081
```

然后让测试设备支持的 DDNS URL 指向对应端口。

## 3. PC 验证

### 成功

```bash
curl -i -u testuser:testpass \
"http://30.0.0.10/nic/update?hostname=test.example.com&myip=192.0.2.25"
```

默认 scenario 是 `good`，返回类似：

```text
HTTP/1.0 200 OK
Content-Type: text/plain; charset=utf-8

good 192.0.2.25
```

### IPv6

```bash
curl -i -u testuser:testpass \
"http://30.0.0.10/nic/update?hostname=test.example.com&myip=2001:db8::25"
```

### IPv4 + IPv6

```bash
curl -i -u testuser:testpass \
"http://30.0.0.10/nic/update?hostname=test.example.com&myip=192.0.2.25,2001:db8::25"
```

返回 `good 192.0.2.25,2001:db8::25`，并同时记录 A 和 AAAA。也可分别传入 `myip=192.0.2.25&myipv6=2001:db8::25`。

### myipv6

```bash
curl -i -u testuser:testpass \
"http://192.168.1.100/nic/update?hostname=test.example.com&myipv6=2001:db8::25"
```

### 省略 myip，按连接来源 IP 更新

在 Mock Server 本机验证：

```bash
curl -4 -i -u testuser:testpass \
"http://127.0.0.1/nic/update?hostname=test.example.com"
curl -6 -i -u testuser:testpass \
"http://[::1]/nic/update?hostname=test.example.com"
```

以上两次请求分别按来源地址更新 A 和 AAAA，返回 `good 127.0.0.1` 和 `good ::1`。每次单栈更新都会保留已有的另一类记录，可通过控制台的 `/status` 查看结果。

省略 `myip` 时，显式传入的 `myipv6` 优先用于 AAAA。只有 URL 中完全省略 `myip` 才会读取来源地址。`myip=` 和无效值仍按显式参数解析。

## 4. 修改测试场景

### HTTP 401

```bash
curl "http://192.168.1.100:8080/control?scenario=http401"
```

然后再让路由器发起 DDNS Update。

### HTTP 500

```bash
curl "http://192.168.1.100:8080/control?scenario=http500"
```

### HTTP 503

```bash
curl "http://192.168.1.100:8080/control?scenario=http503"
```

### No-IP badauth

```bash
curl "http://192.168.1.100:8080/control?scenario=badauth"
```

返回：

```text
HTTP 200
badauth
```

### nohost

```bash
curl "http://192.168.1.100:8080/control?scenario=nohost"
```

### badagent

```bash
curl "http://192.168.1.100:8080/control?scenario=badagent"
```

### 911

```bash
curl "http://192.168.1.100:8080/control?scenario=911"
```

### 30 秒延迟

```bash
curl "http://192.168.1.100:8080/control?scenario=delay"
```

### TCP Reset

```bash
curl "http://192.168.1.100:8080/control?scenario=reset"
```

### 超时

```bash
curl "http://192.168.1.100:8080/control?scenario=timeout"
```

## 5. 配置固定测试账号

例如：

```bash
sudo python3 noip_ddns_mock.py \
  --update-port 80 \
  --control-port 8080 \
  --username tplinktest \
  --password Test@123
```

样机：

```text
DDNS Provider : No-IP
Username      : tplinktest
Password      : Test@123
Domain        : test.example.com
Server        : 192.168.1.100
```

## 6. 限定合法 hostname

```bash
sudo python3 noip_ddns_mock.py \
  --update-port 80 \
  --control-port 8080 \
  --host test.example.com \
  --host router.example.com
```

其他 hostname 会返回：

```text
nohost
```

## 7. 推荐测试顺序

### P0

1. good + 正确账号密码
2. badauth
3. nohost
4. http400
5. http401
6. http403
7. http404
8. http429
9. http500
10. http502
11. http503
12. http504
13. delay
14. timeout
15. reset

### IPv6

1. `myip=2001:db8::1`
2. `myip=192.0.2.1,2001:db8::1`
3. `myipv6=2001:db8::1`
4. IPv6 地址变化
5. IPv6 地址不变化 + `nochg`

### 参数

1. hostname 正常
2. hostname 为空
3. hostname 超长
4. hostname 特殊字符
5. myip 正常 IPv4
6. myip 正常 IPv6
7. myip 非法
8. username 错误
9. password 错误
10. Authorization 缺失
11. User-Agent 缺失
12. User-Agent 异常

## 8. 日志

服务器会生成：

```text
ddns_requests.jsonl
```

每个请求一行，例如：

```json
{
  "time": "2026-09-30T08:00:00+00:00",
  "client": "192.168.1.200",
  "method": "GET",
  "path": "/nic/update",
  "hostname": "test.example.com",
  "myip": "192.0.2.25",
  "myipv6": "",
  "parsed_ipv4": "192.0.2.25",
  "parsed_ipv6": null,
  "username": "testuser",
  "user_agent": "TP-Link Router/1.0",
  "scenario": "http500",
  "response_status": 500,
  "response_body": "internal server error"
}
```

注意：日志中只记录用户名，不记录 Password。

## 9. 查看状态

```bash
curl http://192.168.1.100:8080/status
```

## 10. 清除模拟记录

```bash
curl http://192.168.1.100:8080/reset
```

## 11. DNS 劫持/域名测试

如果样机只能填写：

```text
dynupdate.no-ip.com
```

不能直接填写 IP，那么需要让实验室 DNS 将：

```text
dynupdate.no-ip.com
```

解析到你的 Mock Server。

例如 dnsmasq：

```text
address=/dynupdate.no-ip.com/192.168.1.100
```

然后让样机使用这台 DNS。

如果样机使用 HTTPS，还需要给测试域名准备测试 CA/证书，并让样机信任测试 CA；否则 TLS 校验会在到达 `/nic/update` 之前失败。

## 12. 与 No-IP 实际协议的关系

这是一个**测试 Mock**，不会修改真实 No-IP DNS。

当前 No-IP Dynamic DNS Integration API 使用：

```text
GET /nic/update?hostname=<hostname>&myip=<ip>
Authorization: Basic <base64(username:password)>
User-Agent: ...
```

成功/错误由 HTTP Response Body 中的协议状态以及 HTTP 状态共同构成。

参考：
- https://developer.noip.com/reference/nic_update
- https://www.noip.com/integrate/response
