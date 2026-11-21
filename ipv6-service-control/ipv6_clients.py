"""Read-only client inventory for the network lab."""

import argparse
from collections import defaultdict
from configparser import ConfigParser
from datetime import datetime, timedelta, timezone
import ipaddress
import json
import os
from operator import itemgetter
from pathlib import Path
import re
import shlex
import subprocess
import time
from unicodedata import east_asian_width, combining
import xml.etree.ElementTree as ET

MAC = r"(?:[0-9a-f]{2}:){5}[0-9a-f]{2}"
LOCAL_TZ = timezone(timedelta(hours=8))
UNKNOWN = "未知"
ACCEL_CONFIG = Path("/etc/accel-ppp/production.conf")
VENDOR_DB = Path("/var/lib/ipv6-service-control/dhcpv6-vendor-classes.json")
HOST_UNIQ_DB = Path("/var/lib/ipv6-service-control/pppoe-host-uniq-models.json")


def read(path):
    return Path(path).read_text(encoding="utf-8", errors="replace")


def ip_json(*args):
    return json.loads(subprocess.check_output(("ip", "-j", *args), text=True, timeout=5))


def xml_snapshot(path):
    # Dibbler can rewrite its snapshot while this command is reading.
    for attempt in range(3):
        try:
            return ET.fromstring(read(path))
        except ET.ParseError:
            if attempt == 2:
                raise
            time.sleep(0.05)


def duration(value):
    if value in (None, ""):
        return UNKNOWN
    if str(value) in ("infinity", "infinite", "4294967295"):
        return "无限"
    return f"{value}s"


def clock_label(epoch):
    return datetime.fromtimestamp(epoch, LOCAL_TZ).strftime("%Y-%m-%d %H:%M:%S")


def ppp_options(*paths):
    options = defaultdict(list)
    for path in paths:
        for line in read(path).splitlines():
            parts = shlex.split(line, comments=True)
            if parts:
                options[parts[0]].append(" ".join(parts[1:]))
    return options


def ppp_sessions(links, rotation, monotonic):
    boot = read("/proc/sys/kernel/random/boot_id").strip()
    ticks = os.sysconf("SC_CLK_TCK")
    sessions = {}
    for name, link in links.items():
        if link.get("link_type") != "ppp" or "UP" not in link.get("flags", []):
            continue
        try:
            pid = read(f"/run/{name}.pid").split()[0]
            if not pid.isdigit() or read(f"/proc/{pid}/comm").strip() != "pppd":
                continue
            argv = read(f"/proc/{pid}/cmdline").rstrip("\0").split("\0")
            status = read(f"/proc/{pid}/stat").rsplit(")", 1)[1].split()
        except (FileNotFoundError, ProcessLookupError, IndexError):
            continue
        match = re.search(rf"(?:^|\s)-e\s+(\d+):({MAC})(?:\s|$)", " ".join(argv), re.I)
        if not match or status[0] in ("Z", "X"):
            continue
        session, mac = match.group(1), match.group(2).lower()
        launch = "|".join((boot, pid, status[19]))
        selected = rotation.get("launches", {}).get(launch, {})
        if selected.get("client") != mac:
            selected = {}
        path = argv[argv.index("file") + 1] if "file" in argv[:-1] else "/etc/ppp/pppoe-server-options"
        opts = ppp_options("/etc/ppp/options", path)
        ipv4 = next((v for v in link["addr_info"] if v["family"] == "inet"), {})
        ipv6 = next((v for v in link["addr_info"] if v["family"] == "inet6" and v["scope"] == "link"), {})
        dns = None
        if ipv4:
            dns = selected.get("dns4")
            if not dns and not any("ppp-dns-ipcp.so" in item for item in opts["plugin"]):
                dns = ", ".join(opts["ms-dns"][-2:])
        sessions[name] = {
            "mac": mac, "session": session, "age": max(0, int(monotonic - int(status[19]) / ticks)),
            "ipv4": ipv4.get("address"), "gateway": ipv4.get("local"),
            "dns": dns, "peer6": ipv6.get("address"), "gateway6": ipv6.get("local"),
            "echo": opts.get("lcp-echo-interval", ["0"])[-1],
            "misses": opts.get("lcp-echo-failure", ["0"])[-1],
            "maxconnect": opts.get("maxconnect", ["0"])[-1],
            "idle": opts.get("idle", ["0"])[-1],
        }
    return sessions


