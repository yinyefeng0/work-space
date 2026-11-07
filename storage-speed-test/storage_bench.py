#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sequential SMB/FTP transfer benchmark; Python 3.7+, standard library only."""

import argparse
import csv
import ftplib
import getpass
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
from datetime import datetime
from urllib.parse import unquote, urlsplit
import uuid

MIB = 1024 * 1024
FAT32_MAX = 4 * 1024 ** 3 - 1


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("必须大于 0")
    return number


def positive_size(value):
    number = float(value)
    if not (0 < number < float("inf")):
        raise argparse.ArgumentTypeError("必须是大于 0 的有限数字")
    return number


def parser():
    p = argparse.ArgumentParser(description="Samba / FTP 单文件、多文件读写测速（不格式化磁盘）")
    p.add_argument("--protocol", choices=["smb", "ftp"])
    p.add_argument("--target", help=r"SMB: \\192.168.1.1\usb 或挂载目录；FTP: ftp://192.168.1.1/usb")
    p.add_argument("--disk-format", choices=["ntfs", "exfat", "fat32"], default="ntfs",
                   help="实际磁盘格式的测试标签，不执行格式化（默认 ntfs）")
    p.add_argument("--size-mib", type=positive_size, default=400, help="测试大小，MiB（默认 400）")
    p.add_argument("--size-mode", choices=["total", "per-file"], default="total",
                   help="total=全部文件合计；per-file=每个文件（默认 total）")
    p.add_argument("--files", type=positive_int, default=1, help="文件数量，依次传输（默认 1）")
    p.add_argument("--mode", choices=["read", "write", "both"], default="both")
    p.add_argument("--rounds", type=positive_int, default=3, help="每个方向的测试次数（默认 3）")
    p.add_argument("--ftp-user", default="anonymous")
    p.add_argument("--password-env", default="FTP_PASSWORD", help="FTP 密码环境变量名，否则安全输入")
    p.add_argument("--timeout", type=positive_size, default=60, help="FTP socket 超时秒数（默认 60）")
    p.add_argument("--block-kib", type=positive_int, default=1024, help="传输块大小 KiB（默认 1024）")
    p.add_argument("--temp-dir", help="本地测试源文件临时目录所在位置，建议 SSD")
    p.add_argument("--output-dir", default="benchmark-results", help="CSV/JSON 保存目录")
    p.add_argument("--keep-files", action="store_true", help="保留远端本次生成的测试文件")
    p.add_argument("--verify", action="store_true", help="每次计时后额外读取并校验 SHA256，不计入速度")
    return p


def prompt_choice(label, choices, default):
    while True:
        value = input("{} [{}]（默认 {}）: ".format(label, "/".join(choices), default)).strip().lower()
        value = value or default
        if value in choices:
            return value
        print("请输入列出的选项。")


def prompt_number(label, default, converter):
    while True:
        try:
            return converter(input("{}（默认 {}）: ".format(label, default)).strip() or str(default))
        except (ValueError, argparse.ArgumentTypeError):
            print("请输入有效的正数。")


def wizard(args):
    print("Samba / FTP 测速配置；磁盘格式仅用于记录，不会格式化磁盘。")
    args.protocol = prompt_choice("协议", ["smb", "ftp"], "smb")
    args.target = input(r"目标（如 \\192.168.1.1\usb 或 ftp://192.168.1.1/usb）: ").strip()
    args.disk_format = prompt_choice("实际磁盘格式", ["ntfs", "exfat", "fat32"], "ntfs")
    args.size_mib = prompt_number("测试大小 MiB", 400, positive_size)
    args.size_mode = prompt_choice("大小含义：total=总大小，per-file=每个文件", ["total", "per-file"], "total")
    args.files = prompt_number("文件数量（1=单文件，大于1=多个文件）", 1, positive_int)
    args.mode = prompt_choice("方向：read=读，write=写，both=读写", ["read", "write", "both"], "both")
    args.rounds = prompt_number("每个方向的测试次数", 3, positive_int)
    if args.protocol == "ftp":
        args.ftp_user = input("FTP 用户名（默认 anonymous）: ").strip() or "anonymous"
    args.verify = prompt_choice("计时后额外校验文件内容", ["y", "n"], "n") == "y"
    args.keep_files = prompt_choice("保留远端测试文件", ["y", "n"], "n") == "y"
    return args


