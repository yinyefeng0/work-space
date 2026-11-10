import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

# Production requires Linux syslog; allow protocol tests on Windows too.
try:
    import syslog
except ImportError:
    sys.modules["syslog"] = mock.MagicMock()

import rpz_mac as rpz


class RpzTests(unittest.TestCase):
    def test_mac_normalization(self):
        self.assertEqual(rpz.mac_address("aa-bb-cc-dd-ee-ff"), "AA:BB:CC:DD:EE:FF")
        for value in ("", "AA:BB", "AA:BB:CC:DD:EE:GG", "AA:BB:CC:DD:EE:FF\nupdate delete x"):
            with self.assertRaises(ValueError):
                rpz.mac_address(value)

    def test_whitelist_file(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "macs"
            path.write_text("# comment\naa:bb:cc:dd:ee:ff # sample\n\n", encoding="utf-8")
            self.assertEqual(rpz.load_whitelist(str(path)), {"AA:BB:CC:DD:EE:FF"})

    def test_ipv4_reverse_and_no_ipv6_guess(self):
        owner, marker = rpz.names("10.67.15.10")
        self.assertEqual(owner, "32.10.15.67.10.rpz-client-ip.rpz-mac.local.")
        self.assertEqual(marker, "_session.10.67.15.10.rpz-mac.local.")
        with self.assertRaises(ValueError):
            rpz.names("2001:db8::1")

    def test_up_whitelisted_atomic_delete_and_add(self):
        payload = rpz.transaction("up", "10.67.15.10", "boot-123-ppp0", True)
        self.assertEqual(payload.count("send\n"), 1)
        self.assertIn("CNAME rpz-passthru.", payload)
        self.assertIn('TXT "boot-123-ppp0"', payload)
        self.assertLess(payload.index("update delete"), payload.index("update add"))

    def test_nonwhite_up_removes_reused_ip_bypass(self):
        payload = rpz.transaction("up", "10.67.15.10", "new-456-ppp1", False)
        self.assertIn("update delete 32.10.15.67.10.rpz-client-ip.rpz-mac.local. CNAME", payload)
        self.assertNotIn("rpz-passthru.", payload)
        self.assertIn('TXT "new-456-ppp1"', payload)

    def test_down_requires_exact_session_owner(self):
        payload = rpz.transaction("down", "10.67.15.10", "old-123-ppp0")
        self.assertIn('prereq yxrrset _session.10.67.15.10.rpz-mac.local. TXT "old-123-ppp0"', payload)
        self.assertNotIn("update add", payload)
        self.assertLess(payload.index("prereq"), payload.index("update delete"))

    def test_unsafe_token_and_bad_action_rejected(self):
        with self.assertRaises(ValueError):
            rpz.transaction("up", "10.0.0.1", 'x"\nsend')
        with self.assertRaises(ValueError):
            rpz.transaction("other", "10.0.0.1", "token")

    def test_session_uses_ppp_env_and_pid(self):
        env = {"PPP_REMOTE": "10.67.15.10", "PPP_IFACE": "ppp0", "PPPD_PID": "123"}
        with mock.patch.object(Path, "read_text", return_value="00000000-0000-0000-0000-000000000000\n"):
            ip, iface, token = rpz.session(env)
            self.assertEqual((ip, iface), ("10.67.15.10", "ppp0"))
            self.assertTrue(token.endswith("-123-ppp0"))
            with self.assertRaises(ValueError):
                rpz.session({"PPP_REMOTE": "10.67.15.10", "PPP_IFACE": "ppp0"})

    def test_unknown_mac_not_granted_bypass(self):
        with mock.patch.object(rpz, "session", return_value=("10.67.15.10", "ppp0", "token")), \
                mock.patch.object(rpz, "load_whitelist", return_value={"AA:BB:CC:DD:EE:FF"}), \
                mock.patch.object(rpz, "send_update", return_value=True) as send:
            rpz.apply_event("up", {})
            self.assertNotIn("rpz-passthru.", send.call_args[0][0])

    def test_mac_grants_bypass_and_down_does_not_read_whitelist(self):
        with mock.patch.object(rpz, "session", return_value=("10.67.15.10", "ppp0", "token")), \
                mock.patch.object(rpz, "load_whitelist", return_value={"AA:BB:CC:DD:EE:FF"}) as load, \
                mock.patch.object(rpz, "send_update", return_value=True) as send:
            rpz.apply_event("up", {"REMOTENUMBER": "aa:bb:cc:dd:ee:ff"})
            self.assertIn("rpz-passthru.", send.call_args[0][0])
            load.reset_mock()
            rpz.apply_event("down", {})
            load.assert_not_called()

    def test_late_down_prerequisite_failure_is_harmless(self):
        result = subprocess.CompletedProcess([], 1, "", "update failed: NXRRSET\n")
        with mock.patch.object(subprocess, "run", return_value=result):
            self.assertFalse(rpz.send_update("payload", "down"))
            with self.assertRaises(RuntimeError):
                rpz.send_update("payload", "up")

    def test_update_failure_not_reported_as_success_and_no_shell(self):
        result = subprocess.CompletedProcess([], 1, "", "update failed: REFUSED\n")
        with mock.patch.object(subprocess, "run", return_value=result) as run:
            with self.assertRaises(RuntimeError):
                rpz.send_update("payload", "up")
            self.assertEqual(run.call_args[1]["input"], "payload")
            self.assertNotIn("shell", run.call_args[1])


if __name__ == "__main__":
    unittest.main()