def accel_sessions(links, rotation):
    config = ConfigParser(delimiters=("=",), allow_no_value=True, strict=False, interpolation=None)
    with ACCEL_CONFIG.open() as handle:
        config.read_file(handle)
    ppp, dhcp, nd = (config[section] for section in ("ppp", "ipv6-dhcp", "ipv6-nd"))
    cli = subprocess.check_output(("accel-cmd", "show", "sessions",
                                   "ifname,calling-sid,sid,uptime-raw,type,state,ip6,ip6-dp"),
                                  text=True, timeout=5)
    sessions = {}
    for line in cli.splitlines():
        fields = [field.strip() for field in line.split("|")]
        if len(fields) != 8:
            continue
        name, mac, sid, uptime, transport, state, address, prefix = fields
        if (transport, state) != ("pppoe", "active") or not re.fullmatch(MAC, mac, re.I) or name not in links:
            continue
        mac = mac.lower()
        selected = rotation.get("launches", {}).get("accel|" + sid.lower(), {})
        if selected.get("client") != mac:
            selected = {}
        ipv4 = next((v for v in links[name]["addr_info"] if v["family"] == "inet"), {})
        ipv6 = next((v for v in links[name]["addr_info"] if v["family"] == "inet6" and v["scope"] == "link"), {})
        sessions[name] = {
            "mac": mac, "session": sid, "age": uptime,
            "ipv4": ipv4.get("address"), "gateway": ipv4.get("local"),
            "dns": selected.get("dns4"), "peer6": ipv6.get("address"), "gateway6": ipv6.get("local"),
            "echo": ppp.get("lcp-echo-interval", "0"), "misses": ppp.get("lcp-echo-failure", "0"),
            "maxconnect": "0", "idle": "0", "native": True,
            "address6": address, "prefix6": prefix, "dns6": selected.get("dns"),
            "aftr": dhcp.get("aftr-gw"), "preferred": dhcp.get("pref-lifetime"),
            "valid": dhcp.get("valid-lifetime"), "ra_mtu": nd.get("AdvLinkMTU"),
        }
    return sessions


def duid_mac(duid):
    parts = duid.lower().split(":")
    if (parts[:4] == ["00", "03", "00", "01"] and len(parts) == 10
            or parts[:4] == ["00", "01", "00", "01"] and len(parts) == 14):
        mac = ":".join(parts[-6:])
        if re.fullmatch(MAC, mac):
            return mac
    return None


