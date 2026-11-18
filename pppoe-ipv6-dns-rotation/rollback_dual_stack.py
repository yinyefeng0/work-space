#!/usr/bin/python3
"""Restore pre-dual-stack settings, retaining current IPv6 rotation counters."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import tempfile

POINTER = Path('/var/lib/dibbler/ppp-dns-dualstack-backup.path')
PLUGIN = '/usr/local/lib/pppd/ppp-dns-ipcp.so'
os.environ['PATH'] = '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'


def run(*args):
    subprocess.run(list(args), check=True, timeout=60)


def check(backup):
    manifest = json.loads((backup / 'manifest.json').read_text())
    for item in manifest['files']:
        path = backup / item['backup']
        if hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise RuntimeError('backup integrity check failed: ' + str(path))
        if item['target'].endswith('.py'):
            compile(path.read_text(), str(path), 'exec')
        if item['target'].endswith('.sh'):
            run('/bin/sh', '-n', str(path))
    main = Path('/etc/bind/named.conf').read_text()
    needle = '"/etc/bind/named.conf.options"'
    if needle not in main:
        raise RuntimeError('BIND main include has changed; inspect before rollback')
    main = main.replace(needle, '"' + str(backup / 'named.conf.options') + '"')
    with tempfile.NamedTemporaryFile(mode='w', prefix='dns-rollback-check-', dir='/run') as handle:
        handle.write(main)
        handle.flush()
        run('named-checkconf', handle.name)
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='validate the rollback bundle without restoring')
    mode.add_argument('--apply', action='store_true', help='restore the previous IPv6-only rotation setup')
    parser.add_argument('--backup', help='explicit rollback bundle directory')
    args = parser.parse_args()
    backup = Path(args.backup or POINTER.read_text().strip()).resolve()
    if backup.parent != Path('/var/backups/ppp-dns-rotation') or not backup.name.startswith('dualstack-'):
        raise RuntimeError('unexpected rollback directory: ' + str(backup))
    manifest = check(backup)
    print('Rollback bundle verified: ' + str(backup), flush=True)
    if args.check:
        print('Check only: live configuration and sessions were left unchanged.')
        return
    with open('/run/ppp-ipv6-dibbler.lock', 'a') as sync_lock:
        fcntl.flock(sync_lock, fcntl.LOCK_EX)
        with open('/run/ppp-dns-rotation.lock', 'a') as dns_lock:
            fcntl.flock(dns_lock, fcntl.LOCK_EX)
            for item in manifest['files']:
                target = Path(item['target'])
                fd, temp = tempfile.mkstemp(prefix=target.name + '.rollback.', dir=str(target.parent))
                os.close(fd)
                try:
                    shutil.copy2(str(backup / item['backup']), temp)
                    os.chown(temp, item['uid'], item['gid'])
                    os.replace(temp, str(target))
                finally:
                    if os.path.exists(temp):
                        os.unlink(temp)
            run('named-checkconf')
            run('rndc', 'reconfig')
            restarted = []
            for proc in Path('/proc').iterdir():
                if not proc.name.isdigit():
                    continue
                try:
                    if PLUGIN in (proc / 'maps').read_text():
                        os.kill(int(proc.name), signal.SIGTERM)
                        restarted.append(proc.name)
                except (OSError, ProcessLookupError):
                    pass
            for address in manifest['added_ipv4_addresses']:
                current = subprocess.run(['ip', '-4', '-o', 'addr', 'show', 'dev', 'wan'],
                                         check=True, capture_output=True, text=True).stdout
                if ' ' + address + '/32 ' in current:
                    run('ip', '-4', 'addr', 'del', address + '/32', 'dev', 'wan')
    # The original sync acquires its own lock; call it after releasing both locks.
    run('/etc/ppp/ppp-dibbler-sync.sh')
    print('Restored static IPv4 DNS 30.0.0.10 / 30.0.0.20 and previous IPv6 rotation.')
    print('Kept live IPv6 rotation state. Reconnected plugin sessions: ' + ','.join(restarted))


if __name__ == '__main__':
    main()
