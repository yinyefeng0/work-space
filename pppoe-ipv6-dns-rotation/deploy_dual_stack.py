"""Stage and deploy the lab's IPv4/IPv6 DNS groups with an integrity-checked rollback."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import shlex

from lab_ssh import connect, run

ROOT = Path(__file__).resolve().parent
STAGE = '/run/ppp-dns-dualstack-stage'
PLUGIN = '/usr/local/lib/pppd/ppp-dns-ipcp.so'
TARGETS = ['/etc/ppp/pppoe-server-options', '/etc/bind/named.conf.options',
           '/usr/local/sbin/ppp-dns-rotate.py', '/usr/local/sbin/ppp-dns-addresses.sh',
           '/etc/ppp/ppp-dibbler-sync.sh']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--host', default='192.168.250.20')
    args = parser.parse_args()
    client = connect(args.host)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    local = ROOT / 'artifacts' / ('dualstack-' + stamp)
    local.mkdir(parents=True)

    def container(command):
        return run(client, 'docker exec ubuntu22 sh -c ' + shlex.quote(command))

    def upload(name, data):
        temp = '/tmp/dns-dualstack-' + stamp + '-' + name
        with sftp.file(temp, 'wb') as handle:
            handle.write(data)
        run(client, 'docker cp ' + shlex.quote(temp) + ' ubuntu22:' + STAGE + '/' + name)
        run(client, 'rm -f ' + shlex.quote(temp))

    try:
        container('mkdir -p ' + STAGE)
        if not container('test -f /run/ppp-dns-build/headers/usr/include/pppd/pppd.h && echo ready').strip():
            raise RuntimeError('stage the matching ppp-dev headers before building')
        options = container('cat /etc/ppp/pppoe-server-options')
        if PLUGIN in options:
            raise RuntimeError('dual-stack plugin already enabled; inspect before redeploying')
        bind = container('cat /etc/bind/named.conf.options')
        old_listen = 'listen-on port 53 {30.0.0.10; 30.0.0.20;};'
        assert bind.count(old_listen) == 1, 'unexpected IPv4 listener configuration'
        bind = bind.replace(old_listen, 'listen-on port 53 {30.0.0.10; 30.0.0.20; 30.0.0.30; 30.0.0.40;};')
        main_bind = container('cat /etc/bind/named.conf')
        assert '"/etc/bind/named.conf.options"' in main_bind
        main_bind = main_bind.replace('"/etc/bind/named.conf.options"', '"' + STAGE + '/named.conf.options"')
        options = options.rstrip() + '\n\n# PPP_DNS_DUALSTACK_VERSION=1: set both DNS groups before IPCP opens\nplugin ' + PLUGIN + '\n'
        sftp = client.open_sftp()
        for name in ['ppp-dns-rotate.py', 'ppp-dns-addresses.sh', 'ppp-dns-ipcp.c',
                     'rollback_dual_stack.py', 'test_rotation.py', 'test_dual_stack.py']:
            upload(name, (ROOT / name).read_bytes())
        for name, content in [('pppoe-server-options', options), ('named.conf.options', bind),
                              ('named.test.conf', main_bind)]:
            upload(name, content.encode())
        sftp.close()
        print(container('set -e; cd ' + STAGE + '; '
                        'gcc -shared -fPIC -O2 -Wall -Wextra -Werror '
                        '-I/run/ppp-dns-build/headers/usr/include/pppd ppp-dns-ipcp.c -o ppp-dns-ipcp.so; '
                        'sh -n ppp-dns-addresses.sh; '
                        '/usr/bin/python3 -m unittest discover -p "test_*.py" -v 2>&1; '
                        'named-checkconf named.test.conf; '
                        '/usr/sbin/pppd pty /bin/true plugin ' + STAGE + '/ppp-dns-ipcp.so dryrun noauth >pppd-dryrun.txt 2>&1; '
                        'echo "PASS: compiled plugin; pppd dryrun; Python tests; BIND syntax"'), flush=True)
        if not args.apply:
            print('Staged only; live configuration unchanged.')
            return
        backup = '/var/backups/ppp-dns-rotation/dualstack-' + stamp
        # Backup creation and replacement are serialized against IPv6 callbacks and IPCP selection.
        manifest = {'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    'files': [], 'added_ipv4_addresses': ['30.0.0.30', '30.0.0.40']}
        for target in TARGETS:
            content = container('cat ' + shlex.quote(target)).encode()
            metadata = container('stat -c "%a %u %g" ' + shlex.quote(target)).strip().split()
            manifest['files'].append({'target': target, 'backup': Path(target).name,
                                      'sha256': hashlib.sha256(content).hexdigest(),
                                      'uid': int(metadata[1]), 'gid': int(metadata[2])})
            (local / Path(target).name).write_bytes(content)
        addresses = container('ip -4 -o addr show dev wan')
        manifest['added_ipv4_addresses'] = [a for a in manifest['added_ipv4_addresses'] if ' ' + a + '/' not in addresses]
        sftp = client.open_sftp()
        upload('manifest.json', (json.dumps(manifest, indent=2) + '\n').encode())
        sftp.close()
        install_commands = ['set -e', 'mkdir -p ' + backup + ' /usr/local/lib/pppd']
        for item in manifest['files']:
            install_commands.append('test "$(sha256sum ' + shlex.quote(item['target']) +
                                    ' | cut -d\' \' -f1)" = ' + shlex.quote(item['sha256']))
            install_commands.append('cp -a ' + shlex.quote(item['target']) + ' ' + backup + '/')
        install_commands += ['cp -a /var/lib/dibbler/ppp-dns-rotation.json ' + backup + '/state-before.json',
                             'cp ' + STAGE + '/manifest.json ' + backup + '/',
                             'install -m 0755 ' + STAGE + '/rollback_dual_stack.py ' + backup + '/rollback_dual_stack.py',
                             'install -m 0755 ' + STAGE + '/rollback_dual_stack.py /usr/local/sbin/ppp-dns-dualstack-rollback',
                             'printf "%s\\n" ' + backup + ' > /var/lib/dibbler/ppp-dns-dualstack-backup.path',
                             'install -m 0755 ' + STAGE + '/ppp-dns-rotate.py /usr/local/sbin/ppp-dns-rotate.py',
                             'install -m 0755 ' + STAGE + '/ppp-dns-addresses.sh /usr/local/sbin/ppp-dns-addresses.sh',
                             'install -m 0755 ' + STAGE + '/ppp-dns-ipcp.so ' + PLUGIN,
                             'install -m 0644 ' + STAGE + '/named.conf.options /etc/bind/named.conf.options',
                             '/usr/local/sbin/ppp-dns-addresses.sh', 'rndc reconfig',
                             'install -m 0644 ' + STAGE + '/pppoe-server-options /etc/ppp/pppoe-server-options']
        locked = 'flock -w 45 -o /run/ppp-ipv6-dibbler.lock flock -w 30 -o /run/ppp-dns-rotation.lock sh -c '
        container(locked + shlex.quote('\n'.join(install_commands)))
        (local / 'deployment.json').write_text(json.dumps({'host': args.host, 'container': 'ubuntu22',
                                                        'backup': backup}, indent=2), encoding='utf-8')
        print(container('/usr/local/sbin/ppp-dns-dualstack-rollback --check'), flush=True)
        print('DEPLOYED; rollback=' + backup, flush=True)
    finally:
        client.close()


if __name__ == '__main__':
    main()
