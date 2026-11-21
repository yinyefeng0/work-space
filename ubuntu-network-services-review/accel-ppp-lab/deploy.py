"""Upload/build/start only the isolated candidate; never operate ubuntu22 services.

SSH credentials are read by the existing lab_ssh helper from TASK_SSH_PASSWORD.
"""
from pathlib import Path
import shlex
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent.parent / 'pppoe-ipv6-dns-rotation'))
from lab_ssh import connect, run

REMOTE = '/opt/accel-ppp-lab-20261121'
NAME = 'accel-ppp-lab'
IMAGE = 'accel-ppp-lab:1.14.0-20261121'
SOURCE_SHA256 = '9386c0b34ae9dd35e61c254980fd9f4e64c510f38fc97fe939b51625418f89f7'


def baseline(c):
    return run(c, "docker inspect ubuntu22 --format '{{.Id}} {{.State.Pid}} {{.State.StartedAt}} {{.RestartCount}}'; "
               "docker exec ubuntu22 sh -c 'ps -eo pid,args | grep -E \"[p]ppoe-server|[p]ppd |[d]ibbler-server|[r]advd|[n]amed|[a]ftr -\"'; "
               "ip -4 route; ip -4 rule; ip -6 route; ip -br addr; "
               "readlink /proc/1/ns/net")


def main():
    c = connect()
    try:
        action = sys.argv[1] if len(sys.argv) > 1 else 'prepare'
        if action == 'prepare':
            run(c, 'set -eu; test ! -e ' + REMOTE + '; mkdir -m 700 ' + REMOTE)
            before = baseline(c)
            sftp = c.open_sftp()
            for p in ROOT.iterdir():
                if p.is_file() and p.suffix not in ('.gz', '.log'):
                    sftp.put(str(p), REMOTE + '/' + p.name)
            with sftp.file(REMOTE + '/before.txt', 'w') as f:
                f.write(before)
            sftp.close()
            run(c, "set -eu; echo '" + SOURCE_SHA256 + "  /tmp/accel-ppp-1.14.0.tar.gz' | sha256sum -c -; "
                'cp /tmp/accel-ppp-1.14.0.tar.gz ' + REMOTE + '/')
            print('Uploaded:', REMOTE)
        elif action == 'build':
            command = 'cd ' + REMOTE + '; nice -n 15 docker build --network host --memory=768m --cpu-period=100000 --cpu-quota=75000 -t ' + IMAGE + ' . > build.log 2>&1; echo $? > build.exit'
            print(run(c, 'nohup sh -c ' + shlex.quote(command) + ' >/dev/null 2>&1 < /dev/null & echo $!'))
        elif action == 'start':
            # Authentication is generated on target, outside the image and git.
            run(c, 'set -eu; modprobe pppoe; mkdir -p -m 700 ' + REMOTE + '/secrets; '
                "python3 -c " + shlex.quote("import secrets,pathlib; p=pathlib.Path('" + REMOTE + "/secrets/chap-secrets'); p.write_text('lab * '+secrets.token_hex(16)+' *\\n') if not p.exists() else None; p.chmod(0o600)"))
            print(run(c, 'docker run -d --name ' + NAME + ' --hostname accel-lab --network none '
                '--cap-drop ALL --cap-add NET_ADMIN --cap-add NET_RAW --cap-add SETUID --cap-add SETGID '
                '--cap-add CHOWN --cap-add DAC_OVERRIDE --cap-add KILL --device /dev/ppp '
                '--security-opt no-new-privileges:true --memory 384m --memory-swap 384m --cpus 0.5 '
                '--pids-limit 128 --restart unless-stopped --log-driver json-file '
                '--log-opt max-size=10m --log-opt max-file=3 '
                '--sysctl net.ipv4.ip_forward=1 --sysctl net.ipv6.conf.all.forwarding=1 '
                '--mount type=bind,src=' + REMOTE + '/secrets,dst=/run/lab-secrets,readonly '
                + IMAGE))
        elif action == 'status':
            print(run(c, 'tail -18 ' + REMOTE + '/build.log; cat ' + REMOTE + '/build.exit 2>/dev/null || true; '
                'docker ps --filter name=accel-ppp-lab --format "{{.Names}} {{.Status}}"'))
        elif action == 'verify':
            output = run(c, 'docker inspect ' + NAME + ' --format "network={{.HostConfig.NetworkMode}} privileged={{.HostConfig.Privileged}} ports={{json .HostConfig.PortBindings}} health={{json .State.Health}}"; '
                'docker exec ' + NAME + ' /usr/local/sbin/healthcheck.sh; '
                'docker exec ' + NAME + ' accel-cmd show stat; docker exec ' + NAME + ' ip -br addr; '
                'docker logs --tail 20 ' + NAME)
            ev = ROOT.parent / 'evidence' / 'accel-lab-20261121'
            ev.mkdir(parents=True, exist_ok=True)
            (ev / 'verification.txt').write_text(output, encoding='utf-8')
            (ev / 'after.txt').write_text(baseline(c), encoding='utf-8')
            c.open_sftp().get(REMOTE + '/before.txt', str(ev / 'before.txt'))
            print(output)
        else:
            raise ValueError(action)
    finally:
        c.close()


if __name__ == '__main__':
    main()
