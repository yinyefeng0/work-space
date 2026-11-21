#!/usr/bin/python3
"""Select legacy PPPoE credentials and keep DHCPv6/RA on the physical WAN."""
import ipaddress
from pathlib import Path
import re
import shlex
import shutil
import socket
import subprocess
import xml.etree.ElementTree as ET


def prepare_auth():
    target = Path("/run/accel-ppp")
    target.mkdir(mode=0o700, exist_ok=True)
    records = []
    usernames = set()
    for number, line in enumerate(Path("/etc/ppp/chap-secrets").read_text().splitlines(), 1):
        fields = shlex.split(line, comments=True)
        if not fields:
            continue
        if len(fields) < 2:
            raise ValueError(f"invalid CHAP record at line {number}")
        if fields[1] not in ("*", socket.gethostname()):
            continue
        if len(fields) != 4 or fields[0] in usernames or fields[0] == "*" or fields[2].startswith("@"):
            raise ValueError(f"unsupported CHAP record at line {number}")
        if fields[3] != "*":
            ipaddress.IPv4Address(fields[3])
        if not fields[0] or any(any(not (32 <= ord(char) < 127) for char in value) for value in fields):
            raise ValueError(f"invalid CHAP record at line {number}")
        usernames.add(fields[0])
        # accel-ppp does not use the server field. It receives the matching subset.
        records.append(" ".join('"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
                                for value in (fields[0], "*", fields[2], fields[3])))
    if not records:
        raise ValueError("no applicable PPPoE credentials")
    pending = target / "chap-secrets.new"
    pending.touch(mode=0o600)
    pending.write_text("\n".join(records) + "\n")
    pending.replace(target / "chap-secrets")
    print(f"Loaded {len(records)} PPPoE credential rules")


def prepare_wan():
    for filename in ("/etc/dibbler/server.conf", "/etc/radvd.conf"):
        path = Path(filename)
        original = path.read_text()
        remaining = re.sub(r"^# BEGIN PPP_IFACE [^\n]+\n.*?^# END PPP_IFACE [^\n]+\n?",
                           "", original, flags=re.M | re.S)
        if re.search(r"^[ \t]*(iface|interface)\s+['\"]?ppp[0-9]+", remaining, re.M):
            raise ValueError(f"unmarked PPP block in {filename}")
        if remaining != original:
            path.write_text(remaining.rstrip() + "\n")


def keep_wan_leases():
    if subprocess.run(["pgrep", "-x", "dibbler-server"], stdout=subprocess.DEVNULL).returncode == 0:
        return
    path = Path("/var/lib/dibbler/server-AddrMgr.xml")
    if not path.exists():
        return
    wan_index = Path("/sys/class/net/wan/ifindex").read_text().strip()
    tree = ET.parse(path)
    root = tree.getroot()
    removed = 0
    lease_tags = {"AddrIA", "AddrPD", "AddrTA"}
    for client in root.findall("AddrClient"):
        for lease in list(client):
            if lease.tag in lease_tags and (
                lease.get("ifacename", "wan") != "wan" or lease.get("iface") != wan_index
            ):
                client.remove(lease)
                removed += 1
        if not any(lease.tag in lease_tags for lease in client):
            root.remove(client)
    if removed:
        backup = path.with_name("server-AddrMgr.before-accel.xml")
        if not backup.exists():
            shutil.copy2(path, backup)
        pending = path.with_suffix(".xml.new")
        pending.touch(mode=0o640)
        tree.write(pending, encoding="utf-8")
        pending.replace(path)
        print(f"Discarded {removed} old PPP/interface bindings from the WAN DHCPv6 database")


if __name__ == "__main__":
    prepare_auth()
    prepare_wan()
    keep_wan_leases()