def file_sizes(args):
    size = int(args.size_mib * MIB)
    if args.size_mode == "per-file":
        sizes = [size] * args.files
    else:
        each, extra = divmod(size, args.files)
        sizes = [each + (1 if i < extra else 0) for i in range(args.files)]
    if min(sizes) < 1:
        raise ValueError("文件大小至少为 1 字节，请增大测试大小或减少文件数量。")
    if args.disk_format == "fat32" and max(sizes) > FAT32_MAX:
        raise ValueError("FAT32 单个文件不能超过 4 GiB - 1 字节，请减小文件或使用 total 模式分成多个文件。")
    return sizes


def generate_sources(directory, sizes, block_size, verify):
    sources = []
    for index, size in enumerate(sizes, 1):
        name = "test_{:05d}.bin".format(index)
        path = Path(directory) / name
        digest = hashlib.sha256() if verify else None
        remaining = size
        with path.open("xb") as stream:
            while remaining:
                data = os.urandom(min(block_size, remaining))
                stream.write(data)
                if digest is not None:
                    digest.update(data)
                remaining -= len(data)
        sources.append({"name": name, "path": path, "size": size,
                        "sha256": digest.hexdigest() if digest is not None else None})
    return sources


class SMBBackend:
    def __init__(self, args, run_id):
        self.root = Path(args.target)
        self.directory = self.root / run_id
        self.block_size = args.block_kib * 1024
        self.created = False

    def connect(self):
        if not self.root.is_dir():
            raise ValueError("SMB 目标目录不存在或无法访问；请先登录共享/挂载磁盘。")
        self.directory.mkdir()  # Exclusive, unique run directory; never reuse user directories.
        self.created = True

    def upload(self, source):
        path = self.directory / source["name"]
        with source["path"].open("rb") as src, path.open("wb") as dst:
            shutil.copyfileobj(src, dst, self.block_size)
            dst.flush()
            os.fsync(dst.fileno())
        if path.stat().st_size != source["size"]:
            raise IOError("写入文件大小不匹配: " + source["name"])

    def read(self, source, verify=False):
        count = 0
        digest = hashlib.sha256() if verify else None
        with (self.directory / source["name"]).open("rb") as stream:
            while True:
                data = stream.read(self.block_size)
                if not data:
                    break
                count += len(data)
                if digest is not None:
                    digest.update(data)
        check_read(source, count, digest)

    def cleanup(self, sources):
        errors = []
        if self.created:
            for source in sources:
                try:
                    (self.directory / source["name"]).unlink()
                except FileNotFoundError:
                    pass
                except OSError as exc:
                    errors.append(str(exc))
            try:
                self.directory.rmdir()  # No recursive removal.
            except OSError as exc:
                errors.append(str(exc))
        return errors

    def close(self):
        pass


