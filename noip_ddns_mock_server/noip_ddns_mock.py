#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
No-IP DDNS Mock Server
For router/CPE DDNS black-box testing.

Ports:
  - update API: 80 by default
  - control/web UI: 8080 by default

Example:
  sudo python3 noip_ddns_mock.py --update-port 80 --control-port 8080

Router update URL:
  http://<server-ip>/nic/update?hostname=test.example.com&myip=192.0.2.25

Default credentials:
  username: testuser
  password: testpass

The server intentionally does NOT perform real DNS changes.
It records the requested hostname/IP in memory and logs requests to ddns_requests.jsonl.
"""

import argparse
import base64
import errno
import html
import ipaddress
import json
import os
import socket
import ssl
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlencode, urlparse

STATE = {
    "scenario": "good",
    "status_code": 200,
    "body_mode": "auto",
    "delay": 0.0,
    "reset": False,
    "username": "testuser",
    "password": "testpass",
    "allowed_hosts": set(),
    "records": {},       # hostname -> {"ipv4": "...", "ipv6": "...", "updated_at": "..."}
    "requests": 0,
    "last_request": None,
}
LOCK = threading.RLock()
LOG_FILE = "ddns_requests.jsonl"

SCENARIOS = {
    "good":       {"status": 200, "body": "good"},
    "nochg":      {"status": 200, "body": "nochg"},
    "nohost":     {"status": 200, "body": "nohost"},
    "badauth":    {"status": 200, "body": "badauth"},
    "badagent":   {"status": 200, "body": "badagent"},
    "donator":    {"status": 200, "body": "!donator"},
    "abuse":      {"status": 200, "body": "abuse"},
    "911":        {"status": 200, "body": "911"},
    "http400":    {"status": 400, "body": "bad request"},
    "http401":    {"status": 401, "body": "unauthorized"},
    "http403":    {"status": 403, "body": "forbidden"},
    "http404":    {"status": 404, "body": "not found"},
    "http408":    {"status": 408, "body": "request timeout"},
    "http409":    {"status": 409, "body": "conflict"},
    "http429":    {"status": 429, "body": "too many requests"},
    "http500":    {"status": 500, "body": "internal server error"},
    "http502":    {"status": 502, "body": "bad gateway"},
    "http503":    {"status": 503, "body": "service unavailable"},
    "http504":    {"status": 504, "body": "gateway timeout"},
    "empty200":   {"status": 200, "body": ""},
    "invalid200": {"status": 200, "body": "THIS_IS_NOT_A_VALID_NOIP_RESPONSE"},
    "large200":   {"status": 200, "body": "X" * 1024 * 1024},
    "delay":      {"status": 200, "body": "good", "delay": 30},
    "reset":      {"status": 0, "body": "", "reset": True},
    "timeout":    {"status": 0, "body": "", "delay": 120},
}

def now_iso():
    return datetime.now(timezone.utc).isoformat()

def client_ip(handler):
    address = ipaddress.ip_address(handler.client_address[0].split("%", 1)[0])
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped:
        address = address.ipv4_mapped
    return str(address)

def parse_basic_auth(headers):
    value = headers.get("Authorization", "")
    if not value.lower().startswith("basic "):
        return None, None
    try:
        raw = base64.b64decode(value.split(None, 1)[1]).decode("utf-8")
        if ":" not in raw:
            return None, None
        return raw.split(":", 1)
    except Exception:
        return None, None

def ip_value(value):
    """Return (ipv4, ipv6) from a No-IP myip/myipv6 style value."""
    v4 = None
    v6 = None
    if not value:
        return v4, v6
    for item in value.split(","):
        item = item.strip()
        if not item:
            continue
        try:
            ip = ipaddress.ip_address(item)
            if ip.version == 4:
                v4 = str(ip)
            else:
                v6 = str(ip)
        except ValueError:
            pass
    return v4, v6

def response_ip_text(hostname):
    with LOCK:
        rec = STATE["records"].get(hostname, {})
        vals = []
        if rec.get("ipv4"):
            vals.append(rec["ipv4"])
        if rec.get("ipv6"):
            vals.append(rec["ipv6"])
        return ",".join(vals)

def append_log(entry):
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except Exception as e:
        print(f"[WARN] log write failed: {e}")

def build_response(scenario, hostname, requested_v4, requested_v6):
    cfg = SCENARIOS.get(scenario, SCENARIOS["http500"])
    status = cfg.get("status", 200)
    body = cfg.get("body", "")
    delay = cfg.get("delay", 0)
    reset = cfg.get("reset", False)

    if scenario in ("good", "nochg"):
        current = response_ip_text(hostname)
        requested = ",".join(x for x in (requested_v4, requested_v6) if x)
        if scenario == "good":
            body = "good " + (requested or "0.0.0.0")
        else:
            body = "nochg " + (current or requested or "0.0.0.0")

    return status, body, delay, reset

class UpdateHandler(BaseHTTPRequestHandler):
    server_version = "NoIP-DDNS-Mock/1.0"

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/nic/update":
            self.send_error(404, "Not Found")
            return

        qs = parse_qs(parsed.query, keep_blank_values=True)
        hostname_raw = qs.get("hostname", [""])[0]
        myip = qs.get("myip", [""])[0]
        myipv6 = qs.get("myipv6", [""])[0]
        user_agent = self.headers.get("User-Agent", "")

        username, password = parse_basic_auth(self.headers)

        with LOCK:
            scenario = STATE["scenario"]
            configured_user = STATE["username"]
            configured_pass = STATE["password"]
            allowed_hosts = set(STATE["allowed_hosts"])
            STATE["requests"] += 1

        peer_ip = client_ip(self)
        v4, v6 = ip_value(myip if "myip" in qs else peer_ip)
        mv4, mv6 = ip_value(myipv6)
        if mv6:
            v6 = mv6
        if mv4:
            v4 = mv4

        # Authentication scenarios override normal authentication.
        if scenario == "badauth":
            status, body, delay, reset = 200, "badauth", 0, False
        elif scenario == "nohost":
            status, body, delay, reset = 200, "nohost", 0, False
        elif scenario == "badagent":
            status, body, delay, reset = 200, "badagent", 0, False
        else:
            if username != configured_user or password != configured_pass:
                status, body, delay, reset = 200, "badauth", 0, False
            elif not hostname_raw:
                status, body, delay, reset = 200, "nohost", 0, False
            elif allowed_hosts and hostname_raw not in allowed_hosts:
                status, body, delay, reset = 200, "nohost", 0, False
            else:
                status, body, delay, reset = build_response(
                    scenario, hostname_raw, v4, v6
                )

        entry = {
            "time": now_iso(),
            "client": peer_ip,
            "method": "GET",
            "path": parsed.path,
            "hostname": hostname_raw,
            "myip": myip,
            "myipv6": myipv6,
            "parsed_ipv4": v4,
            "parsed_ipv6": v6,
            "username": username,
            "user_agent": user_agent,
            "scenario": scenario,
            "response_status": status,
            "response_body": body[:4096],
        }

        with LOCK:
            STATE["last_request"] = entry

        append_log(entry)

        print(
            f"[{entry['time']}] {entry['client']} "
            f"hostname={hostname_raw!r} myip={myip!r} myipv6={myipv6!r} "
            f"scenario={scenario} -> {status or 'RESET'} {body[:120]!r}"
        )

        if reset:
            self.close_connection = True
            try:
                self.connection.shutdown(socket.SHUT_RDWR)
            except Exception:
                pass
            try:
                self.connection.close()
            except Exception:
                pass
            return

        if delay:
            print(f"    [delay] sleeping {delay}s")
            time.sleep(delay)

        # A single-family update preserves the other DNS record.
        if status == 200 and body.startswith("good ") and (v4 or v6):
            with LOCK:
                record = STATE["records"].get(hostname_raw, {})
                STATE["records"][hostname_raw] = {
                    "ipv4": v4 or record.get("ipv4"),
                    "ipv6": v6 or record.get("ipv6"),
                    "updated_at": now_iso(),
                }

        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Content-Length", str(len(body.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))

    def log_message(self, fmt, *args):
        return

class ControlHandler(BaseHTTPRequestHandler):
    server_version = "NoIP-DDNS-Control/1.0"

    def send_json(self, obj, status=200):
        data = json.dumps(obj, ensure_ascii=False, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query, keep_blank_values=True)

        if parsed.path == "/":
            self.send_html()
            return

        if parsed.path == "/status":
            with LOCK:
                result = {
                    "scenario": STATE["scenario"],
                    "status_code": STATE["status_code"],
                    "body_mode": STATE["body_mode"],
                    "delay": STATE["delay"],
                    "reset": STATE["reset"],
                    "username": STATE["username"],
                    "allowed_hosts": sorted(STATE["allowed_hosts"]),
                    "requests": STATE["requests"],
                    "last_request": STATE["last_request"],
                    "records": STATE["records"],
                }
            self.send_json(result)
            return

        if parsed.path == "/control":
            self.apply_control(qs)
            return

        if parsed.path == "/reset":
            with LOCK:
                STATE["records"].clear()
                STATE["requests"] = 0
                STATE["last_request"] = None
            self.send_json({"ok": True, "message": "state reset"})
            return

        self.send_error(404)

    def do_POST(self):
        parsed = urlparse(self.path)
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8", "replace")
        qs = parse_qs(body, keep_blank_values=True)
        if parsed.path == "/control":
            self.apply_control(qs)
            return
        self.send_error(404)

    def apply_control(self, qs):
        scenario = qs.get("scenario", [None])[0]
        username = qs.get("username", [None])[0]
        password = qs.get("password", [None])[0]
        delay = qs.get("delay", [None])[0]
        hosts = qs.get("hosts", [None])[0]

        with LOCK:
            if scenario is not None:
                if scenario not in SCENARIOS:
                    self.send_json({"ok": False, "error": "unknown scenario",
                                    "scenarios": sorted(SCENARIOS)}, 400)
                    return
                STATE["scenario"] = scenario
            if username is not None:
                STATE["username"] = username
            if password is not None:
                STATE["password"] = password
            if delay is not None:
                try:
                    STATE["delay"] = max(0.0, float(delay))
                except ValueError:
                    self.send_json({"ok": False, "error": "invalid delay"}, 400)
                    return
            if hosts is not None:
                STATE["allowed_hosts"] = {
                    h.strip() for h in hosts.split(",") if h.strip()
                }

            STATE["status_code"] = SCENARIOS[STATE["scenario"]].get("status", 200)
            STATE["body_mode"] = SCENARIOS[STATE["scenario"]].get("body", "")
            STATE["reset"] = SCENARIOS[STATE["scenario"]].get("reset", False)

        self.send_json({"ok": True, "message": "scenario updated"})

    def send_html(self):
        with LOCK:
            scenario = STATE["scenario"]
            last = STATE["last_request"]
            records = dict(STATE["records"])
            username = STATE["username"]
            allowed = sorted(STATE["allowed_hosts"])

        rows = "".join(
            f"<tr><td>{html.escape(h)}</td>"
            f"<td>{html.escape(str(r.get('ipv4','')))}</td>"
            f"<td>{html.escape(str(r.get('ipv6','')))}</td>"
            f"<td>{html.escape(str(r.get('updated_at','')))}</td></tr>"
            for h, r in records.items()
        ) or "<tr><td colspan=4>No records</td></tr>"

        scenario_options = "".join(
            f"<option value='{html.escape(s)}' {'selected' if s == scenario else ''}>{html.escape(s)}</option>"
            for s in sorted(SCENARIOS)
        )

        last_html = html.escape(json.dumps(last, ensure_ascii=False, indent=2)) if last else "None"

        page = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>No-IP DDNS Mock</title>
<style>
body{{font-family:Arial,sans-serif;max-width:1100px;margin:30px auto;padding:0 20px}}
.card{{border:1px solid #ddd;border-radius:10px;padding:18px;margin:15px 0}}
input,select,button{{padding:8px;margin:4px}} table{{border-collapse:collapse;width:100%}}
td,th{{border:1px solid #ddd;padding:8px;text-align:left}} pre{{background:#f5f5f5;padding:12px;overflow:auto}}
button{{cursor:pointer}}
</style></head>
<body>
<h1>No-IP DDNS Mock Server</h1>
<div class=card>
<b>Current scenario:</b> {html.escape(scenario)}<br>
<b>Username:</b> {html.escape(username)}<br>
<b>Allowed hosts:</b> {html.escape(", ".join(allowed) or "ANY")}
</div>
<div class=card>
<h2>Set scenario</h2>
<form action="/control" method="get">
<select name="scenario">{scenario_options}</select>
<label>Delay(s) <input name="delay" type="number" step="0.1" min="0" value="0"></label>
<button type="submit">Apply</button>
</form>
<p>Or directly: <code>/control?scenario=http500</code></p>
</div>
<div class=card>
<h2>Records</h2>
<table><tr><th>Hostname</th><th>IPv4</th><th>IPv6</th><th>Updated</th></tr>{rows}</table>
</div>
<div class=card><h2>Last request</h2><pre>{last_html}</pre></div>
</body></html>"""
        data = page.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        return

class ReusableThreadingHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True

class DualStackThreadingHTTPServer(ReusableThreadingHTTPServer):
    address_family = socket.AF_INET6

    def server_bind(self):
        ipv6_protocol = getattr(socket, "IPPROTO_IPV6", 41)
        self.socket.setsockopt(ipv6_protocol, socket.IPV6_V6ONLY, 0)
        super().server_bind()

def run_server(port, handler, name, cert=None, key=None, *, dual_stack=False):
    server = None
    if dual_stack and socket.has_ipv6:
        try:
            server = DualStackThreadingHTTPServer(("::", port), handler)
        except OSError as exc:
            if exc.errno not in (errno.EAFNOSUPPORT, errno.EPROTONOSUPPORT,
                                 errno.ENOPROTOOPT, errno.EADDRNOTAVAIL):
                raise
    if server is None:
        server = ReusableThreadingHTTPServer(("0.0.0.0", port), handler)

    host, bound_port = server.server_address[:2]
    endpoint = f"[{host}]:{bound_port}" if ":" in host else f"{host}:{bound_port}"
    if cert and key:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile=cert, keyfile=key)
        server.socket = context.wrap_socket(server.socket, server_side=True)
        print(f"[+] {name} HTTPS listening on {endpoint}")
    else:
        print(f"[+] {name} HTTP listening on {endpoint}")
    server.serve_forever()