def dibbler_data(links, sessions, neighbours, monotonic, running):
    leases = xml_snapshot("/var/lib/dibbler/server-AddrMgr.xml")
    by_index = {str(link["ifindex"]): name for name, link in links.items()}
    if running:
        config = xml_snapshot("/var/lib/dibbler/server-CfgMgr.xml")
        policies = {
            iface.get("name"): {option.get("type"): (option.text or "").strip()
                                for option in iface.findall("extraOption")}
            for iface in config.findall("SrvCfgIface")
            if by_index.get(iface.get("ifindex")) == iface.get("name")
        }
    else:
        policies = {}
        interface = None
        for line in read("/etc/dibbler/server.conf").splitlines():
            match = re.match(r"""^\s*iface\s+['"]?([^'"\s{]+)""", line)
            if match:
                interface = match[1]
                policies.setdefault(interface, {})
            option = re.match(r"^\s*option\s+(aftr|dns-server)\s+([^#]+)", line, re.I)
            if option and interface:
                code = "64" if option[1].lower() == "aftr" else "23"
                policies[interface][code] = option[2].strip()
    records = defaultdict(list)
    for client in leases.findall("AddrClient"):
        duid = (client.findtext("duid") or "").strip()
        for binding in client:
            if binding.tag not in ("AddrIA", "AddrPD"):
                continue
            name = by_index.get(binding.get("iface"))
            saved_name = binding.get("ifacename")
            if not name or (saved_name and saved_name != name):
                continue
            remote = binding.get("unicast", "")
            ppp = sessions.get(name)
            mac_from_duid = duid_mac(duid)
            if ppp:
                # Do not attach an old peer's lease to a reused PPP interface.
                if remote != ppp["peer6"] and mac_from_duid != ppp["mac"]:
                    continue
                mac = ppp["mac"]
            else:
                mac = neighbours.get(remote) if name == "wan" else None
                mac = mac or mac_from_duid
            for entry in binding.findall("AddrAddr" if binding.tag == "AddrIA" else "AddrPrefix"):
                stamp = int(entry.get("timestamp", "-1"))
                elapsed = int(monotonic) - stamp if 0 <= stamp <= monotonic else None
                valid = entry.get("valid")
                remaining = None
                if valid == "4294967295":
                    remaining = "infinity"
                elif elapsed is not None and valid and valid.isdigit():
                    remaining = max(0, int(valid) - elapsed)
                label = "IA_NA" if binding.tag == "AddrIA" else "IA_PD"
                address = (entry.text or "").strip()
                if label == "IA_PD":
                    prefix = address + "/" + entry.get("length", "?")
                    try:
                        network = ipaddress.IPv6Network(prefix, strict=False)
                        address = str(network)
                        if ipaddress.IPv6Address(entry.text.strip()) != network.network_address:
                            address += f"（原始值 {prefix}）"
                    except (ValueError, AttributeError):
                        address = prefix
                record = {
                    "iface": name, "label": label, "address": address, "state": binding.get("state"),
                    "preferred": entry.get("pref"), "valid": valid, "remaining": remaining,
                    "t1": binding.get("T1"), "t2": binding.get("T2"),
                }
                records[mac or f"MAC 未识别 / DUID {duid or UNKNOWN}"].append(record)
    return records, policies


def dnsmasq_settings():
    options = {}
    ranges = []
    lease_file = "/var/lib/misc/dnsmasq.leases"
    for line in read("/etc/dnsmasq.conf").splitlines():
        key, _, value = line.split("#", 1)[0].strip().partition("=")
        fields = [field.strip() for field in value.split(",")]
        if key == "dhcp-option" and fields[0] in ("3", "6", "58", "59"):
            options[fields[0]] = ", ".join(fields[1:])
        elif key == "dhcp-leasefile" and value.strip():
            lease_file = value.strip()
        elif key == "dhcp-range" and len(fields) >= 3:
            # This lab uses explicit IPv4 start/end ranges without tags.
            try:
                first, last = (ipaddress.IPv4Address(item) for item in fields[:2])
            except ipaddress.AddressValueError:
                continue
            length = re.fullmatch(r"(\d+)([smhdw]?)", fields[-1], re.I)
            if length:
                unit = {"": 1, "s": 1, "m": 60, "h": 3600, "d": 86400, "w": 604800}
                ranges.append((first, last, int(length[1]) * unit[length[2].lower()]))
    return options, ranges, lease_file


def dhcpv4_data(now):
    options, ranges, lease_file = dnsmasq_settings()
    records = defaultdict(list)
    for line in read(lease_file).splitlines():
        fields = line.split()
        if len(fields) < 4 or not re.fullmatch(MAC, fields[1], re.I) or not fields[0].isdigit():
            continue
        expiration, mac, address, hostname = int(fields[0]), fields[1].lower(), fields[2], fields[3]
        if expiration and expiration <= now:
            continue
        ip = ipaddress.IPv4Address(address)
        lease = next((length for first, last, length in ranges if first <= ip <= last), None)
        records[mac].append((address, hostname, expiration, lease))
    return records, options


def ra_settings():
    config = re.sub(r"#.*", "", read("/etc/radvd.conf"))
    result = {}
    for match in re.finditer(r"(?ms)^\s*interface\s+(\S+)\s*\{(.*?)(?=^\s*interface\s+|\Z)", config):
        name, body = match.groups()
        body = body.strip()
        options = dict(re.findall(r"(?m)^\s*(\w+)\s+([^;\s]+)\s*;", body))
        prefixes = []
        for prefix, block in re.findall(r"\bprefix\s+(\S+)\s*\{([^{}]*)\}", body):
            values = dict(re.findall(r"(\w+)\s+([^;\s]+)\s*;", block))
            prefixes.append(f"{prefix}（首选 {duration(values.get('AdvPreferredLifetime'))}，"
                            f"有效 {duration(values.get('AdvValidLifetime'))}）")
        maximum = options.get("MaxRtrAdvInterval", "600")
        minimum = options.get("MinRtrAdvInterval", str(float(maximum) / 3))
        lifetime = options.get("AdvDefaultLifetime", str(int(3 * float(maximum))))
        if options.get("AdvSendAdvert") == "on":
            result[name] = (prefixes, minimum, maximum, lifetime)
    return result


