"""Install the CLI and preserve the PPP synchronization script for rollback."""

import argparse
import datetime
import hashlib
from pathlib import Path, PurePosixPath
import re
import shlex
import sys
import uuid

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "pppoe-ipv6-dns-rotation"))
from lab_ssh import connect, run

HOOK = "/etc/ppp/ppp-dibbler-sync.sh"
MARK = "# IPV6_SERVICE_CONTROL=1"
CONTAINER_CLI = "/usr/local/bin/ipv6"
CLIENT_MODULE = "/usr/local/lib/ipv6-service-control/ipv6_clients.py"
CAPTURE_MODULE = "/usr/local/lib/ipv6-service-control/dhcpv6_models.py"


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError("PPP 同步脚本与已知版本不符，请检查 " + old.splitlines()[0])
    return source.replace(old, new, 1)


def integrate(source):
    if MARK in source:
        return source
    source = replace_once(source, "# PPP_DNS_ROTATION_VERSION=1",
                          "# PPP_DNS_ROTATION_VERSION=1\n" + MARK)
    source = replace_once(source, "STATE=/run/ppp-dibbler-sync.fingerprint",
                          "STATE=/run/ppp-dibbler-sync.fingerprint\nCONTROL_STATE=/var/lib/ipv6-service-control")
    # Read stop markers only after obtaining the same lock used by the CLI.
    source = replace_once(source, "# Coalesce the paired up/down callbacks generated while a PPP link settles.",
                          """
prepare=${IPV6_SYNC_PREPARE:-}
manage_dibbler=0
manage_radvd=0
case "$prepare" in
  dibbler) manage_dibbler=1 ;;
  radvd) manage_radvd=1 ;;
  '')
    [ -e "$CONTROL_STATE/dibbler.disabled" ] || manage_dibbler=1
    [ -e "$CONTROL_STATE/radvd.disabled" ] || manage_radvd=1 ;;
  *) exit 2 ;;
esac

[ "$manage_dibbler$manage_radvd" != "00" ] || exit 0

# Coalesce the paired up/down callbacks generated while a PPP link settles.""")
    source = replace_once(source, 'sleep 2\nlog "sync starting', '[ -n "$prepare" ] || sleep 2\nlog "sync starting')
    source = replace_once(source, '  /usr/local/sbin/ppp-dns-addresses.sh >> "$LOG" 2>&1 || {',
                          '  if [ -z "$prepare" ] && pgrep -x named >/dev/null 2>&1; then\n'
                          '    /usr/local/sbin/ppp-dns-addresses.sh >> "$LOG" 2>&1 || {')
    source = replace_once(source, '    log "ERROR failed to prepare IPv6 DNS listeners"; exit 1;\n  }',
                          '      log "ERROR failed to prepare IPv6 DNS listeners"; exit 1;\n    }\n  fi')
    source = replace_once(source, '    dns_server=$(/usr/local/sbin/ppp-dns-rotate.py',
                          '    dns_server=skipped\n'
                          '    if [ "$manage_dibbler" -eq 1 ]; then\n'
                          '      dns_server=$(/usr/local/sbin/ppp-dns-rotate.py')
    source = replace_once(source, '    } >> "$tmp_dibbler"\n    {',
                          '    } >> "$tmp_dibbler"\n    fi\n    {')

    # Replace the older stop/wipe fallback with checked shutdown and lease preservation.
    begin = source.index("stop_dibbler() {")
    end = source.index("\nbackup_runtime_state()", begin)
    source = source[:begin] + """stop_dibbler() {
  if pgrep -x dibbler-server >/dev/null 2>&1; then
    timeout 12 "$DIBBLER_BIN" stop >> "$LOG" 2>&1 || return 1
  fi
  rm -f /var/lib/dibbler/server.pid
}
""" + source[end:]
    begin = source.index("restart_dibbler() {")
    end = source.index("\nrestart_radvd()", begin)
    source = source[:begin] + """restart_dibbler() {
  stop_dibbler && backup_runtime_state && prune_stale_leases && start_dibbler
}
""" + source[end:]
    # Only write lease data when inactive interfaces actually needed pruning.
    source = replace_once(source, 'tree.write(path, encoding="unicode")', '''if removed:
    temporary = path + ".ipv6-control.tmp"
    tree.write(temporary, encoding="unicode")
    os.chmod(temporary, os.stat(path).st_mode & 0o777)
    os.replace(temporary, path)''')
    begin = source.index("  config_changed=0\n")
    source = source[:begin] + """  changed_dibbler=0
  changed_radvd=0
  if [ "$manage_dibbler" -eq 1 ] && ! cmp -s "$tmp_dibbler" "$DIBBLER_CONF"; then
    install -m 0644 "$tmp_dibbler" "$DIBBLER_CONF" || exit 1
    changed_dibbler=1
  fi
  if [ "$manage_radvd" -eq 1 ] && ! cmp -s "$tmp_radvd" "$RADVD_CONF"; then
    radvd --configtest -C "$tmp_radvd" >> "$LOG" 2>&1 || exit 1
    install -m 0644 "$tmp_radvd" "$RADVD_CONF" || exit 1
    changed_radvd=1
  fi

  if [ "$prepare" = dibbler ] && ! pgrep -x dibbler-server >/dev/null 2>&1; then
    backup_runtime_state
    prune_stale_leases || exit 1
  fi
  if [ -z "$prepare" ]; then
    previous_dibbler="$STATE.dibbler"
    previous_radvd="$STATE.radvd"
    [ -f "$previous_dibbler" ] || previous_dibbler="$STATE"
    [ -f "$previous_radvd" ] || previous_radvd="$STATE"
    if [ "$manage_dibbler" -eq 1 ] && {
      [ "$changed_dibbler" -eq 1 ] || ! cmp -s "$tmp_state" "$previous_dibbler" ||
      ! pgrep -x dibbler-server >/dev/null 2>&1;
    }; then
      restart_dibbler || { log "ERROR Dibbler restart failed; lease backup kept"; exit 1; }
    fi
    if [ "$manage_radvd" -eq 1 ] && {
      [ "$changed_radvd" -eq 1 ] || ! cmp -s "$tmp_state" "$previous_radvd" ||
      ! pgrep -x radvd >/dev/null 2>&1;
    }; then
      restart_radvd || { log "ERROR radvd restart failed"; exit 1; }
    fi
    if [ "$manage_dibbler" -eq 1 ]; then
      install -m 0644 "$tmp_state" "$STATE.dibbler" || exit 1
    fi
    if [ "$manage_radvd" -eq 1 ]; then
      install -m 0644 "$tmp_state" "$STATE.radvd" || exit 1
    fi
  fi
  log "sync healthy prepare=${prepare:-auto} dibbler=$manage_dibbler radvd=$manage_radvd"
"""
    source = replace_once(source, "strip_dynamic_blocks() {", """daemon_running() {
  ps -eo stat=,comm= | awk -v name="$1" '$1 !~ /^[ZX]/ && $2 == name { found=1 } END { exit !found }'
}

strip_dynamic_blocks() {""")
    source = re.sub(r"pgrep -x (dibbler-server|radvd|named) >/dev/null 2>&1", r"daemon_running \1", source)
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--container", default="accel-ppp-lab")
    parser.add_argument("--container-only", action="store_true")
    parser.add_argument("--update-cli", action="store_true",
                        help="update only the installed container CLI and back up the previous version")
    parser.add_argument("--model-capture", action="store_true",
                        help="enable passive PPPoE Host-Uniq and DHCPv6 Vendor Class collection")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", args.container):
        parser.error("invalid container name")
    if args.container_only and args.model_capture:
        parser.error("--model-capture requires host installation")
    client = connect()
    box = args.container
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = "/var/backups/ipv6-service-control/" + stamp
    stage = "/tmp/ipv6-install-" + uuid.uuid4().hex

    def shell(command):
        return run(client, f"docker exec --user 0 {box} sh -c " + shlex.quote(command))

    def upload_files(files):
        with client.open_sftp() as sftp:
            for name, content in files.items():
                with sftp.open(stage + "/" + name, "wb") as handle:
                    handle.write(content.replace(b"\r\n", b"\n"))

    cli_files = {name: (ROOT / name).read_bytes() for name in ("ipv6", "ipv6_clients.py", "dhcpv6_models.py")}
    cli_staging = " ".join(f"{stage}-{name}" for name in cli_files)
    install_cli = f"""
/usr/bin/python3 -B -c 'import ast,sys; [ast.parse(open(p, encoding="utf-8").read()) for p in sys.argv[1:]]' {cli_staging}
install -d -m 0755 {Path(CLIENT_MODULE).parent.as_posix()}
if [ -e {CLIENT_MODULE} ]; then cp -a {CLIENT_MODULE} {backup}/; fi
if [ -e {CAPTURE_MODULE} ]; then cp -a {CAPTURE_MODULE} {backup}/; fi
install -m 0644 {stage}-ipv6_clients.py {CLIENT_MODULE}.new
mv -f {CLIENT_MODULE}.new {CLIENT_MODULE}
install -m 0644 {stage}-dhcpv6_models.py {CAPTURE_MODULE}.new
mv -f {CAPTURE_MODULE}.new {CAPTURE_MODULE}
install -m 0755 {stage}-ipv6 {CONTAINER_CLI}.new
mv -f {CONTAINER_CLI}.new {CONTAINER_CLI}
"""

    host_files = {
        "ipv6-host": (CONTAINER_CLI, "0755"),
        "watch-dibbler": ("/usr/local/sbin/ipv6-watch-dibbler", "0755"),
        "ipv6-dibbler-watch.service": ("/etc/systemd/system/ipv6-dibbler-watch.service", "0644"),
        "container-target": ("/etc/default/ipv6-service-control", "0644"),
    }

    def install_host():
        payload = {name: (ROOT / name).read_bytes() for name in host_files if name != "container-target"}
        payload["container-target"] = f"IPV6_CONTROL_CONTAINER={box}\n".encode()
        upload_files(payload)
        changes = []
        for source, (destination, mode) in host_files.items():
            filename = PurePosixPath(destination).name
            changes.append(f"""
if [ -e {destination} ]; then cp -a {destination} {backup}/host/{filename}; fi
install -m {mode} {stage}/{source} {destination}.ipv6-new
mv -f {destination}.ipv6-new {destination}
""")
        run(client, f"""
set -eu
sh -n {stage}/ipv6-host
sh -n {stage}/watch-dibbler
install -d -m 0700 {backup}/host
{''.join(changes)}
systemctl daemon-reload
systemctl enable ipv6-dibbler-watch.service
systemctl restart ipv6-dibbler-watch.service
""")
        print(f"宿主机备份目录  {backup}/host")

    def install_model_capture():
        watcher = "watch-dhcpv6-models"
        unit = "ipv6-dhcpv6-models.service"
        upload_files({name: (ROOT / name).read_bytes() for name in (watcher, unit)})
        run(client, f"""
set -eu
test -x /usr/bin/tcpdump
test "$(docker inspect --format '{{{{.HostConfig.NetworkMode}}}}' {box})" = host
IPV6_CONTROL_CONTAINER=accel-ppp-lab
if [ -r /etc/default/ipv6-service-control ]; then . /etc/default/ipv6-service-control; fi
test "$IPV6_CONTROL_CONTAINER" = {box}
bash -n {stage}/{watcher}
install -d -m 0700 {backup}/host
for old in /usr/local/sbin/ipv6-{watcher} /etc/systemd/system/{unit}; do
    if [ -e "$old" ]; then cp -a "$old" {backup}/host/; fi
done
install -m 0755 {stage}/{watcher} /usr/local/sbin/ipv6-{watcher}
install -m 0644 {stage}/{unit} /etc/systemd/system/{unit}
systemctl daemon-reload
systemctl enable {unit}
systemctl restart {unit}
""")
        print("已启用宿主机 PPPoE Host-Uniq 和 DHCPv6 Vendor Class 采集")

    try:
        if args.update_cli:
            run(client, "install -d -m 0700 " + stage)
            upload_files(cli_files)
            for name in cli_files:
                run(client, f"docker cp {stage}/{name} {box}:{stage}-{name}")
            implementation = f"""
set -eu
test -x {CONTAINER_CLI}
trap 'rm -f {cli_staging}' EXIT
/usr/bin/python3 {stage}-ipv6 --help
install -d -m 0700 {backup}
cp -a {CONTAINER_CLI} {backup}/ipv6
{install_cli}
"""
            print(shell("flock -w 45 -o /run/ppp-ipv6-dibbler.lock sh -c " + shlex.quote(implementation)))
            print(f"容器备份目录  {backup}")
            if args.model_capture:
                install_model_capture()
            return

        old = run(client, f"docker exec --user 0 {box} cat {HOOK}")
        new = integrate(old)
        digest = hashlib.sha256(old.encode()).hexdigest()
        run(client, "install -d -m 0700 " + stage)
        upload_files(dict(cli_files, hook=new.encode()))
        for name in (*cli_files, "hook"):
            run(client, f"docker cp {stage}/{name} {box}:{stage}-{name}")
        shell(f"sh -n {stage}-hook && /usr/bin/python3 {stage}-ipv6 --help >/dev/null")
        update_hook = "" if new == old else f"""
install -m 0755 {stage}-hook {HOOK}.ipv6-new
mv -f {HOOK}.ipv6-new {HOOK}
"""
        implementation = f"""
set -eu
trap 'rm -f {cli_staging} {stage}-hook' EXIT
test "$(sha256sum {HOOK} | cut -d ' ' -f1)" = {digest}
install -d -m 0700 {backup}
if [ -e {CONTAINER_CLI} ]; then cp -a {CONTAINER_CLI} {backup}/ipv6; fi
cp -a {HOOK} {backup}/ppp-dibbler-sync.sh
{install_cli}
{update_hook}
"""
        shell("flock -w 45 -o /run/ppp-ipv6-dibbler.lock sh -c " + shlex.quote(implementation))
        if not args.container_only:
            install_host()
        if args.model_capture:
            install_model_capture()
        print(f"容器备份目录  {backup}")
        print(run(client, f"docker exec {box} {CONTAINER_CLI} --help"))
    finally:
        try:
            run(client, f"rm -f {stage}/ipv6 {stage}/ipv6_clients.py {stage}/dhcpv6_models.py {stage}/ipv6-host {stage}/hook "
                        f"{stage}/watch-dibbler {stage}/ipv6-dibbler-watch.service {stage}/container-target; "
                        f"rm -f {stage}/watch-dhcpv6-models {stage}/ipv6-dhcpv6-models.service; "
                        f"rmdir {stage} 2>/dev/null || true")
        finally:
            client.close()


if __name__ == "__main__":
    main()
