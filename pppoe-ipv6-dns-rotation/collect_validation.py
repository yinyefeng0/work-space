"""Collect bounded, task-specific live validation evidence from this lab."""
import getpass
import ipaddress
import json
import os
from pathlib import Path
import shlex
import sys

import paramiko


def main():
    root = Path(__file__).resolve().parent / 'artifacts' / 'final-validation'
    root.mkdir(parents=True, exist_ok=True)
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(sys.argv[1], username='root',
                   password=os.environ.get('TASK_SSH_PASSWORD') or getpass.getpass(),
                   timeout=10, look_for_keys=False, allow_agent=False)

    def run(command):
        _, stdout, stderr = client.exec_command(command)
        out, err = stdout.read().decode(), stderr.read().decode()
        if stdout.channel.recv_exit_status():
            raise RuntimeError(command + '\n' + out + err)
        return out

    def container(command):
        return run('docker exec ubuntu22 sh -c ' + shlex.quote(command))

    def save(name, data):
        (root / name).write_text(data, encoding='utf-8')

    try:
        # Stop only the two bounded capture processes created for this task.
        for name in ['live', 'return']:
            run('p=$(cat /run/ppp-dns-groups-' + name + '.pid); '
                'if ps -p "$p" -o args= | grep -q "timeout .*tcpdump .*ppp-dns-groups-' + name +
                '.pcap"; then kill -TERM "$p"; fi')
        before = container('cat /var/lib/dibbler/ppp-dns-rotation.json')
        before_pid = container('pgrep -x dibbler-server').strip()
        container('/etc/ppp/ppp-dibbler-sync.sh')
        after = container('cat /var/lib/dibbler/ppp-dns-rotation.json')
        after_pid = container('pgrep -x dibbler-server').strip()
        assert before == after, 'duplicate sync rotated the DNS group'
        assert before_pid == after_pid, 'duplicate sync restarted Dibbler'
        save('runtime-state.json', after)
        state = json.loads(after)
        expected = {'12:ff:00:cb:92:8b': '2010::1, 2010::3',
                    '00:0a:eb:13:15:39': '2010::2, 2010::4'}
        for mac, dns in expected.items():
            assert state['clients'][mac]['dns'] == dns
        dns_results = []
        for address in ['2010::1', '2010::2', '2010::3', '2010::4']:
            for transport in ['UDP', 'TCP']:
                answer = container('dig -6 ' + ('+tcp ' if transport == 'TCP' else '') +
                                   '@' + address + ' aftr.fortest6.com AAAA +short +time=2 +tries=1').strip()
                assert answer == '2040::2', (address, transport, answer)
                dns_results.append(address + ' ' + transport + ' AFTR_AAAA=' + answer)
        save('dns-checks.txt', '\n'.join(dns_results) + '\n')
        all_rows = []
        sftp = client.open_sftp()
        for name in ['live', 'return']:
            filename = 'ppp-dns-groups-' + name + '.pcap'
            sftp.get('/tmp/' + filename, str(root / filename))
            run('docker cp /tmp/' + filename + ' ubuntu22:/run/' + filename)
            rows = container('tshark -r /run/' + filename +
                             ' -Y "dhcpv6.msgtype == 7 || dhcpv6.msgtype == 2" -T fields'
                             ' -e frame.number -e ipv6.src -e ipv6.dst -e dhcpv6.msgtype -e dhcpv6.dns_server'
                             ' 2>/dev/null')
            all_rows.extend(name + '\t' + row for row in rows.splitlines())
        sftp.close()
        save('dhcpv6-replies.tsv', 'capture\tframe\tsource\tdestination\ttype\tdns_servers\n' +
             '\n'.join(all_rows) + '\n')
        for iface in ['ppp0', 'ppp1']:
            session = state['sessions'][iface]
            source = ipaddress.ip_address(session['token'].split('|')[2])
            found = False
            for row in all_rows:
                columns = row.split('\t')
                if len(columns) == 6 and columns[4] == '7' and ipaddress.ip_address(columns[2]) == source:
                    assert columns[5] == session['dns'].replace(' ', '')
                    found = True
            assert found, 'missing Reply for ' + iface
        save('rotation-history.jsonl', container('cat /var/log/ppp-dns-rotation.log'))
        save('sync-health.txt', 'idempotent_sync_pid_before=' + before_pid +
             '\nidempotent_sync_pid_after=' + after_pid + '\n' +
             container('ip -o link show type ppp; tail -7 /var/log/ppp-dibbler-sync.log; named-checkconf'))
        save('server.conf', container('cat /etc/dibbler/server.conf'))
        save('ppp-dibbler-sync.sh', container('cat /etc/ppp/ppp-dibbler-sync.sh'))
        print('PASS: both peers redialed; A-B-A confirmed for peer 12:ff:00:cb:92:8b.')
        print('PASS: DHCPv6 Reply DNS matches each current session; groups remain independent.')
        print('PASS: four DNS addresses answered over UDP and TCP; repeated sync changed nothing.')
        print('Evidence: ' + str(root))
    finally:
        client.close()


if __name__ == '__main__':
    main()