class FTPBackend:
    def __init__(self, args, run_id, password):
        self.url = urlsplit(args.target)
        if self.url.scheme.lower() != "ftp" or not self.url.hostname:
            raise ValueError("FTP 目标格式应为 ftp://主机[:端口]/目录")
        if self.url.username is not None or self.url.password is not None:
            raise ValueError("请勿在 URL 中填写账号密码；使用 --ftp-user 和环境变量/密码提示。")
        if self.url.query or self.url.fragment:
            raise ValueError("FTP URL 不支持 query 或 fragment，请对路径特殊字符进行 URL 编码。")
        self.ftp = ftplib.FTP(timeout=args.timeout)
        self.user = args.ftp_user
        self.password = password
        self.block_size = args.block_kib * 1024
        self.run_id = run_id
        self.created = False
        self.attempted_names = set()

    def connect(self):
        self.ftp.connect(self.url.hostname, self.url.port or 21)
        self.ftp.login(self.user, self.password)
        self.password = None
        self.ftp.set_pasv(True)
        base = unquote(self.url.path) or "/"
        if any(c in base for c in "\r\n\x00"):
            raise ValueError("FTP 路径含非法控制字符。")
        self.ftp.cwd(base)
        self.ftp.mkd(self.run_id)
        self.created = True
        self.ftp.cwd(self.run_id)

    def upload(self, source):
        self.attempted_names.add(source["name"])
        with source["path"].open("rb") as stream:
            self.ftp.storbinary("STOR " + source["name"], stream, blocksize=self.block_size)
        try:
            size = self.ftp.size(source["name"])
        except ftplib.error_perm as exc:
            if not str(exc).startswith(("500", "502", "504")):
                raise
            size = None  # SIZE is optional on older FTP servers.
        if size is not None and size != source["size"]:
            raise IOError("写入文件大小不匹配: " + source["name"])

    def read(self, source, verify=False):
        state = [0]
        digest = hashlib.sha256() if verify else None

        def receive(data):
            state[0] += len(data)
            if digest is not None:
                digest.update(data)

        self.ftp.retrbinary("RETR " + source["name"], receive, blocksize=self.block_size)
        check_read(source, state[0], digest)

    def cleanup(self, sources):
        errors = []
        if self.created:
            try:
                # Reconnect: an interrupted transfer may leave the control channel unsynchronized.
                self.ftp.close()
                self.ftp.connect(self.url.hostname, self.url.port or 21)
                self.ftp.login(self.user, self.cleanup_password)
                self.ftp.cwd(unquote(self.url.path) or "/")
                self.ftp.cwd(self.run_id)
                for name in sorted(self.attempted_names):
                    try:
                        self.ftp.delete(name)
                    except ftplib.error_perm as exc:
                        if not str(exc).startswith("550"):
                            raise
                        # A failed upload may not have created the file. If deletion
                        # was denied instead, rmd below fails and reports a warning.
                self.ftp.cwd("..")
                self.ftp.rmd(self.run_id)
            except (OSError, ftplib.Error) as exc:
                errors.append(str(exc))
        return errors

    def close(self):
        self.ftp.close()


def check_read(source, count, digest):
    if count != source["size"]:
        raise IOError("读取文件大小不匹配: " + source["name"])
    if digest is not None and digest.hexdigest() != source["sha256"]:
        raise IOError("SHA256 校验失败: " + source["name"])


def summarize(rows):
    result = {}
    for direction in ("write", "read"):
        selected = [row for row in rows if row["direction"] == direction]
        if selected:
            speeds = [row["mib_per_s"] for row in selected]
            result[direction] = {
                "completed_rounds": len(selected), "min_mib_per_s": min(speeds),
                "max_mib_per_s": max(speeds), "mean_mib_per_s": sum(speeds) / len(speeds),
                "overall_mib_per_s": sum(row["bytes"] for row in selected) / MIB /
                                     sum(row["seconds"] for row in selected),
            }
    return result


def save_report(output, run_id, report):
    json_path = output / (run_id + ".json")
    csv_path = output / (run_id + ".csv")
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    columns = ["run_id", "protocol", "disk_format", "files", "size_mode", "configured_mib",
               "direction", "round", "bytes", "seconds", "mib_per_s", "mb_per_s", "verified"]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(report["results"])
    print("结果文件: {}\n          {}".format(csv_path.resolve(), json_path.resolve()))


