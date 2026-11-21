"""Read PPPoE Host-Uniq and DHCPv6 Vendor Class from a Linux cooked capture."""
import json
import os
from pathlib import Path
import re
import socket
import struct
import subprocess
import sys
import tempfile

from ipv6_clients import HOST_UNIQ_DB, MAC, VENDOR_DB, normalize_model, read_models

SLL2 = 276
MAX_ENTRIES = 512
HOST_UNIQ_MARKER = b"\xaa" * 4


def captured_packets(stream):
    header = stream.read(24)
    byte_order = {
        b"\xd4\xc3\xb2\xa1": "<", b"\x4d\x3c\xb2\xa1": "<",
        b"\xa1\xb2\xc3\xd4": ">", b"\xa1\xb2\x3c\x4d": ">",
    }.get(header[:4])
    if len(header) != 24 or not byte_order or struct.unpack_from(byte_order + "I", header, 20)[0] & 0xFFFF != SLL2:
        raise ValueError("expected a Linux SLL2 pcap stream")
    while True:
        record = stream.read(16)
        if len(record) != 16:
            break
        size = struct.unpack_from(byte_order + "I", record, 8)[0]
        if size > 65536:
            raise ValueError("pcap record exceeds capture limit")
        frame = stream.read(size)
        if len(frame) != size:
            break
        yield frame


def vendor_class(payload):
    if len(payload) < 4 or payload[0] not in (1, 3, 4, 5, 6, 8, 9, 11):
        return None
    options = payload[4:]
    while len(options) >= 4:
        code, size = struct.unpack_from("!HH", options)
        data, options = options[4:4 + size], options[4 + size:]
        if len(data) != size:
            return None
        if code != 16:
            continue
        entries = data[4:]
        labels = []
        while len(entries) >= 2:
            length = int.from_bytes(entries[:2], "big")
            value, entries = entries[2:2 + length], entries[2 + length:]
            if len(value) != length:
                return None
            try:
                label = normalize_model(value.decode("utf-8").rstrip("\0"))
            except ValueError:
                continue
            if label not in labels and len(" / ".join([*labels, label])) <= 64:
                labels.append(label)
        if labels:
            return " / ".join(labels)
    return None


def host_uniq_model(value, source_mac):
    # Lab CPE layout: MAC + marker + request ID + marker + model + marker.
    # Ordinary Host-Uniq data is opaque and must never be treated as a model.
    marker = HOST_UNIQ_MARKER
    if not value.startswith(source_mac + marker) or value[14:18] != marker:
        return None
    field, delimiter, _ = value[18:].partition(marker)
    if not delimiter:
        return None
    try:
        return normalize_model(field.rstrip(b"\0 ").decode("ascii"))
    except ValueError:
        return None


def pppoe_model(payload, source_mac):
    if len(payload) < 6:
        return None
    version, code, session, size = struct.unpack_from("!BBHH", payload)
    if version != 0x11 or code not in (0x09, 0x19) or session or len(payload) < 6 + size:
        return None
    tags = payload[6:6 + size]
    while tags:
        if len(tags) < 4:
            return None
        kind, size = struct.unpack_from("!HH", tags)
        data, tags = tags[4:4 + size], tags[4 + size:]
        if len(data) != size:
            return None
        if kind == 0x0103:
            return code, host_uniq_model(data, source_mac)
        if kind == 0:
            break
    return code, None


def read_frame(frame):
    if len(frame) < 20:
        return None
    protocol, _, ifindex, hardware, direction, address_length, address = struct.unpack_from("!HHIHBB8s", frame)
    if direction == 4:
        return None
    ethernet = hardware == 1 and address_length == 6
    mac = ":".join(f"{byte:02x}" for byte in address[:6]) if ethernet else None
    if protocol == 0x8863 and ethernet:
        observation = pppoe_model(frame[20:], address[:6])
        if observation:
            code, label = observation
            return "pppoe", ifindex, mac, label, code == 0x09
        return None
    ipv6 = frame[20:]
    if protocol != 0x86DD or len(ipv6) < 48 or ipv6[0] >> 4 != 6 or ipv6[6] != 17:
        return None
    source, target, size = struct.unpack_from("!HHH", ipv6, 40)
    if (source, target) != (546, 547) or not 12 <= size <= len(ipv6) - 40:
        return None
    label = vendor_class(ipv6[48:40 + size])
    if label is None:
        return None
    return "dhcpv6", ifindex, mac, label, False


def pppoe_mac(interface):
    try:
        sessions = subprocess.check_output(
            ["accel-cmd", "show", "sessions", "ifname,calling-sid,type,state"], text=True, timeout=5
        )
    except (OSError, subprocess.SubprocessError):
        return None
    for line in sessions.splitlines():
        fields = [part.strip().lower() for part in line.split("|")]
        if len(fields) == 4 and fields[0] == interface and fields[2:] == ["pppoe", "active"]:
            if re.fullmatch(MAC, fields[1]):
                return fields[1]
    return None


def save(path, models):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as handle:
        pending = Path(handle.name)
        try:
            json.dump(models, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
            pending.replace(path)
        finally:
            pending.unlink(missing_ok=True)


def main():
    VENDOR_DB.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    databases = {"pppoe": HOST_UNIQ_DB, "dhcpv6": VENDOR_DB}
    observed = {kind: read_models(path) for kind, path in databases.items()}
    for frame in captured_packets(sys.stdin.buffer):
        entry = read_frame(frame)
        if not entry:
            continue
        kind, index, ethernet_mac, label, new_discovery = entry
        try:
            interface = socket.if_indextoname(index)
            if interface == "wan":
                mac = ethernet_mac
            elif kind == "dhcpv6" and re.fullmatch(r"ppp\d+", interface):
                mac = pppoe_mac(interface)
                if socket.if_nametoindex(interface) != index:
                    continue
            else:
                continue
        except OSError:
            continue
        if not mac:
            continue
        models = observed[kind]
        if label is None:
            if new_discovery and mac in models:
                # A fresh PADI without a model supersedes a previously observed one.
                del models[mac]
                save(databases[kind], models)
        elif models.get(mac) != label:
            models.pop(mac, None)
            models[mac] = label
            while len(models) > MAX_ENTRIES:
                del models[next(iter(models))]
            save(databases[kind], models)


if __name__ == "__main__":
    main()
