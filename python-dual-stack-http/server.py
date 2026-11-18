#!/usr/bin/env python3
"""A small IPv4/IPv6 HTTP test server (Python 3.7+, standard library only)."""

import argparse
import json
import socket
import threading
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit


PAGE = """<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>IPv4 / IPv6 HTTP 测试</title>
<style>
body{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:50px auto;padding:0 20px;background:#f4f7fb;color:#182438}
main{background:white;border-radius:14px;padding:28px;box-shadow:0 6px 30px #18243812}
h1{font-size:26px;margin-top:0}button{background:#1764d8;color:white;border:0;border-radius:7px;padding:10px 18px;cursor:pointer}
pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#eef3fa;padding:18px;border-radius:8px}
.hint{color:#526174;font-size:14px}a{color:#1764d8}
</style>
<main>
<h1>IPv4 / IPv6 HTTP 测试</h1>
<p>页面加载成功，HTTP 服务可达。</p>
<p>当前地址：<strong id="url"></strong></p>
<button id="test">重新测试连接</button>
<p id="status" role="status">正在检测…</p>
<pre id="result"></pre>
<p class="hint">IPv4 示例：http://127.0.0.1/</p>
<p class="hint">IPv6 示例：http://[::1]/（IPv6 地址必须放在方括号内）</p>
<p class="hint">使用服务器实际 IPv4 或 IPv6 地址，可从其他设备访问。当前连接的地址族见下方检测结果；验证双栈请分别使用两种地址访问。</p>
<p><a href="/api/info">连接信息 JSON</a> · <a href="/health">健康检查</a></p>
</main>
<script>
document.getElementById('url').textContent = location.href;
async function test() {
  const button = document.getElementById('test');
  const status = document.getElementById('status');
  button.disabled = true;
  const start = performance.now();
  try {
    const response = await fetch('/api/info', {cache:'no-store'});
    if (!response.ok) throw new Error('HTTP ' + response.status);
    const data = await response.json();
    status.textContent = data.family + ' 连接正常；HTTP ' + response.status + '；请求耗时 ' + (performance.now()-start).toFixed(1) + ' ms';
    document.getElementById('result').textContent = JSON.stringify(data, null, 2);
  } catch (error) {
    status.textContent = '检测失败：' + error.message;
    document.getElementById('result').textContent = '';
  } finally { button.disabled = false; }
}
document.getElementById('test').addEventListener('click', test);
test();
</script>
</html>
""".encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    server_version = "DualStackTest/1.0"

    def do_GET(self):
        self.respond()

    def do_HEAD(self):
        self.respond(head_only=True)

    def respond(self, head_only=False):
        path = urlsplit(self.path).path
        status = 200
        if path == "/":
            content_type, body = "text/html; charset=utf-8", PAGE
        elif path == "/api/info":
            local = self.connection.getsockname()
            info = {
                "family": "IPv6" if self.connection.family == socket.AF_INET6 else "IPv4",
                "client_ip": self.client_address[0],
                "client_port": self.client_address[1],
                "server_ip": local[0],
                "server_port": local[1],
                "time_utc": datetime.now(timezone.utc).isoformat(),
            }
            content_type = "application/json; charset=utf-8"
            body = json.dumps(info, ensure_ascii=False, indent=2).encode("utf-8")
        elif path == "/health":
            content_type, body = "text/plain; charset=utf-8", b"ok\n"
        else:
            status = 404
            content_type, body = "text/plain; charset=utf-8", b"Not found\n"
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if not head_only:
            self.wfile.write(body)


class IPv6Server(ThreadingHTTPServer):
    address_family = socket.AF_INET6

    def server_bind(self):
        # Use a separate IPv4 listener for consistent Windows/Linux behavior.
        # Some older Windows Python builds omit the IPPROTO_IPV6 constant.
        self.socket.setsockopt(getattr(socket, "IPPROTO_IPV6", 41), socket.IPV6_V6ONLY, 1)
        super().server_bind()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=80, help="HTTP port (default: 80)")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    servers = []
    threads = []
    try:
        # Bind both before serving; a failed bind must not leave half a service.
        servers.append(ThreadingHTTPServer(("0.0.0.0", args.port), Handler))
        servers.append(IPv6Server(("::", args.port), Handler))
        for server in servers:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            threads.append(thread)
        print("IPv4: http://127.0.0.1:{}/".format(args.port), flush=True)
        print("IPv6: http://[::1]:{}/".format(args.port), flush=True)
        print("Listening on all IPv4 and IPv6 interfaces. Ctrl+C to stop.", flush=True)
        while all(thread.is_alive() for thread in threads):
            threads[0].join(timeout=0.5)
    except KeyboardInterrupt:
        print("\nStopping...", flush=True)
    except OSError as error:
        parser.exit(1, "Cannot listen on IPv4 and IPv6 port {}: {}\n".format(args.port, error))
    finally:
        for server, thread in zip(servers, threads):
            if thread.is_alive():
                server.shutdown()
        for server in servers:
            server.server_close()


if __name__ == "__main__":
    main()