def run(args):
    sizes = file_sizes(args)
    block_size = args.block_kib * 1024
    run_id = "storage_bench_{}_{}".format(datetime.now().strftime("%Y%m%d_%H%M%S"), uuid.uuid4().hex[:10])
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    report = {"run_id": run_id, "started_at": datetime.now().astimezone().isoformat(),
              "config": vars(args).copy(), "file_sizes_bytes": sizes,
              "status": "running", "results": [], "cleanup_warnings": []}
    backend = None
    sources = []
    code = 0
    try:
        if args.protocol == "ftp":
            # Validate URL before prompting, without storing the password in results.
            backend = FTPBackend(args, run_id, None)
            password = os.environ.get(args.password_env)
            if password is None:
                password = "anonymous@" if args.ftp_user == "anonymous" else getpass.getpass("FTP 密码: ")
            backend.password = password
            backend.cleanup_password = password
            password = None
        else:
            backend = SMBBackend(args, run_id)
        print("\n协议={} 格式标签={} 文件数={} 合计={:.2f} MiB 方向={} 次数={}".format(
            args.protocol.upper(), args.disk_format.upper(), len(sizes), sum(sizes) / MIB, args.mode, args.rounds))
        print("远端独立测试目录: {}".format(run_id))
        print("正在生成本地随机测试文件（不计入测速）...")
        with tempfile.TemporaryDirectory(prefix="storage_bench_", dir=args.temp_dir) as local_dir:
            sources = generate_sources(local_dir, sizes, block_size, args.verify)
            backend.connect()
            if args.mode == "read":
                print("读测试：先上传测试数据（准备过程不计入测速）...")
                for source in sources:
                    backend.upload(source)
            directions = ["write", "read"] if args.mode == "both" else [args.mode]
            for round_number in range(1, args.rounds + 1):
                for direction in directions:
                    print("第 {}/{} 轮 {}，传输中...".format(round_number, args.rounds, direction), flush=True)
                    start = time.perf_counter()
                    for source in sources:
                        if direction == "write":
                            backend.upload(source)
                        else:
                            backend.read(source)
                    elapsed = time.perf_counter() - start
                    row = {"run_id": run_id, "protocol": args.protocol, "disk_format": args.disk_format,
                           "files": args.files, "size_mode": args.size_mode, "configured_mib": args.size_mib,
                           "direction": direction, "round": round_number, "bytes": sum(sizes),
                           "seconds": elapsed, "mib_per_s": sum(sizes) / MIB / elapsed,
                           "mb_per_s": sum(sizes) / 1000000 / elapsed, "verified": False}
                    report["results"].append(row)
                    print("  {:.2f} MiB/s | {:.2f} MB/s | {:.3f} 秒".format(
                        row["mib_per_s"], row["mb_per_s"], elapsed), flush=True)
                    if args.verify:
                        print("  正在额外读取校验 SHA256（不计入测速）...", flush=True)
                        for source in sources:
                            backend.read(source, verify=True)
                        row["verified"] = True
            report["status"] = "completed"
    except KeyboardInterrupt:
        code = 130
        report["status"] = "interrupted"
        report["error"] = "用户中断"
        print("\n测试已中断，将保存已完成的结果。", file=sys.stderr)
    except (OSError, ValueError, ftplib.Error, EOFError) as exc:
        code = 1
        report["status"] = "failed"
        report["error"] = str(exc)
        print("测试失败: {}".format(exc), file=sys.stderr)
    finally:
        if backend is not None:
            if args.keep_files and backend.created:
                print("已保留远端本次测试目录: {}".format(run_id))
            elif backend.created:
                print("正在清理本次生成的远端测试文件...", flush=True)
                report["cleanup_warnings"] = backend.cleanup(sources)
            backend.close()
        report["finished_at"] = datetime.now().astimezone().isoformat()
        report["summary"] = summarize(report["results"])
        for direction, summary in report["summary"].items():
            print("{}: 平均 {:.2f} / 最低 {:.2f} / 最高 {:.2f} MiB/s（完成 {} 次）".format(
                direction, summary["mean_mib_per_s"], summary["min_mib_per_s"],
                summary["max_mib_per_s"], summary["completed_rounds"]))
        for warning in report["cleanup_warnings"]:
            print("清理未完成，请检查 {}: {}".format(run_id, warning), file=sys.stderr)
        save_report(output, run_id, report)
    return code


def main(argv=None):
    p = parser()
    raw = sys.argv[1:] if argv is None else argv
    args = p.parse_args(raw)
    if not raw:
        args = wizard(args)
    if not args.protocol or not args.target:
        p.error("请同时提供 --protocol 和 --target，或不带参数进入交互配置。")
    if args.protocol == "smb" and "://" in args.target:
        p.error("SMB 请填写 UNC 路径或已挂载目录，不使用 smb:// URL。")
    if args.protocol == "ftp":
        try:
            url = urlsplit(args.target)
        except ValueError as exc:
            p.error(str(exc))
        if url.username is not None or url.password is not None:
            p.error("FTP URL 中不能包含账号密码。")
    try:
        return run(args)
    except (OSError, ValueError) as exc:
        print("配置或结果保存失败: {}".format(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