def print_client(mac, sessions, records, leases, policies, ra, dhcp_options, now, services, model=None):
    print(f"\n{mac}" + (f" · {model}" if model else ""))
    interfaces = {record["iface"] for record in records}
    for name, ppp in sessions:
        interfaces.add(name)
        ipv4 = (f"{ppp['ipv4']} · 网关 {ppp['gateway']} · DNS（会话配置）{ppp['dns'] or UNKNOWN}"
                if ppp["ipv4"] else "IPv4 未协商（IPCP）")
        print(f"  PPPoE {name} · Session {ppp['session']} · 已连接 {duration(ppp['age'])}")
        print(f"    {ipv4}")
        if ppp["peer6"]:
            print(f"    IPv6CP 对端 {ppp['peer6']} · 本端 {ppp['gateway6']}")
        print(f"    LCP 保活 {duration(ppp['echo'])} / 连续未应答 {ppp['misses']} 次 · 无 DHCP T1/T2")
        for label, key in (("会话上限", "maxconnect"), ("空闲超时", "idle")):
            value = ppp[key]
            if value != "0":
                print(f"    {label} {duration(value)}")
        if ppp.get("native") and ppp["address6"]:
            print(f"  accel-ppp DHCPv6 {name} · IA_NA {ppp['address6']} · IA_PD {ppp['prefix6'] or '未分配'}")
            print(f"    首选 {duration(ppp['preferred'])} / 有效 {duration(ppp['valid'])}（配置值）"
                  f" · DNS {ppp['dns6'] or UNKNOWN} · AFTR-Name {ppp['aftr'] or '已禁用'}")
            print(f"    RA MTU {ppp['ra_mtu'] or UNKNOWN}")
    if leases:
        interfaces.add("wan")
    for name in sorted(interfaces):
        policy = policies.get(name)
        bindings = [record for record in records if record["iface"] == name]
        if policy is not None or bindings:
            print(f"  Dibbler {name}" + ("" if services["dibbler"] else " · 服务已停止，以下为快照及配置"))
            for record in bindings:
                remaining = record["remaining"]
                status = ("已过期的快照记录" if remaining == 0 else
                          "剩余 " + duration(remaining))
                print(f"    {record['label']} {record['address']} · {status} · {record['state'] or UNKNOWN}")
                print(f"      T1 {duration(record['t1'])} / T2 {duration(record['t2'])}"
                      f" · 首选 {duration(record['preferred'])} / 有效 {duration(record['valid'])}")
            if not bindings:
                print("    当前快照无 IA_NA / IA_PD 租约")
            if policy is not None:
                aftr = policy.get("64")
                print(f"    DNS（Option 23）{policy.get('23') or '未配置'}"
                      f" · AFTR-Name（Option 64）{'已启用 ' + aftr if aftr else '已禁用'}")
            else:
                print("    DNS / AFTR-Name 未读到该接口的配置")
        if name in ra:
            prefixes, minimum, maximum, lifetime = ra[name]
            suffix = "配置值" if services["radvd"] else "服务已停止，以下为配置值"
            print(f"  radvd {name} · RA/SLAAC 前缀（{suffix}）" + (" " + "、".join(prefixes) if prefixes else " 无"))
            print(f"    RA 通告间隔 {minimum}–{maximum}s · 默认路由有效 {duration(lifetime)}")
    for address, hostname, expiration, lease in leases:
        title = f"  dnsmasq {address}" + (f" · {hostname}" if hostname != "*" else "")
        print(title + ("" if services["dnsmasq"] else " · 服务已停止，以下为租约快照"))
        print(f"    网关（配置）{dhcp_options.get('3', UNKNOWN)} · DNS（配置）{dhcp_options.get('6', UNKNOWN)}")
        if expiration:
            print(f"    到期 {clock_label(expiration)} · 剩余 {duration(max(0, expiration - int(now)))}")
        else:
            print("    租约无限")
        if lease and expiration:
            t1, t2 = dhcp_options.get("58", lease // 2), dhcp_options.get("59", lease * 7 // 8)
            print(f"    地址池租期 {duration(lease)} · T1 约 {duration(t1)} / T2 约 {duration(t2)}（基于配置估算）")


def session_uptime(age):
    days, seconds = divmod(int(age), 86400)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    clock = f"{hours:02}:{minutes:02}:{seconds:02}"
    return f"{days}.{clock}" if days else clock


def normalize_model(label):
    if not isinstance(label, str):
        raise ValueError("型号必须是文本")
    label = label.strip()
    if not label or len(label) > 64 or "|" in label or not label.isprintable():
        raise ValueError("型号须为 1–64 个可打印字符，且不能包含 |")
    return label


def read_models(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    if not isinstance(data, dict) or any(not re.fullmatch(MAC, mac, re.I) for mac in data):
        raise ValueError("型号记录应以 MAC 为键")
    return {mac.lower(): normalize_model(label) for mac, label in data.items()}


def resolve_models(host_uniq, vendor_classes, leases):
    dhcp_models = dict(vendor_classes)
    for mac, items in leases.items():
        for _, hostname, _, _ in items:
            if hostname in ("", "*", "-"):
                continue
            try:
                dhcp_models[mac] = normalize_model(hostname)
            except ValueError:
                continue
            break
    return {**vendor_classes, **host_uniq}, dhcp_models


def visible_leases(sessions, dibbler, leases):
    if sessions:
        active_interfaces = {name for name, _ in sessions}
        return [record for record in dibbler if record["iface"] in active_interfaces], ()
    return dibbler, leases


def client_rows(clients, grouped, dibbler, leases, ppp_models, dhcp_models):
    dial_rows, lease_rows = [], []

    def addresses(bindings, label):
        return ", ".join(dict.fromkeys(record["address"].split("（", 1)[0]
                                       for record in bindings if record["label"] == label))

    for mac in clients:
        sessions = grouped.get(mac, ())
        records, dhcpv4 = visible_leases(sessions, dibbler.get(mac, ()), leases.get(mac, ()))
        by_interface = defaultdict(list)
        for record in records:
            by_interface[record["iface"]].append(record)
        for name, ppp in sessions:
            bindings = [record for record in by_interface.pop(name, ()) if record["remaining"] != 0]
            dial_rows.append((name, ppp_models.get(mac), mac, ppp["session"], ppp["ipv4"],
                              ppp.get("address6") or addresses(bindings, "IA_NA"),
                              ppp.get("prefix6") or addresses(bindings, "IA_PD"),
                              "pppoe", "active", session_uptime(ppp["age"])))

        ipv4 = ", ".join(dict.fromkeys(lease[0] for lease in dhcpv4))
        if ipv4:
            by_interface.setdefault("wan", [])
        for name, bindings in sorted(by_interface.items()):
            v4 = ipv4 if name == "wan" else ""
            current = [record for record in bindings if record["remaining"] != 0]
            protocols = "dhcp4+6" if v4 and bindings else ("dhcp4" if v4 else "dhcp6")
            lease_rows.append((name, dhcp_models.get(mac), mac, None, v4, addresses(current or bindings, "IA_NA"),
                               addresses(current or bindings, "IA_PD"), protocols,
                               "lease" if v4 or current else "expired", None))
    order = itemgetter(0, 2)
    return sorted(dial_rows, key=order) + sorted(lease_rows, key=order)


def print_client_table(rows):
    columns = ("ifname", "model", "mac", "sid", "ip", "ip6", "ip6-dp", "type", "state", "uptime")
    cells = [columns, *(tuple(str(cell) if cell else "-" for cell in row) for row in rows)]

    def width(text):
        return sum(2 if east_asian_width(char) in ("F", "W") else 1
                   for char in text if not combining(char))

    widths = [max(map(width, column)) for column in zip(*cells)]
    print(" " + " | ".join(label + " " * (size - width(label)) for label, size in zip(columns, widths)))
    print("+".join("-" * (size + 2) for size in widths))
    for row in cells[1:]:
        print(" " + " | ".join(cell + " " * (size - width(cell)) for cell, size in zip(row, widths)))


def report(argv, processes):
    parser = argparse.ArgumentParser(prog="ipv6 clients", description="按 MAC 查看当前拨号和 DHCP 租约。")
    parser.add_argument("mac", nargs="?", type=str.lower, help="可选，按完整 MAC 筛选")
    parser.add_argument("--detail", action="store_true", help="按客户端展开 DNS、RA 和租约时间等详情")
    args = parser.parse_args(argv)
    if args.mac and not re.fullmatch(MAC, args.mac):
        parser.error("MAC 格式应为 aa:bb:cc:dd:ee:ff")
    now, monotonic = time.time(), time.monotonic()
    links = {x["ifname"]: x for x in ip_json("addr", "show")}
    neighbours = {
        item["dst"]: item["lladdr"].lower()
        for item in ip_json("-6", "neigh", "show", "dev", "wan")
        if re.fullmatch(MAC, item.get("lladdr", ""), re.I)
    } if "wan" in links else {}
    services = {key: bool(processes(binary)) for key, binary in (
        ("dibbler", "dibbler-server"), ("radvd", "radvd"), ("dnsmasq", "dnsmasq"),
    )}
    warnings = []
    try:
        rotation = json.loads(read("/var/lib/dibbler/ppp-dns-rotation.json"))
    except (OSError, ValueError):
        rotation = {}
        warnings.append("未读到 DNS 轮换记录，部分 PPPoE DNS 可能显示未知")
    if ACCEL_CONFIG.exists():
        sessions = accel_sessions(links, rotation) if processes("accel-pppd") else {}
    else:
        sessions = ppp_sessions(links, rotation, monotonic)
    grouped = defaultdict(list)
    for name, session in sorted(sessions.items()):
        grouped[session["mac"]].append((name, session))
    try:
        dibbler, policies = dibbler_data(links, sessions, neighbours, monotonic, services["dibbler"])
    except (OSError, ET.ParseError, ValueError) as error:
        dibbler, policies = {}, {}
        warnings.append(f"无法读取 Dibbler 快照：{error}")
    try:
        leases, dhcp_options = dhcpv4_data(now)
    except (OSError, ValueError) as error:
        leases, dhcp_options = {}, {}
        warnings.append(f"无法读取 dnsmasq 租约：{error}")
    observed = {}
    for path, source in ((HOST_UNIQ_DB, "PPPoE Host-Uniq"), (VENDOR_DB, "DHCPv6 Vendor Class")):
        try:
            observed[path] = read_models(path)
        except (OSError, ValueError) as error:
            observed[path] = {}
            warnings.append(f"无法读取 {source}：{error}")
    ppp_models, dhcp_models = resolve_models(observed[HOST_UNIQ_DB], observed[VENDOR_DB], leases)
    if args.detail:
        try:
            ra = ra_settings()
        except (OSError, ValueError) as error:
            ra = {}
            warnings.append(f"无法读取 radvd 配置：{error}")

    clients = sorted(set(grouped) | set(dibbler) | set(leases))
    if args.mac:
        clients = [mac for mac in clients if mac == args.mac]
    if args.detail:
        print(f"ipv6 clients · {len(clients)} 个客户端 · {clock_label(now)}（北京时间）")
    for warning in warnings:
        print("提示  " + warning)
    if args.detail:
        for mac in clients:
            sessions = grouped.get(mac, ())
            records, dhcpv4 = visible_leases(sessions, dibbler.get(mac, ()), leases.get(mac, ()))
            model = ppp_models.get(mac) if sessions else dhcp_models.get(mac)
            print_client(mac, sessions, records, dhcpv4, policies, ra, dhcp_options, now, services, model)
    else:
        print_client_table(client_rows(clients, grouped, dibbler, leases, ppp_models, dhcp_models))
    if not clients:
        print("未找到匹配的拨号会话或租约。")
    return int(bool(args.mac and not clients))
