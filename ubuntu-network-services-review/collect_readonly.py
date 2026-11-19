"""Save selected lab configuration/state locally without changing remote services."""
import datetime
import json
from pathlib import Path
import re
import shlex
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'pppoe-ipv6-dns-rotation'))
from lab_ssh import connect, run


def main():
    evidence = ROOT / 'evidence'
    evidence.mkdir(exist_ok=True)
    client = connect()
    collected = []
    try:
        commands = {
            'host-state.txt': 'date -Is; ip -br addr; ip -4 rule; ip -4 route get 30.0.0.40; '
                              'ip -4 route get 30.0.0.50; ip -4 route show table main; '
                              'docker inspect ubuntu22 --format "network={{.HostConfig.NetworkMode}} privileged={{.HostConfig.Privileged}} restart={{json .HostConfig.RestartPolicy}} command={{json .Config.Cmd}}"',
            'container-state.txt': 'docker exec ubuntu22 sh -c ' + shlex.quote(
                'date -Is; ps -eo pid,ppid,etimes,args | grep -E "[p]ppoe-server|[p]ppd |[d]ibbler-server|[r]advd|[d]nsmasq|[n]amed|[a]ftr -"; '
                'ip -o link show type ppp; ss -lunp | grep -E ":(53|67|547)[[:space:]]"; '
                'cat /run/radvd.pid /run/radvd/radvd.pid; rndc status; '
                'du -sh /var/log/dibbler/dibbler-server.log /var/log/dibbler-script.log /var/log/ppp-dibbler-sync.log /var/lib/dibbler/ppp-sync-backups'),
        }
        for filename, command in commands.items():
            (evidence / filename).write_text(run(client, command), encoding='utf-8')
            collected.append(filename)
        for target in ['/etc/ppp/options', '/etc/ppp/pppoe-server-options', '/etc/dibbler/server.conf',
                       '/etc/dibbler/server.ppp.conf', '/etc/radvd.conf', '/etc/radvd.ppp.conf',
                       '/etc/dnsmasq.conf', '/etc/bind/named.conf.options', '/etc/aftr/conf/aftr.conf',
                       '/etc/aftr/conf/aftr-script.linux', '/etc/ppp/ppp-dibbler-sync.sh',
                       '/etc/dibbler/add-v6-route.sh']:
            content = run(client, 'docker exec ubuntu22 cat ' + shlex.quote(target))
            if target == '/etc/dnsmasq.conf':
                content = '\n'.join(line for line in content.splitlines()
                                    if line.strip() and not line.lstrip().startswith('#')) + '\n'
                content = re.sub(r'(?m)^\s*dhcp-option=43,.*$', 'dhcp-option=43,<ACS test values omitted>', content)
            filename = target.strip('/').replace('/', '__')
            (evidence / filename).write_text(content, encoding='utf-8')
            collected.append(filename)
        manifest = {'captured_at': datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),
                    'host': '192.168.250.20', 'container': 'ubuntu22', 'mode': 'read-only remote inspection',
                    'files': collected}
        (evidence / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
        print('Saved {} evidence files to {}'.format(len(collected), evidence))
    finally:
        client.close()


if __name__ == '__main__':
    main()