def main():
    p = argparse.ArgumentParser(description="No-IP DDNS Mock Server")
    p.add_argument("--update-port", type=int, default=80)
    p.add_argument("--control-port", type=int, default=8080)
    p.add_argument("--username", default="testuser")
    p.add_argument("--password", default="testpass")
    p.add_argument("--host", action="append", default=[],
                   help="Allowed hostname; can be specified multiple times. Empty=allow any.")
    p.add_argument("--update-cert")
    p.add_argument("--update-key")
    p.add_argument("--control-cert")
    p.add_argument("--control-key")
    args = p.parse_args()

    with LOCK:
        STATE["username"] = args.username
        STATE["password"] = args.password
        STATE["allowed_hosts"] = set(args.host)

    print("============================================================")
    print(" No-IP DDNS Mock Server")
    print("============================================================")
    print(f"Update URL : http://<server-ip>:{args.update_port}/nic/update")
    print(f"Control UI : http://<server-ip>:{args.control_port}/")
    print(f"Username   : {args.username}")
    print(f"Password   : {args.password}")
    print(f"Log file   : {os.path.abspath(LOG_FILE)}")
    print("")
    print("Scenarios:")
    print("  good, nochg, nohost, badauth, badagent, donator, abuse, 911")
    print("  http400, http401, http403, http404, http408, http409, http429")
    print("  http500, http502, http503, http504, empty200, invalid200, large200")
    print("  delay, reset, timeout")
    print("============================================================")

    t1 = threading.Thread(
        target=run_server,
        args=(args.update_port, UpdateHandler, "DDNS update",
              args.update_cert, args.update_key),
        kwargs={"dual_stack": True},
        daemon=True,
    )
    t2 = threading.Thread(
        target=run_server,
        args=(args.control_port, ControlHandler, "Control",
              args.control_cert, args.control_key),
        daemon=True,
    )
    t1.start()
    t2.start()

    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        print("\n[+] stopped")

if __name__ == "__main__":
    main()
