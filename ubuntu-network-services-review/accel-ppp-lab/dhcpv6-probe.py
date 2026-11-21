"""Minimal isolated DHCPv6 Solicit/Request probe; execute in the smoke client."""
import ipaddress
import json
import os
import socket
import struct
import subprocess


def option(code, data):
    return struct.pack('!HH', code, len(data)) + data


def parse(data):
    result = {}
    while len(data) >= 4:
        code, size = struct.unpack('!HH', data[:4])
        result.setdefault(code, []).append(data[4:4 + size])
        data = data[4 + size:]
    return result


idx = socket.if_nametoindex('ppp0')
sock = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BINDTODEVICE, b'ppp0\0')
sock.bind(('::', 546))
sock.settimeout(8)
txid = os.urandom(3)
clientid = option(1, b'\0\4' + os.urandom(16))
ia_na = option(3, struct.pack('!III', 1, 0, 0))
ia_pd = option(25, struct.pack('!III', 2, 0, 0))
oro = option(6, struct.pack('!HH', 23, 64))
sock.sendto(b'\1' + txid + clientid + ia_na + ia_pd + oro, ('ff02::1:2', 547, 0, idx))
advertise, _ = sock.recvfrom(8192)
assert advertise[0] == 2 and advertise[1:4] == txid, advertise.hex()
offer = parse(advertise[4:])
txid = os.urandom(3)
request = b'\3' + txid + clientid + option(2, offer[2][0]) + oro
request += option(3, offer[3][0]) + option(25, offer[25][0])
sock.sendto(request, ('ff02::1:2', 547, 0, idx))
reply, _ = sock.recvfrom(8192)
assert reply[0] == 7 and reply[1:4] == txid, reply.hex()
opts = parse(reply[4:])
addr = str(ipaddress.IPv6Address(parse(opts[3][0][12:])[5][0][:16]))
prefix_opt = parse(opts[25][0][12:])[26][0]
prefix = str(ipaddress.IPv6Address(prefix_opt[9:25])) + '/' + str(prefix_opt[8])
dns = [str(ipaddress.IPv6Address(opts[23][0][i:i + 16])) for i in range(0, len(opts[23][0]), 16)]
assert ipaddress.IPv6Address(addr) in ipaddress.IPv6Network('fd42:250:100::/48')
assert ipaddress.IPv6Network(prefix).prefixlen == 56
assert dns == ['fd42:250:53::1', 'fd42:250:54::1'], dns
subprocess.check_call(['ip', '-6', 'addr', 'add', addr + '/128', 'dev', 'ppp0'])
subprocess.check_call(['ip', '-6', 'route', 'add', 'fd42:250::/32', 'dev', 'ppp0'])
subprocess.check_call(['ping', '-6', '-c', '2', '-W', '2', dns[0]])
assert subprocess.check_output(['dig', '+short', '+time=2', '+tries=1', '@' + dns[0],
                                'probe.lab.test', 'AAAA'], text=True).strip() == 'fd42:250::1'
print(json.dumps({'IA_NA': addr, 'IA_PD': prefix, 'DNS': dns, 'AFTR_name_present': 64 in opts}))
