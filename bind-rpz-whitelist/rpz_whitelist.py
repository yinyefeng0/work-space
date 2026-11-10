#!/usr/bin/env python3
"""Manage a static BIND RPZ client whitelist in Docker (Python 3.7+, stdlib only)."""

import argparse
import hashlib
import ipaddress
import re
import subprocess
import sys

CONTAINER = "ubuntu22"
RPZ_FILE = "/etc/bind/db.rpz.local"
BEGIN = "; BEGIN PYTHON RPZ CLIENT WHITELIST"
END = "; END PYTHON RPZ CLIENT WHITELIST"

# The new file is sent over stdin, never interpolated into a shell command.
# Keep the target inode so single-file Docker bind mounts also work.
INSTALL_SCRIPT = r'''
set -eu
target=/etc/bind/db.rpz.local
expected=$1
restart_command=$2
echo '[2/5] Checking tools and restart command...'
for tool in flock sha256sum mktemp cp cat rm named-checkconf timeout; do
    command -v "$tool" >/dev/null || { echo "Missing command: $tool" >&2; exit 1; }
done
if test "$restart_command" = auto; then
    if timeout -k 2 5 sh -lc 'command -v bind >/dev/null'; then
        restart_command='bind restart'
    elif test -d /run/systemd/system && command -v systemctl >/dev/null &&
         timeout -k 2 5 systemctl cat bind9.service >/dev/null 2>&1; then
        restart_command='systemctl restart bind9.service'
    elif test -d /run/systemd/system && command -v systemctl >/dev/null &&
         timeout -k 2 5 systemctl cat named.service >/dev/null 2>&1; then
        restart_command='systemctl restart named.service'
    elif test -x /etc/init.d/bind9; then
        if command -v service >/dev/null; then
            restart_command='service bind9 restart'
        else
            restart_command='/etc/init.d/bind9 restart'
        fi
    elif test -x /etc/init.d/named; then
        if command -v service >/dev/null; then
            restart_command='service named restart'
        else
            restart_command='/etc/init.d/named restart'
        fi
    else
        echo "Cannot detect a BIND restart command; no RPZ changes were made." >&2
        echo "Use --restart-command with the service command available in your container." >&2
        exit 1
    fi
fi
test -n "$restart_command" || { echo "Empty restart command." >&2; exit 1; }
sh -n -c "$restart_command"
echo "Restart command: $restart_command"
echo '[3/5] Waiting for RPZ lock (maximum 10 seconds)...'
exec 9>"${target}.whitelist.lock"
flock -x -w 10 9 || {
    echo 'RPZ lock is busy. Another update/restart may still be running; no changes made.' >&2
    echo 'Read-only lock/process diagnostics (do not delete the lock file):' >&2
    if command -v lslocks >/dev/null; then
        timeout -k 2 5 lslocks -o PID,COMMAND,PATH 9>&- >&2 || :
    fi
    if command -v ps >/dev/null; then
        timeout -k 2 5 ps -eo pid,ppid,stat,comm 9>&- >&2 || :
    fi
    echo 'Check old rpz-whitelist shells and inherited service descriptors before retrying.' >&2
    exit 1
}
test -f "$target"
test ! -e "${target}.jnl" || {
    echo "Dynamic zone journal exists; refusing to edit a dynamic zone." >&2
    exit 1
}
actual=$(sha256sum "$target")
actual=${actual%% *}
test "$actual" = "$expected" || {
    echo "RPZ file changed concurrently; please run the command again." >&2
    exit 1
}
backup=''
candidate=''
dirty=0
restart_attempted=0
run_restart() {
    # Do not let a service/daemon inherit the transaction lock descriptor.
    timeout -k 5 60 sh -lc "$restart_command" 9>&-
}
cleanup() {
    result=$?
    trap - EXIT HUP INT TERM
    if test "$dirty" = 1; then
        if cat "$backup" > "$target"; then
            echo "Original RPZ file restored. Backup: $backup" >&2
            if test "$restart_attempted" = 1; then
                echo 'Restarting BIND with restored file (maximum 60 seconds)...' >&2
                run_restart >&2 || echo "Recovery restart failed/timed out; check BIND manually." >&2
            fi
        else
            echo "RESTORE FAILED. Restore manually from: $backup" >&2
        fi
    fi
    if test -n "$candidate"; then rm -f "$candidate"; fi
    # Explicitly release the shared open-file-description lock even if an
    # unexpected child inherited its descriptor; closing only our fd is weaker.
    flock -u 9 || echo 'Failed to explicitly release RPZ lock.' >&2
    exec 9>&-
    exit "$result"
}
trap cleanup EXIT
trap 'exit 129' HUP
trap 'exit 130' INT
trap 'exit 143' TERM
candidate=$(mktemp "${target}.candidate.XXXXXXXX")
cat > "$candidate"
backup=$(mktemp "${target}.backup.XXXXXXXX")
cp -p "$target" "$backup"
echo "Backup: $backup"
dirty=1
cat "$candidate" > "$target"
# Load-check configured primary zones, including the new RPZ file.
echo '[4/5] Validating BIND configuration (maximum 30 seconds)...'
timeout -k 5 30 named-checkconf -z 9>&- || {
    echo 'BIND validation failed/timed out; restoring the original file.' >&2
    exit 1
}
restart_attempted=1
echo '[5/5] Restarting BIND (maximum 60 seconds)...'
run_restart || {
    echo 'BIND restart failed/timed out; restoring the original file.' >&2
    exit 1
}
dirty=0
echo "Updated: $target"
echo "Backup: $backup"
'''


