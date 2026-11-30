
import dns.resolver
import ipaddress
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from threading import Lock

INPUT_FILE = "dns.txt"
OUTPUT_FILE = "result.txt"

DNS_TYPES = ["A", "AAAA"]

WORKERS = 200
TIMEOUT = 5
LIFETIME = 8

print_lock = Lock()


def extract_hostname(line):
    line = line.strip()

    if not line:
        return None

    if "://" not in line:
        line = "//" + line

    try:
        return urlsplit(line).hostname
    except ValueError:
        return None


def dns_lookup(index, line):
    """查询域名的 A 和 AAAA 记录"""

    original = line.strip()

    if not original:
        return index, original, ""

    hostname = extract_hostname(original)

    if not hostname:
        return index, original, "INVALID"

    # 如果输入本身是 IP 地址，直接返回
    try:
        ipaddress.ip_address(hostname)
        return index, original, hostname
    except ValueError:
        pass

    results = []

    resolver = dns.resolver.Resolver()
    resolver.timeout = TIMEOUT
    resolver.lifetime = LIFETIME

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

    result = ",".join(results) if results else "NO_RESULT"

    return index, original, result




def main():

    lines = Path(INPUT_FILE).read_text(
        encoding="utf-8-sig"
    ).splitlines()

    total = len(lines)
    results = [None] * total

    completed = 0
    success = 0
    failed = 0

    print("=" * 70)
    print(f"DNS 批量查询开始，共 {total} 条")
    print(f"并发线程：{WORKERS}")
    print("按 Ctrl+C 停止任务")
    print("=" * 70)

    executor = ThreadPoolExecutor(max_workers=WORKERS)

    futures = {
        executor.submit(dns_lookup, i, line): i
        for i, line in enumerate(lines)
    }

    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:

            for future in as_completed(futures):

                try:
                    index, domain, result = future.result()

                except Exception as e:
                    index = futures[future]
                    domain = lines[index].strip()
                    result = f"ERROR: {e}"

                results[index] = (domain, result)

                completed += 1

                if result not in ("NO_RESULT", "INVALID") and not result.startswith("ERROR:"):
                    success += 1
                else:
                    failed += 1

                print(
                    f"[{completed}/{total}] "
                    f"[{completed / total * 100:6.2f}%] "
                    f"{domain}\t{result}",
                    flush=True
                )

                # 每完成一条就保存一次，保持原始顺序
                # 使用追加日志可避免频繁重写文件
                f.write(f"{domain}\t{result}\n")
                f.flush()

    except KeyboardInterrupt:
        print("\n\n收到 Ctrl+C，正在停止任务...", flush=True)

        # 取消尚未开始的任务
        for future in futures:
            future.cancel()

        # 不等待剩余线程
        executor.shutdown(wait=False, cancel_futures=True)

        print("已发出停止请求。", flush=True)
        print(f"已完成：{completed}/{total}")
        print(f"结果文件：{OUTPUT_FILE}")

        return

    else:
        executor.shutdown(wait=True)

    print("\n" + "=" * 70)
    print("DNS 查询完成")
    print(f"总数量：{total}")
    print(f"有解析结果：{success}")
    print(f"无结果/异常：{failed}")
    print(f"结果文件：{OUTPUT_FILE}")
    print("=" * 70)


if __name__ == "__main__":
    main()
