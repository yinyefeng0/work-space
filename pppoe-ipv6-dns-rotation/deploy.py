"""Deploy to the existing ubuntu22 container, preserving a rollback bundle."""
import datetime
import getpass
import os
from pathlib import Path
import shlex
import sys

import paramiko

ROOT = Path(__file__).resolve().parent


def main():
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(sys.argv[1], username='root',
                   password=os.environ.get('TASK_SSH_PASSWORD') or getpass.getpass(),
                   timeout=10, look_for_keys=False, allow_agent=False)

    def run(command):
        _, stdout, stderr = client.exec_command(command)
        out = stdout.read().decode()
        err = stderr.read().decode()
        if stdout.channel.recv_exit_status():
            raise RuntimeError(command + '\n' + out + err)
        return out

    def container(command):
        return run('docker exec ubuntu22 sh -c ' + shlex.quote(command))

    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    backup = '/var/backups/ppp-dns-rotation/' + stamp
    local = ROOT / 'artifacts' / stamp
    local.mkdir(parents=True)
    try:
        old = container('cat /etc/ppp/ppp-dibbler-sync.sh')
        (local / 'ppp-dibbler-sync.sh.before').write_text(old, encoding='utf-8')
        # Derive the integration from the original hook when upgrading this deployment.
        if '# PPP_DNS_ROTATION_VERSION=1' in old:
            old = container('cat /var/backups/ppp-dns-rotation/20261118-210220/ppp-dibbler-sync.sh')
        patched = old.replace('# ISP_CONTROL_PPP_SYNC_VERSION=2',
                              '# ISP_CONTROL_PPP_SYNC_VERSION=2\n# PPP_DNS_ROTATION_VERSION=1', 1)
        needle = '    slaac_prefix=$(slaac_prefix_for_iface "$iface") || continue\n'
        assert patched.count(needle) == 1
        patched = patched.replace(needle, needle +
            '    dns_server=$(/usr/local/sbin/ppp-dns-rotate.py "$iface" "$ifindex" "$link_local") || {\n'
            '      log "ERROR DNS rotation failed iface=$iface"; exit 1;\n'
            '    }\n')
        needle = '      cat "$DIBBLER_PPP_TEMPLATE"'
        assert patched.count(needle) == 1
        patched = patched.replace(needle,
            '      sed "s/^[[:space:]]*option dns-server .*/    option dns-server $dns_server/" "$DIBBLER_PPP_TEMPLATE"')
        needle = '  printf \'%s\\n\' "$fingerprint" | while IFS=\'|\' read -r iface ifindex link_local; do'
        assert patched.count(needle) == 1
        patched = patched.replace(needle, '  while IFS=\'|\' read -r iface ifindex link_local; do')
        needle = '  done\n\n  config_changed=0'
        assert patched.count(needle) == 1
        patched = patched.replace(needle, '  done < "$tmp_state"\n\n  config_changed=0')
        needle = '  tmp_dibbler=$(mktemp /run/ppp-dibbler-conf.XXXXXX)'
        assert patched.count(needle) == 1
        patched = patched.replace(needle,
            '  dns_lines=$(grep -c "^[[:space:]]*option dns-server " "$DIBBLER_PPP_TEMPLATE")\n'
            '  [ "$dns_lines" -eq 1 ] || { log "ERROR expected one DNS template line"; exit 1; }\n'
            '  /usr/local/sbin/ppp-dns-addresses.sh >> "$LOG" 2>&1 || {\n'
            '    log "ERROR failed to prepare IPv6 DNS listeners"; exit 1;\n'
            '  }\n\n' + needle)
        patched = patched.replace('link_local=$link_local slaac=$slaac_prefix legacy=',
                                  'link_local=$link_local dns=$dns_server slaac=$slaac_prefix legacy=')
        (local / 'ppp-dibbler-sync.sh.after').write_text(patched, encoding='utf-8')
        container('mkdir -p ' + shlex.quote(backup) +
                  '; cp -a /etc/ppp/ppp-dibbler-sync.sh /etc/dibbler/server.conf '
                  '/etc/dibbler/server.ppp.conf /etc/radvd.conf /etc/bind/named.conf.options '
                  '/var/lib/dibbler/ppp-dns-rotation.json /usr/local/sbin/ppp-dns-rotate.py ' + shlex.quote(backup) + '/')
        bind_options = container('cat /etc/bind/named.conf.options')
        old_listen = 'listen-on-v6 port 53 {2010::1; 2010::2;};'
        new_listen = 'listen-on-v6 port 53 {2010::1; 2010::2; 2010::3; 2010::4;};'
        if old_listen in bind_options:
            bind_options = bind_options.replace(old_listen, new_listen)
        elif new_listen not in bind_options:
            raise RuntimeError('unexpected BIND listener configuration')
        bind_main = container('cat /etc/bind/named.conf')
        assert '"/etc/bind/named.conf.options"' in bind_main
        bind_main = bind_main.replace('"/etc/bind/named.conf.options"', '"/run/named.conf.options.new"')
        sftp = client.open_sftp()
        for name, data in [('ppp-dns-rotate.py', (ROOT / 'ppp-dns-rotate.py').read_text(encoding='utf-8')),
                           ('ppp-dns-addresses.sh', (ROOT / 'ppp-dns-addresses.sh').read_text(encoding='utf-8')),
                           ('ppp-dibbler-sync.sh', patched), ('named.conf.options', bind_options),
                           ('named.test.conf', bind_main)]:
            host_temp = '/tmp/dns-rotation-' + stamp + '-' + name
            with sftp.file(host_temp, 'w') as handle:
                handle.write(data.encode('utf-8'))
            run('docker cp ' + shlex.quote(host_temp) + ' ubuntu22:/run/' + name + '.new')
            run('rm -f ' + shlex.quote(host_temp))
        sftp.close()
        container('sh -n /run/ppp-dibbler-sync.sh.new && sh -n /run/ppp-dns-addresses.sh.new && '
                  'python3 -m py_compile /run/ppp-dns-rotate.py.new && named-checkconf /run/named.test.conf.new')
        # Serialize with all existing up/down callbacks during the file replacement.
        container('flock -w 45 -o /run/ppp-ipv6-dibbler.lock sh -c ' + shlex.quote(
                  'install -m 0755 /run/ppp-dns-rotate.py.new /usr/local/sbin/ppp-dns-rotate.py && '
                  'install -m 0755 /run/ppp-dns-addresses.sh.new /usr/local/sbin/ppp-dns-addresses.sh && '
                  'install -m 0644 /run/named.conf.options.new /etc/bind/named.conf.options && '
                  'install -m 0755 /run/ppp-dibbler-sync.sh.new /etc/ppp/ppp-dibbler-sync.sh'))
        print('BACKUP=' + backup, flush=True)
        print(container('/etc/ppp/ppp-dibbler-sync.sh'), flush=True)
        print(container('cat /var/lib/dibbler/ppp-dns-rotation.json; '
                        'tail -8 /var/log/ppp-dibbler-sync.log'), flush=True)
        (local / 'deployment.txt').write_text('host=' + sys.argv[1] + '\ncontainer=ubuntu22\nbackup=' + backup + '\n', encoding='utf-8')
    finally:
        client.close()


if __name__ == '__main__':
    main()