def network(value):
    """An address means a single host; CIDRs must be explicit network addresses."""
    if "%" in value:
        raise ValueError("不支持带 %网卡作用域的 IPv6 地址：" + value)
    net = ipaddress.ip_network(value, strict=True)
    if net.prefixlen == 0:
        raise ValueError("BIND RPZ 客户端规则不支持 /0 网段。")
    return net


def rpz_owner(net):
    if net.version == 4:
        parts = str(net.network_address).split(".")
    else:
        # RPZ reverses 16-bit words, not the nibbles used by ip6.arpa.
        parts = [format(int(part, 16), "x")
                 for part in net.network_address.exploded.split(":")]
    return "{}.{}.rpz-client-ip".format(net.prefixlen, ".".join(reversed(parts)))


def sorted_networks(values):
    return sorted(values, key=lambda n: (n.version, int(n.network_address), n.prefixlen))


def render_block(values, newline):
    if not values:
        return ""
    lines = [BEGIN]
    for net in sorted_networks(values):
        lines.append("{} 60 IN CNAME rpz-passthru. ; {}".format(rpz_owner(net), net))
    lines.append(END)
    return newline.join(lines) + newline


def split_managed(text):
    """Only touch our exact header block; preserve every other record verbatim."""
    if BEGIN not in text and END not in text:
        return set(), text
    if text.count(BEGIN) != 1 or text.count(END) != 1 or not text.startswith(BEGIN):
        raise ValueError("白名单管理标记损坏或不在文件开头，请先检查 RPZ 文件。")
    lines = text.splitlines(keepends=True)
    end_index = next((i for i, line in enumerate(lines)
                      if line.rstrip("\r\n") == END), None)
    if end_index is None or lines[0].rstrip("\r\n") != BEGIN:
        raise ValueError("白名单管理区块格式错误。")
    values = set()
    for line in lines[1:end_index]:
        match = re.fullmatch(r"(\S+) 60 IN CNAME rpz-passthru\. ; (\S+)",
                             line.rstrip("\r\n"))
        if not match:
            raise ValueError("白名单管理区块含未知记录，停止修改：" + line.strip())
        net = network(match.group(2))
        if match.group(1) != rpz_owner(net):
            raise ValueError("白名单 IP 与 RPZ 记录不一致：" + line.strip())
        values.add(net)
    return values, "".join(lines[end_index + 1:])


def zone_records(text):
    """Yield records and token spans, respecting comments and SOA parentheses."""
    pattern = r';[^\r\n]*|"(?:\\.|[^"\\])*"|[()]|\n|[ \t\r]+|[^\s();"]+'
    tokens = []
    depth = 0
    for match in re.finditer(pattern, text):
        token = match.group()
        if token == "\n" and depth == 0:
            if tokens:
                yield tokens
                tokens = []
        elif token == "(":
            depth += 1
        elif token == ")":
            depth -= 1
        elif not token.startswith(";") and not token[0].isspace():
            tokens.append((token, match.start(), match.end()))
    if tokens:
        yield tokens


def bump_serial(text):
    serials = []
    for tokens in zone_records(text):
        if tokens[0][0].startswith("$"):
            continue
        line_start = text.rfind("\n", 0, tokens[0][1]) + 1
        # Indented records inherit the previous owner; others specify an owner.
        index = 0 if text[line_start:tokens[0][1]] else 1
        while index < len(tokens):
            value = tokens[index][0].upper()
            if value in ("IN", "CH", "HS") or re.fullmatch(r"(?:[0-9]+[WDHMS]?)+", value):
                index += 1
            else:
                break
        if index < len(tokens) and tokens[index][0].upper() == "SOA":
            if index + 7 >= len(tokens):
                raise ValueError("SOA 记录字段不完整。")
            serials.append(tokens[index + 3])
    if len(serials) != 1:
        raise ValueError("需要在此文件中找到唯一的 SOA 记录；不支持 SOA 位于 $INCLUDE 文件。")
    token, start, end = serials[0]
    if not re.fullmatch(r"[0-9]+", token) or int(token) > 0xFFFFFFFF:
        raise ValueError("SOA serial 必须是合法的 32 位无符号整数。")
    # Addition modulo 2^32 obeys DNS serial arithmetic, including wraparound.
    return text[:start] + str((int(token) + 1) & 0xFFFFFFFF) + text[end:]


