"""Run on host as root. Dial only a private veth, never a physical NIC."""
import json
import pathlib
import subprocess
import time

SERVER = 'accel-ppp-lab'
CLIENT = 'accel-ppp-lab-smoke'
IMAGE = 'accel-ppp-lab:1.14.0-20261121'


def run(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.STDOUT).strip()


def main():
    assert run('docker', 'inspect', SERVER, '--format', '{{.HostConfig.NetworkMode}}') == 'none'
    # Loading an unused protocol module adds support; it does not reset existing PPP.
    run('modprobe', 'pppoe')
    run('docker', 'run', '-d', '--name', CLIENT, '--network', 'none', '--cap-drop', 'ALL',
        '--cap-add', 'NET_ADMIN', '--cap-add', 'NET_RAW', '--device', '/dev/ppp',
        '--memory', '96m', '--memory-swap', '96m', '--cpus', '0.25', '--pids-limit', '32',
        '--entrypoint', '/bin/sleep', IMAGE, 'infinity')
    try:
        spid = run('docker', 'inspect', SERVER, '--format', '{{.State.Pid}}')
        cpid = run('docker', 'inspect', CLIENT, '--format', '{{.State.Pid}}')
        run('nsenter', '-t', spid, '-n', 'ip', 'link', 'add', 'smoke0', 'type', 'veth',
            'peer', 'name', 'eth0', 'netns', cpid)
        run('docker', 'exec', SERVER, 'ip', 'link', 'set', 'smoke0', 'master', 'lab0')
        run('docker', 'exec', SERVER, 'ip', 'link', 'set', 'smoke0', 'up')
        run('docker', 'exec', CLIENT, 'ip', 'link', 'set', 'eth0', 'up')
        secret = pathlib.Path('/opt/accel-ppp-lab-20261121/secrets/chap-secrets').read_text().split()[2]
        options = '\n'.join([
            'plugin rp-pppoe.so', 'nic-eth0', 'rp_pppoe_service accel-lab',
            'user lab', 'password ' + secret, 'noauth', 'noipdefault', 'nodetach',
            'mtu 1492', 'mru 1492', '+ipv6', 'ipv6cp-accept-local', 'usepeerdns',
            'lcp-echo-interval 5', 'lcp-echo-failure 3', 'logfile /tmp/ppp.log',
        ]) + '\n'
        subprocess.run(['docker', 'exec', '-i', CLIENT, 'sh', '-c',
                        'umask 077; cat > /tmp/ppp.options'], input=options, text=True, check=True)
        for attempt in range(1, 3):
            run('docker', 'exec', '-d', CLIENT, 'pppd', 'file', '/tmp/ppp.options')
            for _ in range(30):
                sessions = run('docker', 'exec', SERVER, 'accel-cmd', 'show', 'sessions')
                if '198.18.251.' in sessions:
                    break
                time.sleep(1)
            else:
                raise RuntimeError('No session: ' + run('docker', 'exec', CLIENT, 'cat', '/tmp/ppp.log'))
            print('DIAL', attempt, sessions)
            time.sleep(1)
            run('docker', 'exec', CLIENT, 'ip', 'route', 'add', '198.18.250.0/24', 'dev', 'ppp0')
            print(run('docker', 'exec', CLIENT, 'ping', '-c', '3', '-W', '2', '198.18.250.53'))
            assert run('docker', 'exec', CLIENT, 'dig', '+short', '+time=2', '+tries=1',
                       '@198.18.250.53', 'probe.lab.test', 'A') == '198.18.250.1'
            print(run('docker', 'exec', CLIENT, 'ip', '-br', 'addr'))
            time.sleep(2)
            probe = pathlib.Path('/opt/accel-ppp-lab-20261121/dhcpv6-probe.py').read_text()
            subprocess.run(['docker', 'exec', '-i', CLIENT, 'python3', '-'],
                           input=probe, text=True, check=True)
            routes = run('docker', 'exec', SERVER, 'ip', '-6', 'route')
            assert 'fd42:250:200:' in routes or 'fd42:250:200::/56' in routes, routes
            print(routes)
            run('docker', 'exec', CLIENT, 'sh', '-c', 'kill -TERM $(cat /run/ppp0.pid)')
            for _ in range(15):
                sessions = run('docker', 'exec', SERVER, 'accel-cmd', 'show', 'sessions')
                if '198.18.251.' not in sessions:
                    break
                time.sleep(1)
            assert '198.18.251.' not in sessions, 'Session not reclaimed'
            routes = run('docker', 'exec', SERVER, 'ip', '-6', 'route')
            assert 'fd42:250:200:' not in routes and 'fd42:250:200::/56' not in routes, routes
        print('PASS: private PPPoE PAP, IPCP, IPv6CP, DHCPv6 IA_NA/PD/DNS, DNS over IPv4/IPv6, redial/PD cleanup')
    finally:
        subprocess.run(['docker', 'exec', CLIENT, 'sh', '-c',
                        'test ! -f /run/ppp0.pid || kill -TERM $(cat /run/ppp0.pid)'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(2)
        run('docker', 'rm', '-f', CLIENT)


if __name__ == '__main__':
    main()
