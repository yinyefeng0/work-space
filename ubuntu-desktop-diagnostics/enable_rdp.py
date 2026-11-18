"""Enable GNOME system RDP on the authorized lab host; never save passwords locally."""
import datetime
import hashlib
from pathlib import Path
import secrets
import shlex
import socket
import ssl
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'pppoe-ipv6-dns-rotation'))
from lab_ssh import connect, run


def main():
    client = connect()
    password = 'Rdp-' + secrets.token_urlsafe(12)
    stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    backup = '/var/backups/remote-desktop/' + stamp
    tls = '/var/lib/gnome-remote-desktop/.local/share/gnome-remote-desktop/tls'
    try:
        # Preserve the previous service data and status before changing settings.
        run(client, 'install -d -m 0700 ' + backup + '; '
            'grdctl --system status >' + backup + '/status-before.txt 2>&1; '
            'systemctl is-enabled gnome-remote-desktop.service >' + backup + '/enabled-before.txt 2>&1; '
            'tar -C /var/lib -czf ' + backup + '/gnome-remote-desktop-before.tar.gz gnome-remote-desktop; '
            'chmod 0600 ' + backup + '/*')
        command = '\n'.join([
            'set -e',
            'install -d -m 0700 -o gnome-remote-desktop -g gnome-remote-desktop ' + tls,
            'openssl req -x509 -newkey rsa:3072 -noenc -days 730 '
            '-subj /CN=tplink-B250-HD3 '
            '-addext subjectAltName=IP:192.168.250.20,DNS:tplink-B250-HD3 '
            '-keyout ' + tls + '/rdp.key -out ' + tls + '/rdp.crt >/dev/null 2>&1',
            'chown gnome-remote-desktop:gnome-remote-desktop ' + tls + '/rdp.key ' + tls + '/rdp.crt',
            'chmod 0600 ' + tls + '/rdp.key',
            'chmod 0644 ' + tls + '/rdp.crt',
            'grdctl --system rdp set-port 3389',
            'grdctl --system rdp set-auth-methods credentials',
            'grdctl --system rdp set-tls-cert ' + tls + '/rdp.crt',
            'grdctl --system rdp set-tls-key ' + tls + '/rdp.key',
        ])
        run(client, command)
        # A single stdin line avoids leaking the new password into argv or a file.
        stdin, stdout, stderr = client.exec_command('grdctl --system rdp set-credentials rdp')
        stdin.write(password + '\n')
        stdin.flush()
        stdin.channel.shutdown_write()
        out, err = stdout.read().decode(), stderr.read().decode()
        if stdout.channel.recv_exit_status():
            raise RuntimeError('RDP credentials setup failed: ' + out + err)
        run(client, 'set -e; grdctl --system rdp enable; '
            'systemctl enable --now gnome-remote-desktop.service; '
            'systemctl restart gnome-remote-desktop.service')
        status = run(client, 'grdctl --system status; systemctl is-enabled gnome-remote-desktop.service; '
                     'systemctl is-active gnome-remote-desktop.service; ss -ltnp | grep ":3389 "')
        print(status)
        pem = run(client, 'cat ' + shlex.quote(tls + '/rdp.crt'))
        expected = hashlib.sha256(ssl.PEM_cert_to_DER_cert(pem)).hexdigest()
        with socket.create_connection(('192.168.250.20', 3389), timeout=10) as sock:
            # X.224 Connection Request with TLS and CredSSP supported protocols.
            sock.sendall(bytes.fromhex('030000130ee000000000000100080003000000'))
            reply = sock.recv(4096)
            if len(reply) < 19 or reply[11] != 2:
                raise RuntimeError('RDP negotiation failed: ' + reply.hex())
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            with context.wrap_socket(sock, server_hostname='tplink-B250-HD3') as connection:
                actual = hashlib.sha256(connection.getpeercert(binary_form=True)).hexdigest()
                assert expected == actual, 'server certificate did not match the newly installed certificate'
                print('RDP negotiation and TLS verified: ' + connection.version())
        print('BACKUP=' + backup)
        print('RDP_USERNAME=rdp')
        print('RDP_PASSWORD=' + password)
        print('CERTIFICATE_SHA256=' + expected)
    finally:
        client.close()


if __name__ == '__main__':
    main()
