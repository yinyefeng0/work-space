
import dns.resolver
import ipaddress
import os
import tempfile

from pathlib import Path
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor, as_completed

# ================= 配置 =================

RESULT_FILE = "result.txt"

DNS_TYPES = ["A", "AAAA"]

WORKERS = 50

TIMEOUT = 3
LIFETIME = 10

# =========================================


def extract_hostname(domain):
    domain = domain.strip()

    if "://" not in domain:
        domain = "//" + domain

    try:
        return urlsplit(domain).hostname
    except ValueError:
        return None


def dns_lookup(domain):
    """重新查询 A 和 AAAA"""

    hostname = extract_hostname(domain)

    if not hostname:
        return "INVALID"

    try:
        ipaddress.ip_address(hostname)
        return hostname
    except ValueError:
        pass

    resolver = dns.resolver.Resolver()
    resolver.timeout = TIMEOUT

    results = []

    for record_type in DNS_TYPES:
        try:
            answers = resolver.resolve(
                hostname,
                record_type,
                lifetime=LIFETIME
            )

            for answer in answers:
                ip = answer.to_text()

                if ip not in results:
                    results.append(ip)

        except Exception:
            continue

    return ",".join(results) if results else "NO_RESULT"


def save_result(lines):
    """原子更新文件，避免中断造成文件损坏"""

    path = Path(RESULT_FILE)

    fd, temp_path = tempfile.mkstemp(
        dir=str(path.resolve().parent),
        suffix=".tmp"
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            for line in lines:
                f.write(line + "\n")

            f.flush()
            os.fsync(f.fileno())

        os.replace(temp_path, RESULT_FILE)

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise


def main():

    path = Path(RESULT_FILE)

    if not path.exists():
        print(f"文件不存在：{RESULT_FILE}")
        return

    # 保留原始行顺序
    lines = path.read_text(
        encoding="utf-8-sig"
    ).splitlines()

    # 找出 NO_RESULT 行
    retry_domains = {}

    for index, line in enumerate(lines):

        parts = line.split("\t", 1)

        if len(parts) != 2:
            continue

        domain, result = parts

        if result.strip() == "NO_RESULT":
            key = domain.strip().lower()

            if key:
                retry_domains.setdefault(key, {
                    "domain": domain.strip(),
                    "indexes": []
                })

                retry_domains[key]["indexes"].append(index)

    total = len(retry_domains)

    if total == 0:
        print("没有需要重新查询的 NO_RESULT 域名")
        return

    print("=" * 70)
    print("DNS 失败域名重新查询")
    print(f"结果文件：{RESULT_FILE}")
    print(f"待查询域名：{total}")
    print(f"并发线程：{WORKERS}")
    print(f"DNS 类型：{','.join(DNS_TYPES)}")
    print("按 Ctrl+C 可以停止")
    print("=" * 70)

    completed = 0
    success = 0
    failed = 0

    executor = ThreadPoolExecutor(max_workers=WORKERS)

    futures = {
        executor.submit(
            dns_lookup,
            item["domain"]
        ): key
        for key, item in retry_domains.items()
    }

    try:
        for future in as_completed(futures):

            key = futures[future]
            domain = retry_domains[key]["domain"]

            try:
                result = future.result()
            except Exception as e:
                result = "NO_RESULT"
                print(f"查询异常：{domain}: {e}")

            completed += 1

            if result not in ("NO_RESULT", "INVALID"):
                success += 1
            else:
                failed += 1

            # 更新该域名所有重复行
            for index in retry_domains[key]["indexes"]:
                lines[index] = f"{lines[index].split(chr(9), 1)[0]}\t{result}"

            # 每完成一个域名，立即保存
            save_result(lines)

            print(
                f"[{completed}/{total}] "
                f"[{completed / total * 100:6.2f}%] "
                f"{domain}\t{result}",
                flush=True
            )

    except KeyboardInterrupt:

        print("\n收到 Ctrl+C，正在取消未开始的任务...")

        for future in futures:
            future.cancel()

        # 保留已经完成的更新
        save_result(lines)

        executor.shutdown(
            wait=False,
            cancel_futures=True
        )

        print(f"已完成：{completed}/{total}")
        print(f"查询成功：{success}")
        print(f"仍然失败：{failed}")
        print(f"已保存：{RESULT_FILE}")
        return

    else:
        executor.shutdown(wait=True)

    print("\n" + "=" * 70)
    print("重新查询完成")
    print(f"待查询：{total}")
    print(f"查询成功：{success}")
    print(f"仍然失败：{failed}")
    print(f"结果文件：{RESULT_FILE}")
    print("=" * 70)


if __name__ == "__main__":
    main()
