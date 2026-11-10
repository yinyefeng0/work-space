# -*- coding: utf-8 -*-
"""Packaging checks use dummy credentials and temporary fixtures only."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import package_release as release
import web_login_upload as app


class PackagingTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='demo-package-test-')
        self.root = Path(self.temporary.name)
        for name in release.FILES:
            (self.root / name).write_bytes(b'fixture source file')
        config = {'ServerUrl': app.SERVER, 'SourcePath': str(self.root), 'RemoteParent': '/test',
                  'RemoteFolderName': 'backup', 'IntervalMinutes': 1, 'TimeoutSeconds': 10,
                  'Username': 'dummy-user', 'Password': 'dummy-password', 'TotpSecret': 'JBSWY3DPEHPK3PXP',
                  'AutoLogin': True, 'UnrecognizedSecret': 'extra-secret-must-not-copy'}
        config.update({'UploadAsZip': True, 'ArchiveNamePrefix': 'custom-backup', 'QuietSeconds': 300})
        for name in ('config.json', 'config.example.json'):
            (self.root / name).write_text(json.dumps(config), encoding='utf-8')
        runtime = self.root / '.runtime'
        runtime.mkdir()
        (runtime / 'web-state.json').write_text(json.dumps({'scope': 'local|dav|remote', 'files': {}}), encoding='utf-8')
        for name in ('web-session.bin', 'credential.xml', 'web-sync.log', 'sync.lock'):
            (runtime / name).write_bytes(b'machine-only-material')
        (self.root / 'tests' / '.work').mkdir(parents=True)
        (self.root / 'tests' / 'test_example.py').write_bytes(b'public test')
        (self.root / 'tests' / '.work' / 'private.txt').write_bytes(b'private temporary data')

    def tearDown(self):
        self.temporary.cleanup()

    def read_package(self, private=False):
        output = self.root / 'dist' / ('private.zip' if private else 'clean.zip')
        release.build_package(self.root, output, private)
        with zipfile.ZipFile(str(output)) as archive:
            self.assertIsNone(archive.testzip())
            content = {name[len('demo-fileshare-sync/'):]: archive.read(name) for name in archive.namelist()}
        return output, content

    def test_default_package_redacts_credentials_and_template(self):
        _, content = self.read_package()
        for name in ('config.json', 'config.example.json'):
            config = json.loads(content[name].decode('utf-8'))
            self.assertFalse(config['AutoLogin'])
            self.assertEqual((config['Username'], config['Password'], config['TotpSecret']), ('', '', ''))
            self.assertNotIn('UnrecognizedSecret', config)
        self.assertFalse(json.loads(content['PACKAGE-MANIFEST.json'])['IncludesPrivateConfig'])

    def test_private_package_keeps_requested_config_but_not_machine_sessions(self):
        _, content = self.read_package(True)
        config = json.loads(content['config.json'])
        self.assertEqual(config['Password'], 'dummy-password')
        self.assertEqual(config['TotpSecret'], 'JBSWY3DPEHPK3PXP')
        self.assertTrue(config['AutoLogin'])
        self.assertTrue(config['UploadAsZip'])
        self.assertEqual(config['ArchiveNamePrefix'], 'custom-backup')
        self.assertEqual(config['QuietSeconds'], 300)
        self.assertTrue(json.loads(content['PACKAGE-MANIFEST.json'])['IncludesPrivateConfig'])
        runtime = [name for name in content if name.startswith('.runtime/')]
        self.assertEqual(runtime, ['.runtime/web-state.json'])
        self.assertIn('tests/test_example.py', content)
        self.assertFalse(any('.work' in name for name in content))
        self.assertNotIn(b'machine-only-material', b''.join(content.values()))
        self.assertNotIn('UnrecognizedSecret', json.loads(content['config.json']))
        self.assertEqual(json.loads(content['config.example.json'])['Password'], '')

    def test_manifest_and_zip_checksum_match(self):
        output, content = self.read_package()
        manifest = json.loads(content['PACKAGE-MANIFEST.json'])
        for name, metadata in manifest['Files'].items():
            self.assertEqual(metadata['SHA256'], hashlib.sha256(content[name]).hexdigest())
            self.assertEqual(metadata['Bytes'], len(content[name]))
        expected = output.with_name(output.name + '.sha256').read_text(encoding='ascii').split()[0]
        self.assertEqual(expected, hashlib.sha256(output.read_bytes()).hexdigest())

    def test_existing_package_is_not_overwritten(self):
        output, _ = self.read_package()
        with self.assertRaises(FileExistsError):
            release.build_package(self.root, output)


if __name__ == '__main__':
    unittest.main(verbosity=2)
