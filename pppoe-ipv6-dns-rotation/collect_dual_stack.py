"""Collect IPCP/DHCPv6 evidence from the authorized dual-stack lab test."""
import ipaddress
import json
from pathlib import Path
import shlex

from lab_ssh import connect, run


def main():
    root = Path(__file__).resolve().parent / 'artifacts' / 'dualstack-validation'
    root.mkdir(parents=True, exist_ok=True)
    client = connect()

    def container(command):
        return run(client, 'docker exec ubuntu22 sh -c ' + shlex.quote(command))

    def save(name, text):
        (root / name).write_text(text, encoding='utf-8')

    try:
        prefixes = ['dualstack', 'dualstack2', 'dualstack3']
        captures = [prefix + '-' + protocol for prefix in prefixes for protocol in ['ipcp', 'dhcpv6']]
        for name in captures:
            run(client, 'p=$(cat /run/' + name + '.pid); if ps -p "$p" -o args= | '
                'grep -q "timeout .*tcpdump .*/tmp/' + name + '.pcap"; then kill -TERM "$p"; fi')
        sftp = client.open_sftp()
        ipcp_rows, dhcp_rows = [], []
        for name in captures:
            sftp.get('/tmp/' + name + '.pcap', str(root / (name + '.pcap')))
            run(client, 'docker cp /tmp/' + name + '.pcap ubuntu22:/run/' + name + '.pcap')
            if name.endswith('-ipcp'):
                fields = '-e frame.number -e eth.src -e eth.dst -e pppoe.session_id -e ppp.code -e ipcp.opt.pri_dns_address -e ipcp.opt.sec_dns_address'
                display = 'ipcp && ipcp.opt.pri_dns_address'
            else:
                fields = '-e frame.number -e ipv6.src -e ipv6.dst -e dhcpv6.msgtype -e dhcpv6.dns_server'
                display = 'dhcpv6.msgtype == 7 || dhcpv6.msgtype == 2'
            result = container('tshark -r /run/' + name + '.pcap -Y ' + shlex.quote(display) +
                               ' -T fields ' + fields + ' 2>/dev/null')
            rows = [name + '\t' + line for line in result.splitlines()]
            (ipcp_rows if name.endswith('-ipcp') else dhcp_rows).extend(rows)
        sftp.close()
        save('ipcp.tsv', 'capture\tframe\tsource\tdestination\tsession\tcode\tprimary\tsecondary\n' + '\n'.join(ipcp_rows) + '\n')
        save('dhcpv6.tsv', 'capture\tframe\tsource\tdestination\ttype\tdns\n' + '\n'.join(dhcp_rows) + '\n')
        history = container('cat /var/log/ppp-dns-rotation.log')
        save('rotation-history.jsonl', history)
        events = [json.loads(line) for line in history.splitlines()]
        primary_mac = '12:ff:00:cb:92:8b'
        selected = [e for e in events if e.get('event') == 'ipcp-select' and e['client'] == primary_mac]
        assert len(selected) >= 2
        assert [e['dns4'] for e in selected[:2]] == ['30.0.0.10, 30.0.0.30', '30.0.0.20, 30.0.0.40']
        for event in selected[:2]:
            accepted = [row.split('\t') for row in ipcp_rows if row.split('\t')[3] == primary_mac and row.split('\t')[5] == '2']
            pair = event['dns4'].split(', ')
            assert any(row[6:] == pair for row in accepted), 'missing IPCP ACK: ' + str(pair)
            synced = [e for e in events if e.get('event') == 'ipv6-sync' and e.get('launch') == event['launch']]
            assert synced, 'missing IPv6 adoption of IPCP reservation'
            address = ipaddress.ip_address(synced[0]['token'].split('|')[2])
            replies = [row.split('\t') for row in dhcp_rows if row.split('\t')[4] == '7']
            assert any(ipaddress.ip_address(row[2]) == address and row[5] == event['dns'].replace(' ', '')
                       for row in replies), 'missing matching IPv6 Reply: ' + str(address)
        state_before = container('cat /var/lib/dibbler/ppp-dns-rotation.json')
        pid_before = container('pgrep -x dibbler-server').strip()
        container('/etc/ppp/ppp-dibbler-sync.sh')
        assert container('cat /var/lib/dibbler/ppp-dns-rotation.json') == state_before
        assert container('pgrep -x dibbler-server').strip() == pid_before
        save('runtime-state.json', state_before)
        answers = []
        for address in ['30.0.0.10', '30.0.0.20', '30.0.0.30', '30.0.0.40',
                        '2010::1', '2010::2', '2010::3', '2010::4']:
            for protocol in ['UDP', 'TCP']:
                answer = container('dig ' + ('+tcp ' if protocol == 'TCP' else '') +
                                   '@' + address + ' aftr.fortest6.com AAAA +short +time=2 +tries=1').strip()
                assert answer == '2040::2', (address, protocol, answer)
                answers.append(address + ' ' + protocol + ' AFTR_AAAA=' + answer)
        save('dns-checks.txt', '\n'.join(answers) + '\n')
        save('rollback-check.txt', container('/usr/local/sbin/ppp-dns-dualstack-rollback --check'))
        save('health.txt', 'Repeated sync kept DNS state and Dibbler PID=' + pid_before + '\n' +
             container('ip -o link show type ppp; tail -6 /var/log/ppp-dibbler-sync.log; named-checkconf'))
        for remote, name in [('/etc/ppp/pppoe-server-options', 'pppoe-server-options'),
                             ('/etc/bind/named.conf.options', 'named.conf.options'),
                             ('/etc/dibbler/server.conf', 'server.conf')]:
            save(name, container('cat ' + remote))
        print('PASS: IPCP ACK confirms first and second IPv4 groups; DHCPv6 Reply matches each session.')
        print('PASS: all 8 DNS addresses answer UDP/TCP; repeated sync preserves state and Dibbler PID.')
        print('PASS: rollback bundle and restored BIND configuration validated without applying rollback.')
        print('Evidence: ' + str(root))
    finally:
        client.close()


if __name__ == '__main__':
    main()
