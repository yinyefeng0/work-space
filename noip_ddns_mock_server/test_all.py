#!/usr/bin/env python3
import argparse
import base64
import urllib.request
import urllib.error

def call(server, scenario, hostname="test.example.com", ip="192.0.2.25",
         username="testuser", password="testpass"):
    # Set scenario through control API
    urllib.request.urlopen(
        f"{server}:8080/control?scenario={scenario}", timeout=5
    ).read()

    token = base64.b64encode(f"{username}:{password}".encode()).decode()
    url = (
        f"{server}/nic/update?"
        f"hostname={hostname}&myip={ip}"
    )

    req = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Basic {token}",
            "User-Agent": "TestCompany Router-Mock/1.0 test@example.com",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            body = r.read().decode("utf-8", "replace")
            print(f"{scenario:12} HTTP {r.status}  {body!r}")
    except urllib.error.HTTPError as e:
        print(f"{scenario:12} HTTP {e.code}  {e.read().decode('utf-8','replace')!r}")
    except Exception as e:
        print(f"{scenario:12} ERROR {e}")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--server", default="http://192.168.1.100")
    args = p.parse_args()

    scenarios = [
        "good", "nochg", "badauth", "nohost", "badagent",
        "http400", "http401", "http403", "http404",
        "http408", "http429", "http500", "http502",
        "http503", "http504", "empty200", "invalid200",
    ]

    for s in scenarios:
        call(args.server, s)
