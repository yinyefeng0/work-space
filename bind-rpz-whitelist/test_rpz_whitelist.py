import contextlib
import io
import subprocess
import unittest
from unittest import mock

import rpz_whitelist as rpz


ZONE = b'''$TTL 60
$ORIGIN rpz.local.
@ IN SOA localhost. hostmaster.localhost. (
    2026110901 ; serial: preserve this comment
    1h 15m 30d 2h
)
  IN NS localhost.
fortest.com IN CNAME .
*.fortest.com IN CNAME .
; manual whitelist must be preserved
32.9.1.168.192.rpz-client-ip IN CNAME rpz-passthru.
'''


class ZoneTests(unittest.TestCase):
    def test_ipv4_host(self):
        self.assertEqual(rpz.rpz_owner(rpz.network("192.168.1.101")),
                         "32.101.1.168.192.rpz-client-ip")

    def test_ipv6_host_uses_words(self):
        self.assertEqual(rpz.rpz_owner(rpz.network("2001:db8:1234:5678::101")),
                         "128.101.0.0.0.5678.1234.db8.2001.rpz-client-ip")

    def test_networks(self):
        self.assertEqual(rpz.rpz_owner(rpz.network("2001:db8:1234:5678::/64")),
                         "64.0.0.0.0.5678.1234.db8.2001.rpz-client-ip")
        self.assertEqual(rpz.rpz_owner(rpz.network("192.168.1.0/24")),
                         "24.0.1.168.192.rpz-client-ip")

    def test_invalid_addresses(self):
        for value in ["192.168.1.999", "bad", "192.168.1.3/24", "fe80::1%eth0", "::/0"]:
            # BIND allows only prefix lengths 1..32/128.
            with self.subTest(value=value), self.assertRaises(ValueError):
                rpz.network(value)

    def test_add_both_and_preserve_original(self):
        values = [rpz.network("192.168.1.101"), rpz.network("2001:db8::101")]
        changed, entries = rpz.edit_zone(ZONE, "add", values)
        self.assertEqual(entries, set(values))
        self.assertTrue(changed.startswith(rpz.BEGIN.encode()))
        found, body = rpz.split_managed(changed.decode())
        self.assertEqual(found, set(values))
        self.assertEqual(body.encode(), ZONE.replace(b"2026110901", b"2026110902"))

    def test_add_idempotent_remove_clear_and_manual_preservation(self):
        v4, v6 = rpz.network("192.168.1.101"), rpz.network("2001:db8::101")
        added, _ = rpz.edit_zone(ZONE, "add", [v4, v6])
        self.assertEqual(rpz.edit_zone(added, "add", [v4])[0], added)
        self.assertEqual(rpz.edit_zone(added, "remove", [rpz.network("192.0.2.1")])[0], added)
        removed, entries = rpz.edit_zone(added, "remove", [v4])
        self.assertEqual(entries, {v6})
        cleared, entries = rpz.edit_zone(removed, "clear", [])
        self.assertEqual(entries, set())
        self.assertEqual(cleared, ZONE.replace(b"2026110901", b"2026110904"))
        self.assertEqual(rpz.edit_zone(cleared, "clear", [])[0], cleared)

    def test_ipv6_canonical_deduplication(self):
        added, _ = rpz.edit_zone(ZONE, "add", [rpz.network("2001:db8::1")])
        self.assertEqual(rpz.edit_zone(added, "add", [rpz.network("2001:0db8:0:0:0:0:0:1")])[0], added)

    def test_serial_wrap_comments_and_other_soa_words(self):
        text = ZONE.decode().replace("2026110901", "4294967295")
        text += 'soa IN A 192.0.2.1\nalias IN CNAME soa\ntxt IN TXT "SOA ; 123"\n'
        bumped = rpz.bump_serial(text)
        self.assertEqual(bumped, text.replace("4294967295", "0"))

    def test_single_line_soa_and_crlf(self):
        text = '@ 60 IN SOA ns. host. 123 60 60 60 60\r\n@ IN NS ns.\r\n'
        changed, _ = rpz.edit_zone(text.encode(), "add", [rpz.network("::1")])
        self.assertEqual(changed.count(b"\n"), changed.count(b"\r\n"))
        self.assertIn(b"host. 124 60", changed)

    def test_tampered_block_and_missing_soa_fail(self):
        changed, _ = rpz.edit_zone(ZONE, "add", [rpz.network("192.0.2.1")])
        for data in [changed.replace(b"32.1.2.0.192", b"32.2.2.0.192"),
                     b"; moved\n" + changed,
                     b"$TTL 60\n@ IN NS localhost.\n"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                rpz.edit_zone(data, "add", [rpz.network("192.0.2.2")])


class CommandTests(unittest.TestCase):
    def run_main(self, args, responses):
        with mock.patch.object(rpz, "docker_exec", side_effect=responses) as execute:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = rpz.main(args)
        return status, execute

    def test_noop_and_list_never_restart(self):
        for args in [["list"], ["clear"], ["remove", "192.0.2.1"]]:
            status, execute = self.run_main(args, [ZONE])
            self.assertEqual(status, 0)
            self.assertEqual(execute.call_count, 1)

    def test_update_uses_digest_and_stdin(self):
        status, execute = self.run_main(["add", "192.0.2.1", "2001:db8::1"], [ZONE, b"ok"])
        self.assertEqual(status, 0)
        arguments, payload = execute.call_args[0]
        self.assertEqual(arguments[:2], ["sh", "-c"])
        self.assertIn('timeout -k 5 60 sh -lc "$restart_command" 9>&-', arguments[2])
        self.assertEqual(arguments[-2], rpz.hashlib.sha256(ZONE).hexdigest())
        self.assertEqual(arguments[-1], "auto")
        self.assertIn(b"128.1.0.0.0.0.0.db8.2001.rpz-client-ip", payload)

    def test_custom_restart_command_passed_as_data(self):
        command = "service bind9 restart"
        status, execute = self.run_main(
            ["add", "31.0.0.45", "2022:0000:0000:1::/64", "--restart-command", command],
            [ZONE, b"ok"])
        self.assertEqual(status, 0)
        arguments, payload = execute.call_args[0]
        self.assertEqual(arguments[-1], command)
        self.assertIn(b"64.0.0.0.0.1.0.0.2022.rpz-client-ip", payload)

    def test_remove_and_clear_accept_restart_option(self):
        added, _ = rpz.edit_zone(ZONE, "add", [rpz.network("192.0.2.1")])
        for args in [["remove", "192.0.2.1"], ["clear"]]:
            status, execute = self.run_main(args + ["--restart-command", "service named restart"],
                                            [added, b"ok"])
            self.assertEqual(status, 0)
            self.assertEqual(execute.call_args[0][0][-1], "service named restart")

    def test_invalid_address_rejected_before_docker(self):
        status, execute = self.run_main(["add", "bad"], [])
        self.assertEqual(status, 1)
        execute.assert_not_called()

    def test_docker_failure_reported(self):
        status, _ = self.run_main(["add", "192.0.2.1"], [ZONE, RuntimeError("restart failed")])
        self.assertEqual(status, 1)

    def test_docker_exec_user_root_and_raw_stdin(self):
        result = subprocess.CompletedProcess([], 0, b"ok", b"")
        with mock.patch.object(rpz.subprocess, "run", return_value=result) as run:
            self.assertEqual(rpz.docker_exec(["cat", rpz.RPZ_FILE], b"payload"), b"ok")
        self.assertEqual(run.call_args[0][0][:6], ["docker", "exec", "-i", "--user", "0", "ubuntu22"])
        self.assertEqual(run.call_args[1]["input"], b"payload")
        self.assertIsNone(run.call_args[1]["stdout"])
        self.assertIsNone(run.call_args[1]["stderr"])
        self.assertEqual(run.call_args[1]["timeout"], 240)

    def test_read_is_captured_and_bounded(self):
        result = subprocess.CompletedProcess([], 0, ZONE, b"")
        with mock.patch.object(rpz.subprocess, "run", return_value=result) as run:
            self.assertEqual(rpz.docker_exec(["cat", rpz.RPZ_FILE]), ZONE)
        self.assertEqual(run.call_args[1]["stdout"], subprocess.PIPE)
        self.assertEqual(run.call_args[1]["timeout"], 20)

    def test_read_timeout_is_reported(self):
        with mock.patch.object(rpz.subprocess, "run", side_effect=subprocess.TimeoutExpired([], 20)):
            with self.assertRaisesRegex(RuntimeError, "20"):
                rpz.docker_exec(["cat", rpz.RPZ_FILE])

    def test_update_timeout_does_not_claim_rollback(self):
        with mock.patch.object(rpz.subprocess, "run", side_effect=subprocess.TimeoutExpired([], 240)):
            with self.assertRaisesRegex(RuntimeError, "不保证"):
                rpz.docker_exec(["sh", "-c", rpz.INSTALL_SCRIPT], b"payload")

    def test_streamed_failure_reports_live_output(self):
        result = subprocess.CompletedProcess([], 1, None, None)
        with mock.patch.object(rpz.subprocess, "run", return_value=result):
            with self.assertRaisesRegex(RuntimeError, "上方实时输出"):
                rpz.docker_exec(["sh", "-c", rpz.INSTALL_SCRIPT], b"payload")

    def test_clear_announces_start_before_docker_returns(self):
        output = io.StringIO()
        def read(*args):
            self.assertIn("[1/5]", output.getvalue())
            return ZONE
        with mock.patch.object(rpz, "docker_exec", side_effect=read):
            with contextlib.redirect_stdout(output):
                self.assertEqual(rpz.main(["clear"]), 0)
        self.assertIn("已为空", output.getvalue())
        self.assertIn("手工配置", output.getvalue())


if __name__ == "__main__":
    unittest.main()
