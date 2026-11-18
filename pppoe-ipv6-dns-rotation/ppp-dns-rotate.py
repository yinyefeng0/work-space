#!/usr/bin/python3
"""Select one existing IPv6 DNS per PPP session; invoked under the sync lock."""
import datetime
import json
import os
from pathlib import Path
import re
import sys
import tempfile

STATE = Path('/var/lib/dibbler/ppp-dns-rotation.json')
HISTORY = Path('/var/log/ppp-dns-rotation.log')
SERVERS = ['2010::1, 2010::3', '2010::2, 2010::4']
LEGACY = {'2010::1': SERVERS[0], '2010::2': SERVERS[1]}


def select(state, iface, token, client):
    sessions = state.setdefault('sessions', {})
    clients = state.setdefault('clients', {})
    old = sessions.get(iface, {})
    same_session = old.get('token') == token and old.get('client') == client
    if same_session and old.get('dns') in SERVERS:
        return old['dns'], False
    previous = clients.get(client, {}).get('dns')
    previous = LEGACY.get(previous, previous)
    if same_session and previous in SERVERS:
        dns = previous  # Upgrade an existing single-address session in place.
    else:
        dns = SERVERS[(SERVERS.index(previous) + 1) % len(SERVERS)] if previous in SERVERS else SERVERS[0]
    record = {'token': token, 'client': client, 'dns': dns,
              'updated_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}
    clients[client] = record
    sessions[iface] = record
    return dns, True


def atomic_write(path, data):
    fd, temp = tempfile.mkstemp(prefix=path.name + '.', dir=str(path.parent))
    try:
        with os.fdopen(fd, 'w') as handle:
            json.dump(data, handle, indent=2, sort_keys=True)
            handle.write('\n')
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, str(path))
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def session_identity(iface, expected_index, link_local):
    if not re.fullmatch(r'ppp[0-9]+', iface):
        raise ValueError('invalid PPP interface')
    index = Path('/sys/class/net', iface, 'ifindex').read_text().strip()
    if index != expected_index:
        raise RuntimeError('PPP interface changed during synchronization')
    pid = Path('/run', iface + '.pid').read_text().splitlines()[0].strip()
    if not pid.isdigit():
        raise RuntimeError('invalid pppd PID file')
    cmd = Path('/proc', pid, 'cmdline').read_bytes().replace(b'\0', b' ').decode()
    if not cmd.startswith('pppd '):
        raise RuntimeError('PID does not refer to pppd')
    # rp-pppoe uses -e SESSION_ID:PEER_MAC in the pppd pty argument.
    match = re.search(r'(?:^|\s)-e\s+\d+:((?:[0-9a-fA-F]{2}:){5}[0-9a-fA-F]{2})(?:\s|$)', cmd)
    if not match:
        raise RuntimeError('cannot identify PPPoE peer MAC')
    boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    # Includes process start time to protect against PID and interface reuse.
    stat = Path('/proc', pid, 'stat').read_text().rsplit(')', 1)[1].split()
    token = '|'.join([boot, index, link_local, pid, stat[19]])
    return token, match.group(1).lower()


def main():
    if os.environ.get('PPP_DIBBLER_SYNC_LOCKED') != '1':
        raise RuntimeError('must be invoked by ppp-dibbler-sync.sh under its lock')
    iface, index, link_local = sys.argv[1:]
    token, client = session_identity(iface, index, link_local)
    state = json.loads(STATE.read_text()) if STATE.exists() else {'version': 1}
    dns, changed = select(state, iface, token, client)
    if changed:
        atomic_write(STATE, state)
        with HISTORY.open('a') as handle:
            handle.write(json.dumps(dict(state['sessions'][iface], iface=iface), sort_keys=True) + '\n')
    print(dns)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print('ppp-dns-rotate: ' + str(error), file=sys.stderr)
        sys.exit(1)
