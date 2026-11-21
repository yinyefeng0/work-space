"""Check DHCPv6 and RA on the isolated PPP peer."""
import ipaddress
import json
import os
import socket
import struct
import subprocess


def option(code, data):
    return struct.pack("!HH", code, len(data)) + data


def options(data):
    parsed = {}
    while data:
        code, length = struct.unpack("!HH", data[:4])
        parsed[code] = data[4:4 + length]
        data = data[4 + length:]
    return parsed


idx = socket.if_nametoindex("ppp0")
with socket.socket(socket.AF_INET6, socket.SOCK_RAW, socket.IPPROTO_ICMPV6) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BINDTODEVICE, b"ppp0\0")
    sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_MULTICAST_HOPS, 255)
    sock.settimeout(6)
    sock.sendto(struct.pack("!BBHI", 133, 0, 0, 0), ("ff02::2", 0, 0, idx))
    data, _ = sock.recvfrom(4096)
    while data[0] != 134:
        data, _ = sock.recvfrom(4096)
    assert data[5] & 0xc0 == 0xc0 and struct.unpack("!H", data[6:8])[0] == 45
    ra = {}
    tail = data[16:]
    while tail:
        length = 8 * tail[1]
        assert length
        ra[tail[0]] = tail[:length]
        tail = tail[length:]
    assert struct.unpack("!I", ra[5][4:8])[0] == 1480
    pio = ra[3]
    assert pio[2] == 64 and pio[3] & 0xc0 == 0xc0
    assert struct.unpack("!II", pio[4:12]) == (40, 30)
    slaac = str(ipaddress.IPv6Address(pio[16:32])) + "/64"
    assert ipaddress.IPv6Network(slaac).subnet_of(ipaddress.IPv6Network("2022::/48"))

with socket.socket(socket.AF_INET6, socket.SOCK_DGRAM) as sock:
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BINDTODEVICE, b"ppp0\0")
    sock.bind(("::", 546))
    sock.settimeout(6)
    clientid = option(1, b"\0\4" + os.urandom(16))
    oro = option(6, struct.pack("!HH", 23, 64))

    def exchange(kind, expected, body):
        xid = os.urandom(3)
        sock.sendto(bytes((kind,)) + xid + clientid + oro + body, ("ff02::1:2", 547, 0, idx))
        response, _ = sock.recvfrom(8192)
        assert response[:4] == bytes((expected,)) + xid, response[:4].hex()
        return options(response[4:])

    ia_na = option(3, struct.pack("!III", 1, 0, 0))
    ia_pd = option(25, struct.pack("!III", 2, 0, 0))
    offer = exchange(1, 2, ia_na + ia_pd)
    request = option(2, offer[2]) + option(3, offer[3]) + option(25, offer[25])
    reply = exchange(3, 7, request)
    renewal = option(2, reply[2]) + option(3, reply[3]) + option(25, reply[25])
    renewed = exchange(5, 7, renewal)
    assert all(reply[code] == renewed[code] for code in (3, 23, 25, 64))
    assert reply[64] == b"\x04aftr\x08fortest6\x03com\0"
    assert struct.unpack("!II", reply[3][4:12]) == (15, 24)
    assert struct.unpack("!II", reply[25][4:12]) == (15, 24)
    address_data = options(reply[3][12:])[5]
    assert struct.unpack("!II", address_data[16:24]) == (30, 40)
    address = ipaddress.IPv6Address(address_data[:16])
    assert ipaddress.IPv6Address("2020::100") <= address <= ipaddress.IPv6Address("2020::200")
    prefix_data = options(reply[25][12:])[26]
    assert struct.unpack("!II", prefix_data[:8]) == (30, 40)
    assert prefix_data[8] == 56
    prefix = ipaddress.IPv6Network((ipaddress.IPv6Address(prefix_data[9:25]), prefix_data[8]))
    assert prefix.subnet_of(ipaddress.IPv6Network("2021::/48"))
    dns = [str(ipaddress.IPv6Address(reply[23][i:i + 16])) for i in (0, 16)]

subprocess.check_call(["ip", "-6", "addr", "replace", str(address) + "/128", "dev", "ppp0"])
subprocess.check_call(["ip", "-6", "route", "replace", "2010::/64", "dev", "ppp0"])
actual = subprocess.check_output(["dig", "+short", "+time=2", "+tries=1", "@" + dns[0],
                                  "aftr.fortest6.com", "AAAA"], text=True).strip()
assert actual == "2040::2", actual
print(json.dumps({"address": str(address), "prefix": str(prefix), "dns": dns, "slaac": slaac}))
