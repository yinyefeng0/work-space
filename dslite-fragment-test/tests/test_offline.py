"""Local checks only: PCAPs, real checksum checks and loopback UDP; no DUT traffic."""
import contextlib
import io
import json
import socket
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import dslite_test as lab
from scapy.all import Ether, IP, IPv6, IPv6ExtHdrFragment, UDP, rdpcap, wrpcap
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


if __name__ == "__main__":
    unittest.main()
