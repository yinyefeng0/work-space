"""Run a supplied command on the authorized lab host; no stored passwords."""
import getpass
import os
import sys
import paramiko


def connect(host='192.168.250.20'):
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(host, username='root',
                   password=os.environ.get('TASK_SSH_PASSWORD') or getpass.getpass(),
                   timeout=10, look_for_keys=False, allow_agent=False)
    return client


def run(client, command):
    _, stdout, stderr = client.exec_command(command)
    out, err = stdout.read().decode(), stderr.read().decode()
    code = stdout.channel.recv_exit_status()
    if code:
        raise RuntimeError('remote exit {}: {}\n{}{}'.format(code, command, out, err))
    return out


if __name__ == '__main__':
    client = connect(sys.argv[1] if len(sys.argv) > 1 else '192.168.250.20')
    try:
        print(run(client, sys.stdin.read()))
    finally:
        client.close()
