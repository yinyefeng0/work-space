#!/usr/bin/env python3
"""Map rp-pppoe IPv4 sessions to a dedicated dynamic BIND RPZ (Python 3.7+)."""
import argparse
import ipaddress
import os
from pathlib import Path
import re
import subprocess
import sys
import syslog

ZONE = "rpz-mac.local."
KEY = "/etc/bind/pppoe-rpz.key"
WHITELIST = "/etc/ppp/dns-mac-whitelist"
MAC_RE = re.compile(r"[0-9A-F]{2}(?::[0-9A-F]{2}){5}")


def mac_address(value):
    value = value.strip().upper().replace("-", ":")
    if not MAC_RE.fullmatch(value):
        raise ValueError("Invalid MAC address: {!r}".format(value))
    return value


def load_whitelist(path):
    entries = set()
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        value = line.split("#", 1)[0].strip()
        if value:
            entries.add(mac_address(value))
    return entries


def session(env):
    ip = ipaddress.IPv4Address(env.get("PPP_REMOTE") or env.get("IPREMOTE", ""))
    iface = env.get("PPP_IFACE") or env.get("IFNAME", "")
    pid = env.get("PPPD_PID", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,15}", iface):
        raise ValueError("Missing or unsupported PPP interface name")
    if not re.fullmatch(r"[1-9][0-9]*", pid):
        raise ValueError("Missing PPPD_PID; do not guess the parent PID")
    boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    if not re.fullmatch(r"[0-9a-fA-F-]{36}", boot):
        raise ValueError("Invalid Linux boot ID")
    # A late ip-down from an old process/boot must not remove a new session.
    token = "{}-{}-{}".format(boot, pid, iface)
    return str(ip), iface, token


def names(ip):
    address = str(ipaddress.IPv4Address(ip))
    owner = "32.{}.rpz-client-ip.{}".format(
        ".".join(reversed(address.split("."))), ZONE)
    marker = "_session.{}.{}".format(address, ZONE)
    return owner, marker


def transaction(action, ip, token, allowed=False):
    if action not in ("up", "down"):
        raise ValueError("Unsupported action")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", token):
        raise ValueError("Unsafe session token")
    owner, marker = names(ip)
    lines = ["server 127.0.0.1", "zone " + ZONE]
    if action == "down":
        lines.append('prereq yxrrset {} TXT "{}"'.format(marker, token))
    lines += ["update delete " + owner + " CNAME",
              "update delete " + marker + " TXT"]
    if action == "up":
        lines.append('update add {} 60 TXT "{}"'.format(marker, token))
        if allowed:
            lines.append("update add {} 60 CNAME rpz-passthru.".format(owner))
    lines.append("send")
    return "\n".join(lines) + "\n"


def send_update(message, action):
    result = subprocess.run(
        ["/usr/bin/nsupdate", "-v", "-t", "5", "-k", KEY],
        input=message, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        universal_newlines=True, timeout=8)
    output = (result.stdout + result.stderr).strip()
    if result.returncode:
        # A value-dependent prerequisite is checked atomically by BIND.
        if action == "down" and "update failed: NXRRSET" in output:
            return False
        raise RuntimeError("nsupdate failed: " + output)
    return True


def apply_event(action, env):
    ip, iface, token = session(env)
    allowed = False
    peer = "unknown"
    if action == "up":
        # Missing MAC does not grant a bypass; the old rule is still deleted.
        try:
            peer = mac_address(env.get("REMOTENUMBER", ""))
        except ValueError:
            pass
        allowed = peer in load_whitelist(WHITELIST)
    changed = send_update(transaction(action, ip, token, allowed), action)
    message = "{} iface={} ip={} mac={} bypass={} applied={}".format(
        action, iface, ip, peer, allowed, changed)
    syslog.syslog(syslog.LOG_INFO, message)
    return message


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("up", "down", "probe"))
    args = parser.parse_args(argv)
    syslog.openlog("pppoe-rpz", syslog.LOG_PID, syslog.LOG_DAEMON)
    if args.action == "probe":
        # Deliberately do not dump the full pppd environment or credentials.
        values = {name: os.environ.get(name, "") for name in (
            "REMOTENUMBER", "PPP_REMOTE", "IPREMOTE", "PPP_IFACE", "IFNAME", "PPPD_PID")}
        message = "probe " + repr(values)
        syslog.syslog(syslog.LOG_INFO, message)
        print(message)
        return 0
    try:
        print(apply_event(args.action, os.environ))
        return 0
    except Exception as exc:
        # Hook failures are visible in syslog even when pppd discards stderr.
        syslog.syslog(syslog.LOG_ERR, "{} failed: {}".format(args.action, exc))
        print("pppoe-rpz: " + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
