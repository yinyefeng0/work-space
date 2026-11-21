from contextlib import redirect_stdout
from io import BytesIO, StringIO
import struct
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import ipv6_clients as clients
import dhcpv6_models


class ClientInventoryTest(unittest.TestCase):
    def test_ppp_uses_negotiated_ip_and_current_session_dns(self):
        boot = "boot"
        stat = "ppp)" + " ".join(["", "S", *["0"] * 18, "100"])
        files = {
            "/proc/sys/kernel/random/boot_id": boot,
            "/run/ppp2.pid": "77\n",
            "/proc/77/comm": "pppd\n",
            "/proc/77/cmdline": "pppd\0pty\0pppoe -n -e 5:12:ff:00:cb:92:8b\0",
            "/proc/77/stat": stat,
            "/etc/ppp/options": "lcp-echo-interval 5\n",
            "/etc/ppp/pppoe-server-options": "plugin /usr/local/lib/pppd/ppp-dns-ipcp.so\n",
        }
        link = {"link_type": "ppp", "flags": ["UP"], "addr_info": [
            {"family": "inet", "local": "31.0.0.20", "address": "31.0.0.34"},
        ]}
        rotation = {"launches": {"boot|77|100": {
            "client": "12:ff:00:cb:92:8b", "dns4": "30.0.0.20, 30.0.0.40",
        }}}
        with patch.object(clients, "read", side_effect=files.__getitem__), \
                patch.object(clients.os, "sysconf", return_value=100, create=True):
            ppp = clients.ppp_sessions({"ppp2": link}, rotation, 20)["ppp2"]
        self.assertEqual((ppp["ipv4"], ppp["gateway"], ppp["dns"]),
                         ("31.0.0.34", "31.0.0.20", "30.0.0.20, 30.0.0.40"))

    def test_dibbler_filters_old_interface_and_normalizes_prefix(self):
        leases = ET.fromstring("""
        <AddrMgr><AddrClient><duid>00:03:00:01:12:ff:00:cb:92:8b</duid>
          <AddrPD iface="171" ifacename="ppp2" T1="15" T2="24">
            <AddrPrefix timestamp="50" pref="30" valid="40" length="56">2021:0:0:7300::</AddrPrefix>
          </AddrPD>
          <AddrPD iface="172" ifacename="ppp2" T1="15" T2="24" unicast="fe80::2">
            <AddrPrefix timestamp="50" pref="30" valid="40" length="56">2021:0:0:5200::1234</AddrPrefix>
          </AddrPD>
        </AddrClient></AddrMgr>""")
        policy = ET.fromstring("""
        <SrvCfgMgr><SrvCfgIface name="ppp2" ifindex="172">
          <extraOption type="64">aftr.fortest6.com</extraOption>
        </SrvCfgIface></SrvCfgMgr>""")
        with patch.object(clients, "xml_snapshot", side_effect=[leases, policy]):
            records, settings = clients.dibbler_data(
                {"ppp2": {"ifindex": 172}}, {"ppp2": {"mac": "12:ff:00:cb:92:8b", "peer6": "fe80::2"}},
                {}, 60, True)
        items = records["12:ff:00:cb:92:8b"]
        self.assertEqual(len(items), 1)
        self.assertTrue(items[0]["address"].startswith("2021:0:0:5200::/56"))
        self.assertEqual(items[0]["remaining"], 30)
        self.assertEqual(settings["ppp2"]["64"], "aftr.fortest6.com")

    def test_table_hides_wan_lease_while_same_mac_has_active_pppoe(self):
        mac = "12:ff:00:cb:92:8b"
        unknown_mac = "02:00:00:00:00:01"
        grouped = {mac: [("ppp2", {"session": "1234", "ipv4": None, "age": 90061,
                                   "address6": "2020::100/128", "prefix6": "2021::/56"})]}
        dibbler = {mac: [{"iface": "wan", "label": "IA_NA", "address": "2010::104", "remaining": 60}]}
        leases = {mac: [("30.0.0.104", "*", 0, None)],
                  unknown_mac: [("30.0.0.105", "*", 0, None)]}
        rows = clients.client_rows([mac, unknown_mac], grouped, dibbler, leases,
                                   {mac: "Lab Router"}, {mac: "DHCP Router"})
        self.assertEqual(rows, [
            ("ppp2", "Lab Router", mac, "1234", None, "2020::100/128", "2021::/56", "pppoe", "active", "1.01:01:01"),
            ("wan", None, unknown_mac, None, "30.0.0.105", "", "", "dhcp4", "lease", None),
        ])
        switched_back = clients.client_rows([mac], {}, dibbler, leases, {}, {mac: "DHCP Router"})
        self.assertEqual(switched_back, [
            ("wan", "DHCP Router", mac, None, "30.0.0.104", "2010::104", "", "dhcp4+6", "lease", None),
        ])
        stream = StringIO()
        with redirect_stdout(stream):
            clients.print_client_table(rows)
        header, divider, *entries = stream.getvalue().splitlines()
        self.assertEqual(header.split("|")[1].strip(), "model")
        self.assertEqual([row.split("|")[1].strip() for row in entries], ["Lab Router", "-"])
        self.assertIn("ip6-dp", header)
        self.assertIn("+", divider)
        self.assertTrue(all(len(line) == len(header) for line in entries))
        self.assertIn(" - ", entries[0])

    def test_model_source_depends_on_access_type(self):
        host_uniq = {"a": "host-uniq-a", "b": "ppp0", "c": "host-uniq-c", "d": "eth2"}
        vendor = {"a": "class-a", "b": "class-b"}
        leases = {"a": [("192.0.2.1", "VX231v", 0, None)],
                  "b": [("192.0.2.2", "*", 0, None)]}
        self.assertEqual(clients.resolve_models(host_uniq, vendor, leases),
                         ({"a": "host-uniq-a", "b": "ppp0", "c": "host-uniq-c", "d": "eth2"},
                          {"a": "VX231v", "b": "class-b"}))

    def test_extracts_dhcpv6_vendor_class_from_cooked_pcap(self):
        label = b"Sample IPv6 Device"
        data = struct.pack("!IH", 3561, len(label)) + label
        dhcpv6 = b"\x01\x12\x34\x56" + struct.pack("!HH", 16, len(data)) + data
        udp = struct.pack("!HHHH", 546, 547, 8 + len(dhcpv6), 0) + dhcpv6
        ipv6 = struct.pack("!IHBB", 0x60000000, len(udp), 17, 1) + bytes(32) + udp
        frame = struct.pack("!HHIHBB8s", 0x86DD, 0, 2, 1, 2, 6, bytes.fromhex("020000000123")) + ipv6
        pcap = struct.pack("<IHHiIII", 0xA1B2C3D4, 2, 4, 0, 0, 4096, 276)
        pcap += struct.pack("<IIII", 0, 0, len(frame), len(frame)) + frame
        packets = list(dhcpv6_models.captured_packets(BytesIO(pcap)))
        self.assertEqual([dhcpv6_models.read_frame(packet) for packet in packets],
                         [("dhcpv6", 2, "02:00:00:00:01:23", label.decode(), False)])
        self.assertIsNone(dhcpv6_models.read_frame(frame[:-1]))

    def test_pppoe_discovery_extracts_framed_model_and_skips_opaque_value(self):
        mac = bytes.fromhex("020000000123")
        marker = b"\xaa" * 4
        value = mac + marker + bytes.fromhex("00000002") + marker + b"VX231v  " + marker
        cooked = struct.pack("!HHIHBB8s", 0x8863, 0, 2, 1, 1, 6, mac)

        def discovery(code, tag_value):
            tag = struct.pack("!HH", 0x0103, len(tag_value)) + tag_value
            return cooked + struct.pack("!BBHH", 0x11, code, 0, len(tag)) + tag

        self.assertEqual(dhcpv6_models.read_frame(discovery(0x09, value)),
                         ("pppoe", 2, "02:00:00:00:01:23", "VX231v", True))
        self.assertEqual(dhcpv6_models.read_frame(discovery(0x19, value)),
                         ("pppoe", 2, "02:00:00:00:01:23", "VX231v", False))
        self.assertEqual(dhcpv6_models.read_frame(discovery(0x09, b"opaque identifier")),
                         ("pppoe", 2, "02:00:00:00:01:23", None, True))
        iface = mac + marker + bytes.fromhex("00000002") + marker + b"ppp0\0\0" + marker
        self.assertEqual(dhcpv6_models.read_frame(discovery(0x09, iface)),
                         ("pppoe", 2, "02:00:00:00:01:23", "ppp0", True))
        self.assertIsNone(dhcpv6_models.read_frame(discovery(0x09, value)[:-1]))


if __name__ == "__main__":
    unittest.main()
