"""Dial the production configuration from a private test bridge."""
import json
from pathlib import Path
import secrets
import subprocess
import time

STAGE = "accel-ppp-production-stage"
CLIENT = "accel-ppp-production-peer"
CLIENT_IMAGE = "accel-ppp-lab:1.14.0-20261121"
GROUPS = [
    (["30.0.0.10", "30.0.0.30"], ["2010::1", "2010::3"]),
    (["30.0.0.20", "30.0.0.40"], ["2010::2", "2010::4"]),
]


def run(*args, input=None):
    result = subprocess.run(args, input=input, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=22)
    if result.returncode:
        raise RuntimeError(f"{args[0]} {args[1]} failed ({result.returncode}): {result.stdout}")
    return result.stdout.strip()


def client(*args, input=None):
    return run("docker", "exec", "-i", CLIENT, *args, input=input)


def server(*args, input=None):
    return run("docker", "exec", "-i", STAGE, *args, input=input)


def wait_for(command, description):
    for _ in range(25):
        if command():
            return
        time.sleep(1)
    raise RuntimeError(description)


def main():
    assert run("docker", "inspect", "-f", "{{.HostConfig.NetworkMode}}", STAGE) == "none"
    password = secrets.token_hex(16)
    server("sh", "-c", "cat >> /etc/ppp/chap-secrets", input=f"\nmigration-probe * {password} *\n")
    server("/usr/local/sbin/prepare-accel")
    run("docker", "run", "-d", "--network", "none", "--privileged", "--name", CLIENT,
        "--entrypoint", "/bin/sleep", CLIENT_IMAGE, "infinity")
    try:
        stage_pid = run("docker", "inspect", "-f", "{{.State.Pid}}", STAGE)
        peer_pid = run("docker", "inspect", "-f", "{{.State.Pid}}", CLIENT)
        run("nsenter", "-t", stage_pid, "-n", "ip", "link", "set", "stage-peer", "netns", peer_pid)
        client("ip", "link", "set", "stage-peer", "up")
        ppp = "\n".join([
            "plugin rp-pppoe.so", "nic-stage-peer", "user migration-probe", "password " + password,
            "noauth", "noipdefault", "nodefaultroute", "nodetach", "+ipv6", "ipv6cp-accept-local",
            "usepeerdns", "mtu 1492", "mru 1492", "logfile /tmp/client-ppp.log",
        ])
        probe = Path(__file__).with_name("production-v6-probe.py").read_text()
        for repeat, group in enumerate((0, 1, 0, 1), 1):
            ipv6_only = repeat == 4
            client("sh", "-c", "umask 077; cat > /tmp/dial",
                   input=ppp + ("\nnoip\n" if ipv6_only else "\n"))
            client("rm", "-f", "/etc/ppp/resolv.conf")
            run("docker", "exec", "-d", CLIENT, "pppd", "file", "/tmp/dial")
            try:
                wait_for(lambda: (ipv6_only or "31.0.0." in client("ip", "-br", "addr")) and
                         "peer fe80:" in client("ip", "-br", "addr"), "PPP negotiations timed out")
            except RuntimeError as error:
                raise RuntimeError(str(error) + "\n" + client("cat", "/tmp/client-ppp.log")) from error
            wait_for(lambda: "active" in server("accel-cmd", "show", "sessions", "ifname,state"),
                     "Server PPP session did not become active")
            actual = []
            if not ipv6_only:
                wait_for(lambda: bool(client("sh", "-c", "cat /etc/ppp/resolv.conf 2>/dev/null || true")),
                         "No IPCP DNS")
                actual = [line.split()[1] for line in client("cat", "/etc/ppp/resolv.conf").splitlines()
                          if line.startswith("nameserver ")]
                assert actual == GROUPS[group][0], actual
                client("ip", "route", "replace", "30.0.0.0/24", "dev", "ppp0")
                assert client("dig", "+short", "+time=2", "+tries=1", "@" + actual[0],
                              "aftr.fortest6.com", "AAAA") == "2040::2"
            else:
                assert "31.0.0." not in client("ip", "-br", "addr")
            try:
                result = json.loads(client("python3", "-", input=probe))
            except RuntimeError:
                print(server("accel-cmd", "show", "sessions", "ifname,ip,ip6,ip6-dp,state"), flush=True)
                print(server("ip", "-br", "addr"), flush=True)
                print(server("ip", "-6", "route"), flush=True)
                print(server("ss", "-H", "-lunp", "sport = :547"), flush=True)
                print(client("ip", "-br", "addr"), flush=True)
                raise
            assert result["dns"] == GROUPS[group][1], result
            assert result["prefix"] in server("ip", "-6", "route")
            assert result["slaac"] in server("ip", "-6", "route")
            print(f"dial {repeat}: {actual} {result}", flush=True)
            client("sh", "-c", "kill -TERM $(cat /run/ppp0.pid)")
            wait_for(lambda: result["prefix"] not in server("ip", "-6", "route") and
                     result["slaac"] not in server("ip", "-6", "route") and
                     "active" not in server("accel-cmd", "show", "sessions", "ifname,state") and
                     "ppp0 " not in client("ip", "-br", "addr"), "PPP session or routes not reclaimed")
        print("PASS: PPPoE CHAP, dual-stack DNS A/B/A, IPv6-only PPP, DHCPv6 lease and renew, AFTR Name, RA and route cleanup")
    finally:
        run("docker", "rm", "-f", CLIENT)


if __name__ == "__main__":
    main()
