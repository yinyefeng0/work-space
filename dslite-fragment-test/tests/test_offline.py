"""Local checks only: PCAPs, real checksum checks and loopback UDP; no DUT traffic."""
import contextlib
import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dslite_test as lab
from scapy.all import Dot1Q, Ether, IP, IPv6, IPv6ExtHdrFragment, PPP, PPPoE, UDP, rdpcap, wrpcap
from scapy.layers.inet import in4_chksum
from scapy.utils import checksum


class FragmentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def generate(self, name, argv):
        prefix = self.root / name
        with contextlib.redirect_stdout(io.StringIO()):
            result = lab.main(argv + ["--output", str(prefix)])
        self.assertEqual(result, 0)
        return (list(rdpcap(str(prefix) + ".pcap")),
                json.loads(Path(str(prefix) + ".json").read_text(encoding="utf-8")))

    def inner(self, size=3000):
        return lab.make_ipv4("192.168.1.100", "198.51.100.10", 40000,
                             50000, size, "0123456789abcdef", 1234)

    def verify_udp(self, inner, data):
        # The pseudoheader uses the complete UDP length, not first-fragment length.
        full = inner.copy()
        full.len = (full.ihl or 5) * 4 + len(data)
        self.assertEqual(in4_chksum(17, full, data), 0)

    def test_ipv4_reverse_offsets_checksums_and_payload(self):
        frames, meta = self.generate("v4", ["send4", "--src", "192.168.1.100",
                                           "--dst", "198.51.100.10", "--case", "reverse"])
        self.assertEqual([p[IP].frag for p in frames], [300, 150, 0])
        self.assertEqual([bool(p[IP].flags.MF) for p in frames], [False, True, True])
        for frame in frames:
            self.assertEqual(checksum(bytes(frame[IP])[:20]), 0)
        pieces = sorted(frames, key=lambda p: p[IP].frag)
        udp = b"".join(bytes(p[IP].payload) for p in pieces)
        self.verify_udp(pieces[0][IP], udp)
        self.assertEqual(len(udp[8:]), 3000)
        self.assertEqual(lab.sha256(udp[8:]), meta["expected_sha256"])
        self.assertEqual(meta["execution"], "offline")

    def test_missing_has_real_hole(self):
        frames, meta = self.generate("missing", ["send4", "--src", "192.168.1.100",
                                                "--dst", "198.51.100.10", "--case", "missing"])
        self.assertEqual([p[IP].frag for p in frames], [0, 300])
        self.assertFalse(meta["expect_delivery"])

    def test_first_fragment_late_schedule(self):
        frames, meta = self.generate("late", ["send4", "--src", "192.168.1.100",
                                             "--dst", "198.51.100.10", "--case", "first-last",
                                             "--delay-last", "2"])
        self.assertEqual([p[IP].frag for p in frames], [150, 300, 0])
        self.assertEqual(meta["scheduled_seconds"], [0, 0.05, 2.1])
        self.assertAlmostEqual(float(frames[-1].time - frames[0].time), 2.1, places=5)

    def test_ipv4_whole_mtu_boundary_df(self):
        for size in (1432, 1433, 1472):
            frames, meta = self.generate("mtu" + str(size), ["send4", "--src", "192.168.1.100",
                "--dst", "198.51.100.10", "--whole", "--df", "--payload-size", str(size)])
            self.assertEqual(len(frames), 1)
            self.assertEqual(frames[0][IP].len, size + 28)
            self.assertTrue(frames[0][IP].flags.DF)
            self.assertFalse(frames[0][IP].flags.MF)

    def test_ipv6_reassembly_preserves_complete_inner(self):
        inner = self.inner(1200)
        template = self.root / "template.pcap"
        wrpcap(str(template), [Ether(src="02:00:00:00:00:01", dst="02:00:00:00:00:02") /
                              IPv6(src="2001:db8::1", dst="2001:db8::2") / inner])
        frames, meta = self.generate("v6", ["send6", "--template-pcap", str(template),
                                            "--fragment-size", "400", "--case", "reverse"])
        self.assertEqual(len(frames), 4)
        self.assertTrue(all(len(bytes(p[IPv6])) <= 400 for p in frames))
        offsets = [p[IPv6ExtHdrFragment].offset for p in frames]
        self.assertEqual(offsets, sorted(offsets, reverse=True))
        ordered = sorted(frames, key=lambda p: p[IPv6ExtHdrFragment].offset)
        cursor = 0
        pieces = []
        for frame in ordered:
            hdr = frame[IPv6ExtHdrFragment]
            self.assertEqual(hdr.offset * 8, cursor)
            block = bytes(hdr.payload)
            cursor += len(block)
            pieces.append(block)
        rebuilt = b"".join(pieces)
        self.assertEqual(rebuilt, bytes(inner))
        self.assertEqual(IP(rebuilt).frag, 0)
        self.verify_udp(IP(rebuilt), bytes(IP(rebuilt)[UDP]))
        self.assertEqual(lab.sha256(bytes(inner[UDP].payload)), meta["expected_sha256"])

    def test_reject_fragmented_template(self):
        path = self.root / "bad.pcap"
        pkt = IPv6(src="2001:db8::1", dst="2001:db8::2") / IPv6ExtHdrFragment() / self.inner()
        wrpcap(str(path), [pkt])
        with self.assertRaises(ValueError):
            lab.read_template(path, 0)

    def test_pppoe_template_and_ppp_replay_bytes(self):
        inner = lab.make_ipv4("30.0.0.100", "192.168.1.2", 50000, 40000,
                             1200, "ppp-template", 0x1234)
        template = self.root / "pppoe.pcap"
        wrpcap(str(template), [Ether(src="02:00:00:00:00:01", dst="02:00:00:00:00:02") /
            Dot1Q(vlan=7) / PPPoE(sessionid=123) / PPP(proto=0x57) /
            IPv6(src="2040::2", dst="2022::2:e9b4:957f:8d21:57e4") / inner])
        frames, meta = self.generate("ppp", ["send6", "--template-pcap", str(template),
            "--fragment-size", "400", "--case", "reverse"])
        args = ["replay6", "--manifest", str(self.root / "ppp.json"), "--iface", "ppp0"]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(lab.main(args), 0)  # offline also works on Windows

        def sysfs_read(path, *unused, **kwargs):
            return "512\n" if path.name == "type" else "1492\n"

        real_read = Path.read_text

        def read_text(path, *a, **kw):
            return sysfs_read(path) if path.as_posix().startswith("/sys/class/net") else real_read(path, *a, **kw)

        with mock.patch.object(lab.sys, "platform", "linux"), \
             mock.patch.object(lab.Path, "read_text", autospec=True, side_effect=read_text), \
             mock.patch.object(lab.socket, "socket") as factory, \
             mock.patch.object(lab.time, "sleep"):
            sock = factory.return_value.__enter__.return_value
            sock.send.side_effect = len
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(lab.main(args + ["--send"]), 0)
            sock.bind.assert_called_once_with(("ppp0", 0x86DD))
            factory.assert_called_once_with(getattr(lab.socket, "AF_PACKET", 17),
                                           socket.SOCK_DGRAM, socket.htons(0x86DD))
            emitted = [call[0][0] for call in sock.send.call_args_list]
        self.assertEqual(emitted, [bytes(frame[IPv6]) for frame in frames])
        self.assertTrue(all(data[0] >> 4 == 6 for data in emitted))
        journals = list(self.root.glob("ppp-replay-*.json"))
        self.assertEqual(len(journals), 1)
        journal = json.loads(journals[0].read_text(encoding="utf-8"))
        self.assertEqual(journal["transport"], "ppp-ipv6-cooked")
        self.assertEqual(journal["frames_sent"], 4)
        self.assertEqual(journal["execution"], "sent")

    def test_ppp_interface_and_mtu_guards(self):
        packets = lab.make_ipv6_fragments(IPv6(src="2040::2", dst="2022::2") / self.inner(), 400, 123)
        with mock.patch.object(lab.sys, "platform", "win32"), self.assertRaises(ValueError):
            lab.validate_ppp_interface("ppp0", packets)
        with mock.patch.object(lab.sys, "platform", "linux"):
            with mock.patch.object(lab.Path, "read_text", return_value="1"), self.assertRaises(ValueError):
                lab.validate_ppp_interface("eth0", packets)
            with mock.patch.object(lab.Path, "read_text", side_effect=["512", "200"]), self.assertRaises(ValueError):
                lab.validate_ppp_interface("ppp0", packets)

    def test_duplicate_and_two_fragment_missing_guard(self):
        self.assertEqual(lab.ordered_indices(3, "duplicate"), [0, 0, 1, 2])
        with self.assertRaises(ValueError):
            lab.ordered_indices(2, "missing")

    def test_replay_integrity_and_no_send(self):
        _, meta = self.generate("replay", ["send4", "--src", "192.168.1.100",
                                           "--dst", "198.51.100.10"])
        args = ["replay", "--manifest", str(self.root / "replay.json"),
                "--iface", "unused-offline", "--dst-mac", "02:00:00:00:00:03"]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(lab.main(args), 0)
        with (self.root / "replay.pcap").open("ab") as output:
            output.write(b"changed")
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            lab.main(args)

    def test_invalid_df_and_nonfinite_delay(self):
        base = ["send4", "--src", "192.168.1.100", "--dst", "198.51.100.10"]
        for extra in (["--df"], ["--interval", "nan"], ["--delay-last", "inf"]):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                lab.main(base + extra)

    def test_receiver_loopback_match_mismatch_and_large_reply(self):
        # Uses only 127.0.0.1 UDP; no raw socket or external traffic.
        data = b"actual-loopback-check"
        for matches, reply_size in ((True, 1200), (False, 1200), (True, 1472)):
            manifest = self.root / "expected.json"
            manifest.write_text(json.dumps({"expected_payload_length": len(data),
                "expected_sha256": lab.sha256(data if matches else b"different")}), encoding="utf-8")
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
                probe.bind(("127.0.0.1", 0))
                listen_port = probe.getsockname()[1]
            log = self.root / ("recv-" + str(matches) + "-" + str(reply_size) + ".jsonl")
            proc = subprocess.Popen([sys.executable, str(Path(lab.__file__)), "receive",
                "--bind", "127.0.0.1", "--port", str(listen_port), "--count", "1",
                "--timeout", "5", "--expect", str(manifest), "--log", str(log),
                "--echo", "--reply-size", str(reply_size)], stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, universal_newlines=True)
            try:
                self.assertIn("Listening:", proc.stdout.readline())
                with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
                    sender.settimeout(5)
                    sender.sendto(data, ("127.0.0.1", listen_port))
                    reply, _ = sender.recvfrom(65535)
                    self.assertEqual(len(reply), reply_size)
                stdout, stderr = proc.communicate(timeout=10)
                self.assertEqual(proc.returncode, 0 if matches else 1, stderr + stdout)
                record = json.loads(log.read_text(encoding="utf-8"))
                self.assertEqual(record["matches_expected"], matches)
                self.assertEqual(record["reply_length"], reply_size)
                self.assertEqual(record["reply_bytes_sent"], reply_size)
                self.assertEqual(record["reply_sha256"], lab.sha256(reply))
            finally:
                if proc.poll() is None:
                    proc.kill()
                    proc.communicate()

    def test_receiver_idle_deadline_spans_poll_intervals(self):
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.bind(("127.0.0.1", 0))
            listen_port = probe.getsockname()[1]
        proc = subprocess.Popen([sys.executable, str(Path(lab.__file__)), "receive",
            "--bind", "127.0.0.1", "--port", str(listen_port), "--timeout", "0.8",
            "--log", str(self.root / "idle.jsonl")], stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, universal_newlines=True)
        try:
            self.assertIn("Listening:", proc.stdout.readline())
            start = time.monotonic()
            stdout, stderr = proc.communicate(timeout=5)
            self.assertEqual(proc.returncode, 2, stderr)
            self.assertGreater(time.monotonic() - start, 0.55)
            self.assertEqual(stdout.count("Receive timeout."), 1)
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.communicate()

    def test_ctrl_c_stops_receiver_without_any_datagrams(self):
        # A separate hidden Windows console keeps CTRL_C_EVENT away from the test
        # runner and other user processes. On POSIX send SIGINT to the child only.
        helper = textwrap.dedent("""
            import ctypes
            import os
            import runpy
            import signal
            import sys
            import threading
            import time
            script, log = sys.argv[1:]
            sys.argv = [script, 'receive', '--bind', '127.0.0.1', '--port', 'PORT', '--log', log]
            def interrupt():
                # Wait for receive startup before interrupting the blocked socket.
                while not os.path.exists(log):
                    time.sleep(0.02)
                time.sleep(0.4)
                if os.name == 'nt':
                    if not ctypes.windll.kernel32.GenerateConsoleCtrlEvent(0, 0):
                        os._exit(99)
                else:
                    os.kill(os.getpid(), signal.SIGINT)
            threading.Thread(target=interrupt, daemon=True).start()
            runpy.run_path(script, run_name='__main__')
        """)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.bind(("127.0.0.1", 0))
            listen_port = probe.getsockname()[1]
        helper = helper.replace("'PORT'", repr(str(listen_port)))
        options = {}
        if os.name == "nt":
            startup = subprocess.STARTUPINFO()
            startup.dwFlags = subprocess.STARTF_USESHOWWINDOW
            startup.wShowWindow = 0  # SW_HIDE
            options.update(creationflags=subprocess.CREATE_NEW_CONSOLE, startupinfo=startup)
        proc = subprocess.Popen([sys.executable, "-c", helper, str(Path(lab.__file__)),
            str(self.root / "interrupt.jsonl")], stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, universal_newlines=True, **options)
        try:
            stdout, stderr = proc.communicate(timeout=10)
            self.assertIn("Listening:", stdout)
            self.assertEqual(proc.returncode, 130, stderr + stdout)
            self.assertIn("Stopped by keyboard interrupt.", stderr)
            # Prove the interrupted receiver released its UDP port.
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
                probe.bind(("127.0.0.1", listen_port))
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.communicate()


if __name__ == "__main__":
    unittest.main()