def edit_zone(original, action, requested):
    text = original.decode("utf-8")
    values, body = split_managed(text)
    if action == "add":
        updated = values | set(requested)
    elif action == "remove":
        updated = values - set(requested)
    elif action == "clear":
        updated = set()
    else:
        raise ValueError("未知操作：" + action)
    if updated == values:
        return original, updated
    body = bump_serial(body)
    newline = "\r\n" if "\r\n" in body else "\n"
    # Prepend before any $ORIGIN directives, so names use the configured zone
    # origin. Explicit record TTLs also allow placement before the first $TTL.
    return (render_block(updated, newline) + body).encode("utf-8"), updated


def docker_exec(arguments, payload=None):
    command = ["docker", "exec"]
    if payload is not None:
        command.append("-i")
    command += ["--user", "0", CONTAINER] + arguments
    stream = payload is not None
    limit = 240 if stream else 20
    try:
        # Inherit the terminal during updates: captured output previously hid
        # every progress/error message until the restart had completely ended.
        result = subprocess.run(command, input=payload,
                                stdout=None if stream else subprocess.PIPE,
                                stderr=None if stream else subprocess.PIPE,
                                timeout=limit, check=False)
    except FileNotFoundError:
        raise RuntimeError("找不到 docker，请在已安装 Docker 的宿主机运行此脚本。")
    except subprocess.TimeoutExpired:
        if stream:
            raise RuntimeError("Docker 更新命令超过 {} 秒。Docker exec 断开不保证容器内操作已停止；"
                               "请先检查容器中的备份、锁和 BIND 状态，再重试。".format(limit))
        raise RuntimeError("读取容器 RPZ 文件超过 {} 秒，请检查 Docker 和 ubuntu22 容器状态。".format(limit))
    if result.returncode:
        details = ((result.stdout or b"") + (result.stderr or b"")).decode("utf-8", errors="replace").strip()
        if not details:
            details = "具体失败阶段和回滚结果请查看上方实时输出。"
        raise RuntimeError("容器命令失败（退出码 {}）：\n{}".format(result.returncode, details))
    return result.stdout or b""


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="管理 ubuntu22:/etc/bind/db.rpz.local 的 IPv4/IPv6 RPZ 白名单。")
    commands = parser.add_subparsers(dest="action", required=True)
    for action, help_text in [("add", "添加 IP 或 CIDR 网段"),
                              ("remove", "删除指定 IP 或 CIDR 网段")]:
        sub = commands.add_parser(action, help=help_text)
        sub.add_argument("ips", nargs="+", help="IPv4、IPv6 或 CIDR，可同时输入多个")
        sub.add_argument("--restart-command", default="auto",
                         help="容器内的重启命令；默认自动检测 bind、systemd 或 init 服务")
    sub = commands.add_parser("clear", help="清除本脚本管理的全部白名单")
    sub.add_argument("--restart-command", default="auto", help="容器内的重启命令，默认自动检测")
    commands.add_parser("list", help="列出本脚本管理的白名单")
    args = parser.parse_args(argv)
    try:
        requested = [network(value) for value in getattr(args, "ips", [])]
        print("[1/5] 正在读取 {}:{}（最多等待 20 秒）...".format(CONTAINER, RPZ_FILE), flush=True)
        original = docker_exec(["cat", RPZ_FILE])
        if args.action == "list":
            values, _ = split_managed(original.decode("utf-8"))
        else:
            current, _ = split_managed(original.decode("utf-8"))
            if args.action == "clear":
                print("本脚本管理的白名单：{} 条，准备全部清除。".format(len(current)), flush=True)
            changed, values = edit_zone(original, args.action, requested)
            if changed == original:
                if args.action == "clear":
                    print("本脚本管理的白名单已为空，无需修改或重启。手工配置的白名单不会被 clear 删除。", flush=True)
                else:
                    print("白名单没有变化，无需重启。", flush=True)
            else:
                digest = hashlib.sha256(original).hexdigest()
                output = docker_exec(["sh", "-c", INSTALL_SCRIPT, "rpz-whitelist", digest,
                                      args.restart_command], changed)
                if output:
                    print(output.decode("utf-8", errors="replace").strip(), flush=True)
                print("白名单已更新，BIND 重启命令已成功执行。")
        print("当前白名单（{} 条）：".format(len(values)))
        for net in sorted_networks(values):
            print("  " + str(net))
        return 0
    except (ValueError, RuntimeError, UnicodeError) as error:
        print("错误：" + str(error), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("操作被中断；如已开始写入，请检查容器中的备份和 BIND 状态。", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
