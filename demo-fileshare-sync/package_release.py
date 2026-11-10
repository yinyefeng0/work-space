# -*- coding: utf-8 -*-
"""Build an allowlisted source deployment ZIP; excludes machine-bound sessions."""
import argparse
import hashlib
import json
import os
import sys
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = (
    'web_login_upload.py', 'config.example.json', 'README.md', 'DEPLOY.md',
    'Start.cmd', 'Start-Python.cmd', 'Run-Python.cmd', 'Check-Deployment.cmd',
    'check_deployment.py', 'package_release.py', 'Menu.ps1', 'Setup.ps1',
    'Sync.ps1', 'Sync.Core.psm1', 'AutoSync.ps1', '.gitignore',
)
PRIVATE_FIELDS = ('Username', 'Password', 'TotpSecret')
CONFIG_FIELDS = frozenset(('SourcePath', 'ServerUrl', 'WebDavBaseUrl', 'RemoteParent',
    'RemoteFolderName', 'InitialSync', 'SyncJobs', 'UploadAsZip', 'ArchiveNamePrefix', 'QuietSeconds', 'IntervalMinutes', 'TimeoutSeconds',
    'TaskName', 'AutoLogin', 'Username', 'Password', 'TotpSecret', 'TotpDigits',
    'TotpPeriod', 'TotpAlgorithm'))


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def build_package(root, output, include_private=False):
    import web_login_upload as app
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists():
        raise FileExistsError('输出文件已存在，请换一个文件名。')
    payload = {}
    for name in FILES:
        payload[name] = (root / name).read_bytes()
    # Sanitize the template even if someone entered credentials into it locally.
    template = {key: value for key, value in json.loads(payload['config.example.json'].decode('utf-8-sig')).items()
                if key in CONFIG_FIELDS}
    for field in PRIVATE_FIELDS:
        template[field] = ''
    template['AutoLogin'] = False
    payload['config.example.json'] = json_bytes(template)
    with app.sync_lock(root / '.runtime'):
        current = app.read_config(root)
        exported = {key: value for key, value in current.items() if key in CONFIG_FIELDS}
        if not include_private:
            exported.update({field: '' for field in PRIVATE_FIELDS})
            exported['AutoLogin'] = False
        payload['config.json'] = json_bytes(exported)
        state = root / '.runtime' / 'web-state.json'
        if state.exists():
            app.load_sync_state(state)  # Validate before transferring a baseline.
            payload['.runtime/web-state.json'] = state.read_bytes()
    tests = root / 'tests'
    if tests.exists():
        for path in sorted(tests.iterdir()):
            if path.is_file() and path.suffix in ('.py', '.ps1'):
                payload['tests/' + path.name] = path.read_bytes()
    manifest = {
        'FormatVersion': 1,
        'BuiltAt': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
        'Platform': 'Windows', 'MinimumPython': '3.7',
        'IncludesPrivateConfig': bool(include_private),
        'IncludesBaseline': '.runtime/web-state.json' in payload,
        'Files': {name: {'Bytes': len(data), 'SHA256': hashlib.sha256(data).hexdigest()}
                  for name, data in sorted(payload.items())},
    }
    payload['PACKAGE-MANIFEST.json'] = json_bytes(manifest)
    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(output.name + '.tmp')
    try:
        with zipfile.ZipFile(str(temporary), 'w', compression=zipfile.ZIP_DEFLATED) as archive:
            for name, data in sorted(payload.items()):
                archive.writestr('demo-fileshare-sync/' + name, data)
        with zipfile.ZipFile(str(temporary)) as archive:
            if archive.testzip() is not None:
                raise ValueError('ZIP 校验失败。')
        os.replace(str(temporary), str(output))
    finally:
        if temporary.exists():
            temporary.unlink()
    checksum = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name + '.sha256').write_text(checksum + '  ' + output.name + '\n', encoding='ascii')
    return output


def main():
    parser = argparse.ArgumentParser(description='生成 Windows 源码部署包，不迁移机器绑定的 Cookie。')
    parser.add_argument('--include-private-config', action='store_true', help='携带保存的账号密码和 TOTP 密钥')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    stamp = datetime.now(timezone(timedelta(hours=8))).strftime('%Y%m%d-%H%M%S')
    label = 'private' if args.include_private_config else 'clean'
    output = args.output or ROOT / 'dist' / ('demo-fileshare-sync-source-{}-{}.zip'.format(label, stamp))
    try:
        result = build_package(ROOT, output, args.include_private_config)
    except Exception as error:
        # Configuration parse errors must not expose a saved password or seed.
        print('打包失败（{}），请检查文件、同步锁和输出位置。'.format(type(error).__name__))
        return 1
    print('部署包：' + str(result))
    print('包含私人配置：' + ('是' if args.include_private_config else '否'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
