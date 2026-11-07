"""Integration checks. FTP checks use a test-only pyftpdlib installation in deps/."""
import csv
import json
import logging
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parents[1] / "storage-speed-test" / "storage_bench.py"
sys.path.insert(0, str(HERE / "deps"))


class BenchTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="bench_validation_")
        self.root = Path(self.temp.name)
        self.remote = self.root / "remote"
        self.remote.mkdir()
        self.sentinel = self.remote / "existing-user-file.txt"
        self.sentinel.write_text("preserve me", encoding="utf-8")
        self.output = self.root / "reports"

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, protocol="smb", target=None, extra=(), password="test-secret"):
        target = target or str(self.remote)
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["BENCH_TEST_PASSWORD"] = password
        command = [sys.executable, str(SCRIPT), "--protocol", protocol, "--target", target,
                   "--size-mib", "0.0625", "--output-dir", str(self.output)] + list(extra)
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                universal_newlines=True, encoding="utf-8", env=env, timeout=45)
        reports = list(self.output.glob("*.json")) if self.output.exists() else []
        report = json.loads(reports[0].read_text(encoding="utf-8")) if reports else None
        return result, report

    def assert_clean(self):
        self.assertEqual(self.sentinel.read_text(encoding="utf-8"), "preserve me")
        self.assertEqual([p.name for p in self.remote.iterdir()], [self.sentinel.name])

    def test_smb_multi_both_rounds_verification_and_reports(self):
        result, report = self.invoke(extra=["--files", "3", "--rounds", "2", "--verify",
                                            "--disk-format", "exfat"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(report["status"], "completed")
        self.assertEqual(len(report["results"]), 4)
        self.assertEqual(sum(report["file_sizes_bytes"]), 65536)
        self.assertTrue(all(r["verified"] and r["bytes"] == 65536 and r["mib_per_s"] > 0
                            for r in report["results"]))
        self.assertEqual(report["summary"]["read"]["completed_rounds"], 2)
        with next(self.output.glob("*.csv")).open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0]["disk_format"], "exfat")
        self.assert_clean()

    def test_read_only_seeds_and_per_file_size(self):
        result, report = self.invoke(extra=["--files", "4", "--size-mode", "per-file",
                                            "--mode", "read", "--rounds", "2", "--verify"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(report["file_sizes_bytes"], [65536] * 4)
        self.assertEqual([r["direction"] for r in report["results"]], ["read", "read"])
        self.assertTrue(all(r["bytes"] == 262144 for r in report["results"]))
        self.assert_clean()

    def test_write_only_single_keep(self):
        result, report = self.invoke(extra=["--mode", "write", "--rounds", "1", "--keep-files"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([r["direction"] for r in report["results"]], ["write"])
        dataset = self.remote / report["run_id"]
        self.assertEqual((dataset / "test_00001.bin").stat().st_size, 65536)
        self.assertEqual(self.sentinel.read_text(encoding="utf-8"), "preserve me")

    def test_fat32_rejects_oversize_before_generating(self):
        result, report = self.invoke(extra=["--disk-format", "fat32", "--size-mib", "4096"])
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAT32", result.stderr)
        self.assertIsNone(report)
        self.assert_clean()

    def test_missing_target_preserves_failure_report(self):
        result, report = self.invoke(target=str(self.root / "missing"))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["results"], [])
        self.assert_clean()

    def test_invalid_rounds_rejected(self):
        result, report = self.invoke(extra=["--rounds", "0"])
        self.assertEqual(result.returncode, 2)
        self.assertIsNone(report)
        self.assert_clean()

    def test_password_in_url_rejected_without_report(self):
        result, report = self.invoke(protocol="ftp", target="ftp://admin:secret@127.0.0.1/usb")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("secret", result.stderr)
        self.assertIsNone(report)


class FTPTests(BenchTests):
    # Share fixture helpers; run only dedicated FTP checks below.
    def setUp(self):
        super().setUp()
        from pyftpdlib.authorizers import DummyAuthorizer
        from pyftpdlib.handlers import FTPHandler
        from pyftpdlib.servers import FTPServer
        logging.getLogger("pyftpdlib").setLevel(logging.CRITICAL)
        authorizer = DummyAuthorizer()
        authorizer.add_user("tester", "test-secret", str(self.remote), perm="elradfmwMT")

        class Handler(FTPHandler):
            pass

        Handler.authorizer = authorizer
        Handler.auth_failed_timeout = 0
        self.server = FTPServer(("127.0.0.1", 0), Handler)
        self.port = self.server.socket.getsockname()[1]
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       kwargs={"timeout": 0.05, "blocking": True,
                                               "handle_exit": False})
        self.thread.daemon = True
        self.thread.start()

    def tearDown(self):
        self.server.close_all()
        self.thread.join(timeout=3)
        super().tearDown()

    def ftp_invoke(self, extra=(), password="test-secret"):
        return self.invoke(protocol="ftp", target="ftp://127.0.0.1:{}/".format(self.port),
                           extra=["--ftp-user", "tester", "--password-env", "BENCH_TEST_PASSWORD"] + list(extra),
                           password=password)

    def test_ftp_multi_both(self):
        result, report = self.ftp_invoke(["--files", "3", "--rounds", "2", "--verify"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(report["status"], "completed")
        self.assertEqual(len(report["results"]), 4)
        self.assertTrue(all(r["verified"] for r in report["results"]))
        self.assertEqual(report["cleanup_warnings"], [])
        self.assertNotIn("test-secret", json.dumps(report))
        self.assert_clean()

    def test_ftp_read_only(self):
        result, report = self.ftp_invoke(["--mode", "read", "--rounds", "2", "--verify"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([r["direction"] for r in report["results"]], ["read", "read"])
        self.assert_clean()

    def test_ftp_auth_failure(self):
        result, report = self.ftp_invoke(password="wrong-password")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(report["status"], "failed")
        self.assertNotIn("wrong-password", json.dumps(report))
        self.assert_clean()


if __name__ == "__main__":
    # Avoid rerunning inherited SMB methods on the FTP fixture.
    suite = unittest.TestSuite()
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(BenchTests))
    suite.addTests(FTPTests(name) for name in ("test_ftp_multi_both", "test_ftp_read_only", "test_ftp_auth_failure"))
    outcome = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if outcome.wasSuccessful() else 1)
