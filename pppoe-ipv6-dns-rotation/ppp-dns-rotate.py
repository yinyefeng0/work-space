#!/usr/bin/python3
"""Select matching IPv4/IPv6 DNS groups once per authenticated PPP process."""
import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
try:
    import fcntl
except ImportError:  # Permit the pure selection tests to run on Windows.
    fcntl = None

STATE = Path('/var/lib/dibbler/ppp-dns-rotation.json')
HISTORY = Path('/var/log/ppp-dns-rotation.log')
SERVERS = ['2010::1, 2010::3', '2010::2, 2010::4']
LEGACY = {'2010::1': SERVERS[0], '2010::2': SERVERS[1]}
IPV4 = ['30.0.0.10, 30.0.0.30', '30.0.0.20, 30.0.0.40']
LOCK = '/run/ppp-dns-rotation.lock'


def new_record(client, dns, token, launch=None):
    return {'token': token, 'client': client, 'dns': dns,
            'dns4': IPV4[SERVERS.index(dns)], 'launch': launch,
            'updated_at': datetime.datetime.now(datetime.timezone.utc).isoformat()}


def reserve(state, iface, launch, client):
    """Choose before IPCP opens; IPv6 must reuse this reservation."""
    launches = state.setdefault('launches', {})
    clients = state.setdefault('clients', {})
    if launch in launches:
        if launches[launch]['client'] != client:
            raise RuntimeError('process reservation belongs to another client')
        return launches[launch], False
    previous = clients.get(client, {}).get('dns')
    previous = LEGACY.get(previous, previous)
    group = (SERVERS.index(previous) + 1) % len(SERVERS) if previous in SERVERS else 0
    record = new_record(client, SERVERS[group], launch, launch)
    launches[launch] = record
    clients[client] = record
    state.setdefault('sessions', {})[iface] = record
    state['version'] = 2
    while len(launches) > 512:
        del launches[next(iter(launches))]
    return record, True


def select(state, iface, token, client, launch=None):
    sessions = state.setdefault('sessions', {})
    clients = state.setdefault('clients', {})
    old = sessions.get(iface, {})
    same_session = old.get('token') == token and old.get('client') == client
    if same_session and old.get('dns') in SERVERS:
        return old['dns'], False
    reservation = state.get('launches', {}).get(launch)
    if reservation is not None:
        if reservation['client'] != client:
            raise RuntimeError('IPv6 process reservation belongs to another client')
        record = new_record(client, reservation['dns'], token, launch)
        sessions[iface] = record
        if clients.get(client, {}).get('launch') == launch:
            clients[client] = record
        return record['dns'], True
    previous = clients.get(client, {}).get('dns')
    previous = LEGACY.get(previous, previous)
    if same_session and previous in SERVERS:
        dns = previous  # Upgrade an existing single-address session in place.
    else:
        dns = SERVERS[(SERVERS.index(previous) + 1) % len(SERVERS)] if previous in SERVERS else SERVERS[0]
    record = new_record(client, dns, token, launch)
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


def process_identity(pid):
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
    return '|'.join([boot, pid, stat[19]]), match.group(1).lower()


def session_identity(iface, expected_index, link_local):
    if not re.fullmatch(r'ppp[0-9]+', iface):
        raise ValueError('invalid PPP interface')
    index = Path('/sys/class/net', iface, 'ifindex').read_text().strip()
    if index != expected_index:
        raise RuntimeError('PPP interface changed during synchronization')
    pid = Path('/run', iface + '.pid').read_text().splitlines()[0].strip()
    launch, client = process_identity(pid)
    boot, pid, start = launch.split('|')
    token = '|'.join([boot, index, link_local, pid, start])
    return token, client, launch


def main():
    if fcntl is None:
        raise RuntimeError('the runtime requires Linux flock')
    accel = len(sys.argv) == 5 and sys.argv[1] == '--accel'
    ipcp = len(sys.argv) == 4 and sys.argv[1] == '--ipcp'
    if not (accel or ipcp) and os.environ.get('PPP_DIBBLER_SYNC_LOCKED') != '1':
        raise RuntimeError('must be invoked by ppp-dibbler-sync.sh under its lock')
    if accel:
        iface, client, sid = sys.argv[2:]
        if not (re.fullmatch(r'ppp[0-9]+', iface)
                and re.fullmatch(r'(?:[0-9a-f]{2}:){5}[0-9a-f]{2}', client.lower())
                and re.fullmatch(r'[0-9a-fA-F]{16}', sid)):
            raise ValueError('invalid accel-ppp session identity')
        client = client.lower()
        launch = 'accel|' + sid.lower()
    elif ipcp:
        pid, iface = sys.argv[2:]
        if not re.fullmatch(r'ppp[0-9]+', iface):
            raise ValueError('invalid PPP interface')
        launch, client = process_identity(pid)
        subprocess.run(['/usr/local/sbin/ppp-dns-addresses.sh'], check=True,
                       stdout=sys.stderr, timeout=10)
    else:
        iface, index, link_local = sys.argv[1:]
        token, client, launch = session_identity(iface, index, link_local)
    with open(LOCK, 'a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = json.loads(STATE.read_text()) if STATE.exists() else {'version': 2}
        if accel or ipcp:
            record, changed = reserve(state, iface, launch, client)
            output = record['dns4'].replace(',', '')
            if accel:
                output += ' ' + record['dns'].replace(',', '')
        else:
            output, changed = select(state, iface, token, client, launch)
        if changed:
            atomic_write(STATE, state)
            with HISTORY.open('a') as handle:
                handle.write(json.dumps(dict(state['sessions'][iface], iface=iface,
                                             event='accel-select' if accel else ('ipcp-select' if ipcp else 'ipv6-sync')),
                                        sort_keys=True) + '\n')
    print(output)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print('ppp-dns-rotate: ' + str(error), file=sys.stderr)
        sys.exit(1)
