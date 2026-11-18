# IPv4 / IPv6 HTTP 测试服务

只需 Python 3.7 或以上版本，无第三方依赖。

```powershell
python .\python-dual-stack-http\server.py
```

默认同时监听 `0.0.0.0:80` 和 `[::]:80`。按 `Ctrl+C` 停止。

- 本机 IPv4：<http://127.0.0.1/>
- 本机 IPv6：<http://[::1]/>
- 其他设备：`http://服务器IPv4/` 或 `http://[服务器IPv6]/`

页面可重复测试连接，显示实际连接使用的 IPv4 / IPv6、客户端地址、服务器地址及请求耗时。用两种地址分别访问，可验证双栈连通性。

接口：`/api/info` 返回连接信息 JSON，`/health` 返回 `ok`；支持 GET 和 HEAD。不提供本地文件浏览或上传。

```powershell
curl.exe --noproxy "*" -4 http://127.0.0.1/api/info
curl.exe --noproxy "*" -6 "http://[::1]/api/info"
```

如果 80 端口被占用，可改用 `python .\python-dual-stack-http\server.py --port 8080`，访问地址相应加上 `:8080`。Linux 上监听 80 通常需要相应权限。

跨设备访问时，需确保服务器拥有对应地址、网络路由可达，并允许入站 TCP 80。Windows 可按需在管理员 PowerShell 中放行（仅限需要开放的网络环境）：

```powershell
New-NetFirewallRule -DisplayName "Python dual-stack HTTP test" -Direction Inbound -Action Allow -Protocol TCP -LocalPort 80
```

删除该规则：

```powershell
Remove-NetFirewallRule -DisplayName "Python dual-stack HTTP test"
```

服务用于临时连通性测试，HTTP 明文传输，没有身份验证。
