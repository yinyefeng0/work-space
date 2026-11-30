"""Generate local lab credentials and preserve them across container rebuilds."""

import base64
import io
import pathlib
import secrets
import sys
import tarfile


def bind_key(name):
    value = base64.b64encode(secrets.token_bytes(32)).decode("ascii")
    return (
        f'key "{name}" {{\n'
        "    algorithm hmac-sha256;\n"
        f'    secret "{value}";\n'
        "};\n"
    )


def main(state_dir):
    archive = state_dir / "secrets.tar"
    login = state_dir / "pppoe-login.txt"
    if archive.exists() or login.exists():
        if not (archive.is_file() and login.is_file()):
            raise SystemExit(f"Incomplete lab credentials in {state_dir}")
        return

    password = secrets.token_hex(16)
    authentication = f'"wsl-lab" * "{password}" *\n'
    files = {
        "etc/ppp/chap-secrets": (authentication, 0o600),
        "etc/ppp/pap-secrets": (authentication, 0o600),
        "etc/bind/rndc.key": (bind_key("rndc-key"), 0o640),
        "etc/bind/ddns.key": (bind_key("ddns-key"), 0o640),
    }
    with archive.open("xb") as stream:
        archive.chmod(0o600)
        with tarfile.open(fileobj=stream, mode="w") as bundle:
            for path, (content, flags) in files.items():
                data = content.encode("ascii")
                member = tarfile.TarInfo(path)
                member.mode = flags
                member.size = len(data)
                bundle.addfile(member, io.BytesIO(data))
    with login.open("x", encoding="ascii") as stream:
        login.chmod(0o600)
        stream.write(f"username=wsl-lab\npassword={password}\n")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
