import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import ipv6_clients as clients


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


if __name__ == "__main__":
    unittest.main()
