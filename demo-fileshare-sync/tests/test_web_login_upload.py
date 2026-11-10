"""Contract tests use a fake CAS/Nextcloud transport; no company login or upload."""
import http.cookiejar
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit, unquote
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import web_login_upload as web


def cookie(domain, name, value):
    return http.cookiejar.Cookie(0, name, value, None, False, domain, False, False,
        '/', True, True, None, True, None, None, {})


class Response(io.BytesIO):
    def __init__(self, body=b'', code=200, url=web.SERVER, headers=None):
        super().__init__(body)
        self.code = code
        self.url = url
        self.headers = headers or {}


class FakeSite:
    def __init__(self, client):
        self.client = client
        self.calls = []
        self.expired = False
        self.bad_login = False
        self.files = {}
        self.directories = {'/目标/OGSM'}
        self.post_fields = None
        self.failure_name = None
        self.expire_on_put = False
        self.user_attribute = False
        self.require_totp = False
        self.reject_totp = False
        self.totp_fields = None
        self.expected_totp = None

    def totp_response(self):
        self.client.cookies.set_cookie(cookie('logincas.tp-link.com', 'CAS_FLOW', 'totp-stage'))
        form = b'<form action="/login" method="post"><input type="submit" name="_eventId_submit" value="Login"><input type="text" name="token"><input type="hidden" name="execution" value="totp-execution"><input type="hidden" name="geolocation" value=""></form>'
        return Response(form, url='https://logincas.tp-link.com:8443/login?service=fileshare-service')

    def authenticated_response(self):
        self.expired = False
        self.client.cookies.set_cookie(cookie('logincas.tp-link.com', 'TGC', 'broad-sso-secret'))
        self.client.cookies.set_cookie(cookie('fileshare-sz.tp-link.com', 'oc_test', 'session-secret'))
        return Response(b'logged in', url=web.SERVER + '/index.php/apps/files/')

    def logged_in(self):
        return not self.expired and any(c.name == 'oc_test' and c.value == 'session-secret'
                                       for c in self.client.cookies)

    def open(self, request, timeout):
        path = urlsplit(request.full_url).path
        method = request.get_method()
        self.calls.append((method, path))
        if path == '/index.php/login':
            if self.require_totp and any(c.name == 'CAS_FLOW' for c in self.client.cookies):
                return self.totp_response()
            form = b'<form action="login" method="post"><input name="username"><input type="password" name="password"><input type="hidden" name="execution" value="one-use-token"><input type="hidden" name="_eventId" value="submit"></form>'
            return Response(form, url='https://logincas.tp-link.com:8443/login?service=fileshare-service')
        if path == '/login' and method == 'POST':
            submitted = parse_qs(request.data.decode('utf-8'))
            assert parse_qs(urlsplit(request.full_url).query)['service'] == ['fileshare-service']
            if 'token' in submitted:
                assert any(c.name == 'CAS_FLOW' and c.value == 'totp-stage' for c in self.client.cookies)
                assert submitted['execution'] == ['totp-execution']
                assert '_eventId_submit' in submitted
                assert 'password' not in submitted and 'username' not in submitted
                self.totp_fields = submitted
                if self.reject_totp or (self.expected_totp and submitted['token'] != [self.expected_totp]):
                    return self.totp_response()
                return self.authenticated_response()
            self.post_fields = submitted
            assert self.post_fields['execution'] == ['one-use-token']
            if not self.bad_login:
                if self.require_totp:
                    return self.totp_response()
                return self.authenticated_response()
            return Response(b'login rejected', url='https://logincas.tp-link.com:8443/login')
        if path == '/index.php/apps/files/':
            if not self.logged_in():
                return Response(b'<form>login</form>', url='https://logincas.tp-link.com:8443/login')
            user = ' data-user="actual-uid"' if self.user_attribute else ''
            return Response(('<head data-requesttoken="csrf-token"{}></head>'.format(user)).encode('utf-8'))
        if path == '/ocs/v2.php/cloud/user':
            assert request.get_header('Requesttoken') == 'csrf-token'
            return Response(json.dumps({'ocs': {'meta': {'statuscode': 200}, 'data': {'id': 'actual-uid'}}}).encode('utf-8'))
        if path.startswith('/remote.php/dav/files/actual-uid/'):
            if method == 'PUT' and self.expire_on_put:
                self.expire_on_put = False
                self.expired = True
            if not self.logged_in():
                return Response(b'', code=401)
            assert request.get_header('Requesttoken') == 'csrf-token'
            relative = unquote(path[len('/remote.php/dav/files/actual-uid'):])
            if relative.endswith('/' + str(self.failure_name)):
                return Response(b'not allowed', code=403)
            if method == 'PROPFIND':
                if relative not in self.files and relative not in self.directories:
                    return Response(code=404)
                directory = relative in self.directories
                data = self.files.get(relative, b'')
                tag = self.etag(data)
                xml = '<d:multistatus xmlns:d="DAV:"><d:response><d:propstat><d:prop><d:resourcetype>{}</d:resourcetype><d:getetag>{}</d:getetag><d:getcontentlength>{}</d:getcontentlength></d:prop><d:status>HTTP/1.1 200 OK</d:status></d:propstat></d:response></d:multistatus>'.format('<d:collection/>' if directory else '', escape(tag), len(data))
                return Response(xml.encode('utf-8'), code=207)
            if method == 'MKCOL':
                self.directories.add(relative)
                return Response(code=201)
            if method == 'PUT':
                assert hasattr(request.data, 'read'), 'Upload must stream instead of loading the entire file'
                data = request.data.read()
                assert len(data) == int(request.get_header('Content-length'))
                if relative in self.files:
                    assert request.get_header('If-match') == self.etag(self.files[relative])
                else:
                    assert request.get_header('If-none-match') == '*'
                self.files[relative] = data
                return Response(code=201, headers={'ETag': self.etag(data)})
        raise AssertionError('Unexpected request: ' + method + ' ' + path)

    @staticmethod
    def etag(data):
        import hashlib
        return '"' + hashlib.sha256(data).hexdigest() + '"'


@unittest.skipUnless(os.name == 'nt', 'Saved session uses Windows DPAPI')
class WebLoginTests(unittest.TestCase):
    def setUp(self):
        self.output = patch('builtins.print')
        self.output.start()
        self.temporary = tempfile.TemporaryDirectory(prefix='demo-web-test-')
        self.root = Path(self.temporary.name)
        source = self.root / 'source'
        source.mkdir()
        config = {'ServerUrl': web.SERVER, 'SourcePath': str(source), 'RemoteParent': '/目标/OGSM',
                  'RemoteFolderName': 'demo', 'IntervalMinutes': 1, 'TimeoutSeconds': 10, 'QuietSeconds': 0}
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        self.client = web.WebSync(self.root)
        self.site = FakeSite(self.client)
        self.client.opener = self.client.direct = self.site
        self.source = source

    def tearDown(self):
        self.output.stop()
        self.temporary.cleanup()

    def login(self):
        with patch('builtins.input', return_value='test@example.com'), patch('getpass.getpass', return_value='dummy-password'):
            self.client.login()

    def test_login_preserves_cas_fields_and_discards_broad_sso_cookie(self):
        self.login()
        self.assertEqual(self.site.post_fields['username'], ['test@example.com'])
        self.assertEqual(self.site.post_fields['password'], ['dummy-password'])
        self.assertEqual(self.client.user_id, 'actual-uid')
        self.assertEqual([c.name for c in self.client.cookies], ['oc_test'])
        saved = (self.client.runtime / 'web-session.bin').read_bytes()
        self.assertNotIn(b'session-secret', saved)
        plain = web.protect(saved, decrypt=True)
        self.assertNotIn(b'dummy-password', plain)
        self.assertNotIn(b'broad-sso-secret', plain)
        self.assertIn(b'session-secret', plain)
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))

    def test_bad_login_submits_only_once_and_does_not_save_session(self):
        self.site.bad_login = True
        with self.assertRaises(web.LoginRequired):
            self.login()
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 1)
        self.assertFalse((self.client.runtime / 'web-session.bin').exists())

    def test_saved_session_round_trip(self):
        self.login()
        self.client.cookies.clear()
        self.client.load_session()
        self.assertTrue(self.site.logged_in())
        self.assertEqual(self.client.token, 'csrf-token')

    def upload_job(self, zipped=False, quiet=0, mode='upload_all', target='/目标/OGSM/demo'):
        job = self.mapping(mode=mode, target=target)
        job.update({'UploadAsZip': zipped, 'QuietSeconds': quiet})
        self.set_jobs([job])
        self.login()

    def zip_members(self, name):
        import zipfile
        with zipfile.ZipFile(io.BytesIO(self.site.files[name])) as archive:
            return {item: archive.read(item) for item in archive.namelist()}

    def test_quiet_period_resets_on_changes_and_uploads_only_after_five_minutes(self):
        self.upload_job(quiet=300)
        file = self.source / 'file.txt'
        file.write_bytes(b'first')
        for moment in (1000, 1299):
            with patch('time.time', return_value=moment):
                self.assertEqual(self.client.once(), (0, 0))
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))
        file.write_bytes(b'continued editing')
        for moment in (1300, 1599):
            with patch('time.time', return_value=moment):
                self.assertEqual(self.client.once(), (0, 0))
        with patch('time.time', return_value=1600):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(self.site.files['/目标/OGSM/demo/file.txt'], b'continued editing')

    def test_quiet_timer_survives_restart_and_handles_clock_rollback(self):
        self.upload_job(quiet=300)
        (self.source / 'file.txt').write_bytes(b'file')
        with patch('time.time', return_value=1000):
            self.client.once()
        fresh = web.WebSync(self.root)
        self.site.client = fresh
        fresh.opener = fresh.direct = self.site
        for moment in (900, 1199):
            with patch('time.time', return_value=moment):
                self.assertEqual(fresh.once(), (0, 0))
        with patch('time.time', return_value=1200):
            self.assertEqual(fresh.once(), (1, 0))

    def test_manual_menu_uploads_enabled_jobs_immediately_without_changing_auto_wait(self):
        files = self.mapping(target='/目标/OGSM/files')
        zipped = self.mapping(target='/目标/OGSM/zipped')
        zipped['UploadAsZip'] = True
        disabled = self.mapping(target='/目标/OGSM/disabled', enabled=False)
        for job in (files, zipped, disabled):
            job['QuietSeconds'] = 300
        self.set_jobs([files, zipped, disabled])
        self.login()
        path = self.source / 'file.txt'
        path.write_bytes(b'first')
        config_before = (self.root / 'config.json').read_bytes()
        with patch('time.time', return_value=1000), patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            with patch('builtins.input', side_effect=['3', '0']):
                self.client.menu()
            self.assertEqual(self.client.once(skip_wait=True), (0, 2))
        self.assertEqual(set(self.site.files), {
            '/目标/OGSM/files/file.txt', '/目标/OGSM/zipped/demo_20261109_183025.zip'})
        self.assertEqual(self.zip_members('/目标/OGSM/zipped/demo_20261109_183025.zip')['source/file.txt'], b'first')
        self.assertEqual((self.root / 'config.json').read_bytes(), config_before)
        path.write_bytes(b'next batch')
        for moment in (1001, 1300):
            with patch('time.time', return_value=moment):
                self.assertEqual(self.client.once(), (0, 0))
        self.assertEqual(self.site.files['/目标/OGSM/files/file.txt'], b'first')
        with patch('time.time', return_value=1301):
            self.assertEqual(self.client.once(), (2, 0))
        self.assertEqual(self.site.files['/目标/OGSM/files/file.txt'], b'next batch')

    def test_manual_update_preserves_initial_skip_and_uploads_later_zip_changes(self):
        self.upload_job(zipped=True, quiet=300, mode='skip_existing')
        (self.source / 'old.txt').write_bytes(b'old')
        self.assertEqual(self.client.once(skip_wait=True), (0, 1))
        self.assertEqual(self.site.files, {})
        (self.source / 'new.txt').write_bytes(b'new')
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(skip_wait=True), (1, 0))
        members = self.zip_members('/目标/OGSM/demo/demo_20261109_183025.zip')
        self.assertEqual(members['source/old.txt'], b'old')
        self.assertEqual(members['source/new.txt'], b'new')

    def test_manual_update_still_defers_if_source_changes_during_compression(self):
        self.upload_job(zipped=True, quiet=300)
        path = self.source / 'file.txt'
        path.write_bytes(b'initial')
        original = self.client.write_snapshot_zip
        def mutate(job, entries, hashes, zipped):
            original(job, entries, hashes, zipped)
            path.write_bytes(b'continued editing')
        with patch.object(self.client, 'write_snapshot_zip', side_effect=mutate):
            self.assertEqual(self.client.once(skip_wait=True), (0, 0))
        self.assertEqual(self.site.files, {})
        snapshot = next(iter(web.load_sync_state(self.client.runtime / 'web-state.json')['jobs'].values()))
        self.assertFalse(snapshot['initialized'])

    def test_cli_skip_wait_uploads_now_while_plain_once_waits(self):
        self.upload_job(quiet=300)
        (self.source / 'file.txt').write_bytes(b'content')
        with patch.object(web, 'WebSync', return_value=self.client), patch('time.time', return_value=1000):
            with patch('sys.argv', ['web_login_upload.py', '--once']):
                self.assertEqual(web.main(), 0)
            self.assertEqual(self.site.files, {})
            with patch('sys.argv', ['web_login_upload.py', '--once', '--skip-wait']):
                self.assertEqual(web.main(), 0)
        self.assertEqual(self.site.files['/目标/OGSM/demo/file.txt'], b'content')

    def test_waiting_job_does_not_block_ready_job(self):
        waiting = self.mapping(target='/目标/OGSM/waiting')
        waiting['QuietSeconds'] = 300
        ready = self.mapping(target='/目标/OGSM/ready')
        ready['QuietSeconds'] = 0
        self.set_jobs([waiting, ready])
        self.login()
        (self.source / 'file.txt').write_bytes(b'file')
        with patch('time.time', return_value=1000):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(set(self.site.files), {'/目标/OGSM/ready/file.txt'})

    def test_zip_contains_entire_directory_and_preserves_same_second_history(self):
        self.upload_job(zipped=True)
        (self.source / 'a.txt').write_bytes(b'first')
        (self.source / '报告.txt').write_bytes(b'report')
        (self.source / 'empty').mkdir()
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
            first = '/目标/OGSM/demo/demo_20261109_183025.zip'
            members = self.zip_members(first)
            self.assertEqual(members['source/a.txt'], b'first')
            self.assertEqual(members['source/报告.txt'], b'report')
            self.assertIn('source/empty/', members)
            self.assertEqual(self.client.once(), (0, 2))
            (self.source / 'a.txt').write_bytes(b'changed')
            self.assertEqual(self.client.once(), (1, 0))
        second = '/目标/OGSM/demo/demo_20261109_183025_002.zip'
        self.assertEqual(self.zip_members(first)['source/a.txt'], b'first')
        self.assertEqual(self.zip_members(second)['source/a.txt'], b'changed')
        self.assertEqual(self.zip_members(second)['source/报告.txt'], b'report')
        self.assertEqual(len(self.site.files), 2)

    def test_zip_skip_initial_still_packages_whole_folder_when_new_file_arrives(self):
        self.upload_job(zipped=True, mode='skip_existing')
        (self.source / 'old.txt').write_bytes(b'old')
        self.assertEqual(self.client.once(), (0, 1))
        self.assertEqual(self.site.files, {})
        (self.source / 'new.txt').write_bytes(b'new')
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
        members = self.zip_members('/目标/OGSM/demo/demo_20261109_183025.zip')
        self.assertEqual(members['source/old.txt'], b'old')
        self.assertEqual(members['source/new.txt'], b'new')

    def test_zip_records_deletions_without_deleting_previous_archives(self):
        self.upload_job(zipped=True)
        file = self.source / 'delete.txt'
        file.write_bytes(b'old')
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.client.once()
            file.unlink()
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(len(self.site.files), 2)
        self.assertNotIn('source/delete.txt', self.zip_members('/目标/OGSM/demo/demo_20261109_183025_002.zip'))
        self.assertFalse(any(method == 'DELETE' for method, _ in self.site.calls))

    def test_source_changed_while_compressing_defers_and_cleans_temporary_zip(self):
        self.upload_job(zipped=True, quiet=300)
        file = self.source / 'file.txt'
        file.write_bytes(b'initial')
        with patch('time.time', return_value=1000):
            self.client.once()
        original = self.client.write_snapshot_zip
        temporary_paths = []
        def mutate(job, entries, hashes, path):
            original(job, entries, hashes, path)
            temporary_paths.append(path)
            file.write_bytes(b'continued editing')
        with patch('time.time', return_value=1300), patch.object(self.client, 'write_snapshot_zip', side_effect=mutate):
            self.assertEqual(self.client.once(), (0, 0))
        self.assertFalse(any(path.exists() for path in temporary_paths))
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))
        with patch('time.time', return_value=1599):
            self.assertEqual(self.client.once(), (0, 0))
        with patch('time.time', return_value=1600):
            self.assertEqual(self.client.once(), (1, 0))

    def test_failed_zip_upload_does_not_advance_state(self):
        self.upload_job(zipped=True)
        (self.source / 'file.txt').write_bytes(b'data')
        original = self.site.open
        def fail_put(request, timeout):
            if request.get_method() == 'PUT':
                return Response(code=503)
            return original(request, timeout)
        with patch.object(self.site, 'open', side_effect=fail_put):
            with self.assertRaises(web.SyncError):
                self.client.once()
        snapshot = next(iter(web.load_sync_state(self.client.runtime / 'web-state.json')['jobs'].values()))
        self.assertFalse(snapshot['initialized'])
        self.assertNotIn('last_archive', snapshot)
        self.assertEqual(self.client.once(), (1, 0))

    def test_job_manager_sets_zip_and_quiet_period(self):
        with patch('builtins.input', side_effect=['7', '1', '2', '300', '0']):
            self.client.manage_jobs()
        job = web.sync_jobs(web.read_config(self.root))[0]
        self.assertTrue(job['UploadAsZip'])
        self.assertEqual(job['QuietSeconds'], 300)
        self.assertEqual(self.site.calls, [])

    def test_job_manager_saves_custom_archive_prefix_and_upload_uses_it(self):
        self.upload_job(zipped=True)
        with patch('builtins.input', side_effect=['8', '1', '项目备份', '0']):
            self.client.manage_jobs()
        job = web.sync_jobs(web.read_config(self.root))[0]
        self.assertEqual(job['ArchiveNamePrefix'], '项目备份')
        (self.source / 'a.txt').write_bytes(b'content')
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
        members = self.zip_members('/目标/OGSM/demo/项目备份_20261109_183025.zip')
        self.assertEqual(members['source/a.txt'], b'content')

    def test_skip_baseline_also_waits_until_directory_is_quiet(self):
        self.upload_job(zipped=True, quiet=300, mode='skip_existing')
        (self.source / 'old.txt').write_bytes(b'old')
        with patch('time.time', return_value=1000):
            self.assertEqual(self.client.once(), (0, 0))
        state = web.load_sync_state(self.client.runtime / 'web-state.json')
        self.assertFalse(next(iter(state['jobs'].values()))['initialized'])
        with patch('time.time', return_value=1300):
            self.assertEqual(self.client.once(), (0, 1))
        self.assertEqual(self.site.files, {})

    def test_empty_folder_can_be_uploaded_as_zip(self):
        self.upload_job(zipped=True)
        with patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
            self.assertEqual(self.client.once(), (0, 0))
        self.assertEqual(self.zip_members('/目标/OGSM/demo/demo_20261109_183025.zip'), {'source/': b''})

    def test_changes_during_zip_upload_remain_pending_for_next_quiet_window(self):
        self.upload_job(zipped=True, quiet=300)
        file = self.source / 'file.txt'
        file.write_bytes(b'first batch')
        with patch('time.time', return_value=1000):
            self.client.once()
        original = self.site.open
        def edit_after_upload(request, timeout):
            response = original(request, timeout)
            if request.get_method() == 'PUT':
                file.write_bytes(b'next batch')
            return response
        with patch('time.time', return_value=1300), patch.object(self.site, 'open', side_effect=edit_after_upload), patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(self.zip_members('/目标/OGSM/demo/demo_20261109_183025.zip')['source/file.txt'], b'first batch')
        for moment in (1360, 1659):
            with patch('time.time', return_value=moment):
                self.assertEqual(self.client.once(), (0, 0))
        with patch('time.time', return_value=1660), patch.object(web, 'archive_timestamp', return_value='20261109_183025'):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(self.zip_members('/目标/OGSM/demo/demo_20261109_183025_002.zip')['source/file.txt'], b'next batch')

    def set_jobs(self, jobs):
        config = web.read_config(self.root)
        config['SyncJobs'] = jobs
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        self.client.config = config

    def mapping(self, source=None, target='/目标/OGSM/demo', mode='upload_all', enabled=True):
        return {'SourcePath': str(source or self.source), 'RemotePath': target,
                'InitialSync': mode, 'Enabled': enabled}

    def test_multiple_folders_have_independent_states_and_targets(self):
        second = self.root / 'second'
        second.mkdir()
        (self.source / 'same.txt').write_bytes(b'first')
        (second / 'same.txt').write_bytes(b'second')
        jobs = [self.mapping(target='/目标/OGSM/A'), self.mapping(second, '/目标/OGSM/B')]
        self.set_jobs(jobs)
        self.login()
        self.assertEqual(self.client.once(), (2, 0))
        self.assertEqual(self.site.files['/目标/OGSM/A/same.txt'], b'first')
        self.assertEqual(self.site.files['/目标/OGSM/B/same.txt'], b'second')
        self.set_jobs(list(reversed(jobs)))
        self.assertEqual(self.client.once(), (0, 2))
        state = web.load_sync_state(self.client.runtime / 'web-state.json')
        self.assertEqual(len(state['jobs']), 2)

    def test_skip_initial_records_all_files_without_remote_writes(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        for index in range(200):
            (self.source / ('old%d.txt' % index)).write_bytes(b'old')
        self.assertEqual(self.client.once(), (0, 200))
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))
        self.assertEqual(self.site.files, {})
        self.assertEqual(self.client.once(), (0, 200))
        (self.source / 'new.txt').write_bytes(b'new')
        self.assertEqual(self.client.once(), (1, 200))
        self.assertEqual(set(self.site.files), {'/目标/OGSM/demo/new.txt'})

    def test_empty_folder_baseline_does_not_skip_later_new_files(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        self.assertEqual(self.client.once(), (0, 0))
        (self.source / 'new.txt').write_bytes(b'new')
        self.assertEqual(self.client.once(), (1, 0))

    def test_manager_rebaseline_requires_confirmation(self):
        self.login()
        (self.source / 'old.txt').write_bytes(b'old')
        with patch('builtins.input', side_effect=['6', '1', 'no', '0']):
            self.client.manage_jobs()
        self.assertFalse((self.client.runtime / 'web-state.json').exists())
        with patch('builtins.input', side_effect=['6', '1', 'YES', '0']):
            self.client.manage_jobs()
        self.assertEqual(self.client.once(), (0, 1))
        self.assertEqual(self.site.files, {})

    def test_baseline_survives_restart_and_skips_remote_queries_for_old_files(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        (self.source / 'old.txt').write_bytes(b'unchanged')
        self.client.once()
        fresh = web.WebSync(self.root)
        self.site.client = fresh
        fresh.opener = fresh.direct = self.site
        count = len(self.site.calls)
        self.assertEqual(fresh.once(), (0, 1))
        self.assertFalse(any(method == 'PROPFIND' and path.endswith('/old.txt') for method, path in self.site.calls[count:]))
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls[count:]))

    def test_changes_after_baseline_upload_and_new_nested_paths_are_created(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        old = self.source / 'old.txt'
        old.write_bytes(b'AAAA')
        self.client.once()
        before = old.stat()
        old.write_bytes(b'BBBB')
        os.utime(str(old), ns=(before.st_atime_ns, before.st_mtime_ns))
        nested = self.source / 'new' / 'nested'
        nested.mkdir(parents=True)
        (nested / 'new.txt').write_bytes(b'new')
        self.assertEqual(self.client.once(), (2, 0))
        self.assertEqual(self.site.files['/目标/OGSM/demo/old.txt'], b'BBBB')
        self.assertEqual(self.site.files['/目标/OGSM/demo/new/nested/new.txt'], b'new')
        self.assertEqual(self.client.once(), (0, 2))

    def test_deleted_then_recreated_baseline_file_is_new(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        path = self.source / 'file.txt'
        path.write_bytes(b'old')
        self.client.once()
        path.unlink()
        self.assertEqual(self.client.once(), (0, 0))
        path.write_bytes(b'old')
        self.assertEqual(self.client.once(), (1, 0))
        self.assertIn('/目标/OGSM/demo/file.txt', self.site.files)

    def test_each_mapping_has_its_own_initial_policy(self):
        second = self.root / 'second'
        second.mkdir()
        (self.source / 'file.txt').write_bytes(b'first')
        (second / 'file.txt').write_bytes(b'second')
        self.set_jobs([self.mapping(target='/目标/OGSM/full'), self.mapping(second, '/目标/OGSM/later', 'skip_existing')])
        self.login()
        self.assertEqual(self.client.once(), (1, 1))
        self.assertEqual(set(self.site.files), {'/目标/OGSM/full/file.txt'})
        (second / 'new.txt').write_bytes(b'new')
        self.assertEqual(self.client.once(), (1, 2))
        self.assertIn('/目标/OGSM/later/new.txt', self.site.files)

    def test_one_unavailable_mapping_does_not_block_others(self):
        self.set_jobs([self.mapping(self.root / 'missing', '/目标/OGSM/missing'), self.mapping(target='/目标/OGSM/healthy')])
        self.login()
        (self.source / 'file.txt').write_bytes(b'contents')
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertIn('/目标/OGSM/healthy/file.txt', self.site.files)

    def test_one_invalid_cloud_parent_does_not_block_others(self):
        self.login()
        self.set_jobs([self.mapping(target='/missing/backup'), self.mapping(target='/目标/OGSM/healthy')])
        (self.source / 'file.txt').write_bytes(b'contents')
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertIn('/目标/OGSM/healthy/file.txt', self.site.files)

    def test_disabled_or_empty_jobs_do_not_contact_server(self):
        for jobs in ([], [self.mapping(enabled=False)]):
            self.set_jobs(jobs)
            self.assertEqual(self.client.once(), (0, 0))
        self.assertEqual(self.site.calls, [])

    def test_legacy_state_migrates_without_reupload(self):
        self.login()
        (self.source / 'file.txt').write_bytes(b'contents')
        self.client.once()
        path = self.client.runtime / 'web-state.json'
        current = json.loads(path.read_text(encoding='utf-8'))
        first = next(iter(current['jobs'].values()))
        path.write_text(json.dumps({'scope': first['scope'], 'files': first['files']}), encoding='utf-8')
        self.assertEqual(self.client.once(), (0, 1))
        self.assertEqual(web.load_sync_state(path)['version'], 2)

    def test_failed_baseline_is_not_committed(self):
        self.set_jobs([self.mapping(mode='skip_existing')])
        self.login()
        (self.source / 'file.txt').write_bytes(b'contents')
        with patch.object(web, 'digest', side_effect=OSError('file busy')):
            with self.assertRaises(web.SyncError):
                self.client.once()
        self.assertEqual(web.load_sync_state(self.client.runtime / 'web-state.json')['jobs'], {})
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))
        self.assertEqual(self.client.once(), (0, 1))

    def test_explicit_rebaseline_skips_pending_changes(self):
        self.login()
        path = self.source / 'file.txt'
        path.write_bytes(b'initial')
        self.client.once()
        path.write_bytes(b'pending')
        count = len(self.site.calls)
        self.client.baseline_job(0)
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls[count:]))
        self.assertEqual(self.client.once(), (0, 1))
        self.assertEqual(self.site.files['/目标/OGSM/demo/file.txt'], b'initial')
        path.write_bytes(b'later change')
        self.assertEqual(self.client.once(), (1, 0))

    def test_job_manager_preserves_original_mapping_and_can_add_skip_job(self):
        second = self.root / 'second'
        second.mkdir()
        with patch('builtins.input', side_effect=['1', str(second), '/目标/OGSM/second', '2', '0']):
            self.client.manage_jobs()
        jobs = web.sync_jobs(web.read_config(self.root))
        self.assertEqual(len(jobs), 2)
        self.assertEqual(jobs[0]['SourcePath'], str(self.source))
        self.assertEqual(jobs[1]['InitialSync'], 'skip_existing')
        self.assertEqual(self.site.calls, [])

    def test_manager_sets_initial_policy_and_cli_entry(self):
        with patch('builtins.input', side_effect=['5', '1', '2', '0']):
            self.client.manage_jobs()
        self.assertEqual(web.sync_jobs(web.read_config(self.root))[0]['InitialSync'], 'skip_existing')
        with patch.object(web, 'WebSync', return_value=self.client), patch('sys.argv', ['web_login_upload.py', '--manage-jobs']), patch('builtins.input', return_value='0'):
            self.assertEqual(web.main(), 0)

    def test_auth_failure_has_distinct_cli_exit_status(self):
        with patch.object(web, 'WebSync', return_value=self.client), patch('sys.argv', ['web_login_upload.py', '--once']), patch.object(self.client, 'once', side_effect=web.LoginRequired('login needed')):
            self.assertEqual(web.main(), 2)

    def test_duplicate_mapping_is_rejected_and_same_source_to_other_target_allowed(self):
        config = web.read_config(self.root)
        config['SyncJobs'] = [self.mapping(), self.mapping()]
        with self.assertRaises(web.SyncError):
            web.sync_jobs(config)
        config['SyncJobs'][1]['RemotePath'] = '/目标/OGSM/another'
        self.assertEqual(len(web.sync_jobs(config)), 2)

    def test_single_folder_editor_keeps_other_jobs(self):
        self.set_jobs([self.mapping(target='/目标/OGSM/first'), self.mapping(target='/目标/OGSM/second', mode='skip_existing')])
        with patch('builtins.input', side_effect=['', '/目标/OGSM/edited']):
            self.client.configure_folders()
        jobs = web.sync_jobs(web.read_config(self.root))
        self.assertEqual([job['RemotePath'] for job in jobs], ['/目标/OGSM/edited', '/目标/OGSM/second'])

    def enable_totp(self):
        config = web.read_config(self.root)
        config.update(web.totp_settings('JBSWY3DPEHPK3PXP'))
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        self.client.config = config

    def test_manual_totp_preserves_flow_and_does_not_save_code(self):
        self.site.require_totp = True
        self.site.expected_totp = '123456'
        with patch('builtins.input', return_value='test@example.com'), patch('getpass.getpass', side_effect=['dummy-password', '123456']):
            self.client.login()
        self.assertEqual(self.site.totp_fields['token'], ['123456'])
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 2)
        self.assertTrue(self.site.logged_in())
        self.assertEqual([c.name for c in self.client.cookies], ['oc_test'])
        self.assertNotIn(b'123456', web.protect((self.client.runtime / 'web-session.bin').read_bytes(), decrypt=True))
        self.assertNotIn('123456', (self.root / 'config.json').read_text(encoding='utf-8'))

    def test_saved_secret_completes_both_login_steps_without_prompt(self):
        self.enable_auto_login()
        self.enable_totp()
        self.site.require_totp = True
        settings = web.totp_settings('JBSWY3DPEHPK3PXP')
        self.site.expected_totp = web.generate_totp(settings, 1234567890)
        (self.source / 'file.txt').write_bytes(b'contents')
        with patch('time.time', return_value=1234567890), patch('builtins.input', side_effect=AssertionError('No prompt')), patch('getpass.getpass', side_effect=AssertionError('No prompt')), patch('sys.stdin.isatty', return_value=False):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 2)
        self.assertEqual(self.site.totp_fields['token'], [self.site.expected_totp])
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('AUTO_LOGIN_OK', log)
        self.assertNotIn('JBSWY3DPEHPK3PXP', log)
        self.assertNotIn(self.site.expected_totp, log)

    def test_unattended_totp_without_secret_is_reported_distinctly(self):
        self.enable_auto_login()
        self.site.require_totp = True
        with patch('sys.stdin.isatty', return_value=False), patch('getpass.getpass', side_effect=AssertionError('No prompt')):
            with self.assertRaises(web.SecondFactorRequired):
                self.client.once()
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 1)
        self.assertIsNone(self.site.totp_fields)
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('TOTP_REQUIRED', log)
        self.assertNotIn('AUTO_LOGIN_FAILED', log)

    def test_interactive_auto_login_can_ask_for_totp(self):
        self.enable_auto_login()
        self.site.require_totp = True
        with patch('sys.stdin.isatty', return_value=True), patch('getpass.getpass', return_value='123456') as prompt:
            self.client.once()
        prompt.assert_called_once()
        self.assertTrue(self.site.logged_in())

    def test_rejected_totp_stops_without_repeating_password_or_code(self):
        self.enable_auto_login()
        self.enable_totp()
        self.site.require_totp = self.site.reject_totp = True
        with patch('time.time', return_value=1234567890), patch('time.sleep') as sleep:
            with self.assertRaises(web.TotpRejected):
                self.client.watch()
            sleep.assert_not_called()
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 2)
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('TOTP_REJECTED', log)
        self.assertNotIn('AUTO_LOGIN_FAILED', log)

    def test_invalid_saved_totp_settings_are_not_reported_as_bad_password(self):
        self.enable_auto_login()
        config = web.read_config(self.root)
        config['TotpSecret'] = 'not-a-valid-base32-key!'
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        self.site.require_totp = True
        with self.assertRaises(web.SecondFactorRequired):
            self.client.once()
        self.assertIsNone(self.site.totp_fields)
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('TOTP_SETTINGS_ERROR', log)
        self.assertNotIn('AUTO_LOGIN_FAILED', log)

    def test_empty_or_malformed_manual_code_is_not_submitted(self):
        for code in ('', 'abc', '12345'):
            self.client.reset_session()
            self.site.require_totp = True
            count = len(self.site.calls)
            with self.subTest(code=code), patch('getpass.getpass', return_value=code):
                with self.assertRaises((web.SecondFactorRequired, web.TotpRejected)):
                    self.client.login('test', 'dummy-password')
            self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls[count:]), 1)

    def test_existing_totp_challenge_can_be_resumed(self):
        self.site.require_totp = True
        self.site.totp_response()
        with patch('getpass.getpass', return_value='123456'):
            self.client.login()
        self.assertTrue(self.site.logged_in())
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 1)
        self.assertIsNone(self.site.post_fields)

    def test_totp_settings_can_be_saved_and_cleared_without_network(self):
        with patch('getpass.getpass', return_value='jbsw y3dp ehpk 3pxp'):
            self.client.configure_totp()
        config = web.read_config(self.root)
        self.assertEqual(config['TotpSecret'], 'JBSWY3DPEHPK3PXP')
        self.assertEqual((config['TotpDigits'], config['TotpPeriod'], config['TotpAlgorithm']), (6, 30, 'SHA1'))
        self.client.forget_totp()
        self.assertEqual(web.read_config(self.root)['TotpSecret'], '')
        self.assertEqual(self.site.calls, [])

    def test_totp_menu_and_cli(self):
        with patch('builtins.input', side_effect=['8', '0']), patch('getpass.getpass', return_value='JBSWY3DPEHPK3PXP'):
            self.client.menu()
        self.assertTrue(web.read_config(self.root)['TotpSecret'])
        with patch.object(web, 'WebSync', return_value=self.client), patch('sys.argv', ['web_login_upload.py', '--forget-totp']):
            self.assertEqual(web.main(), 0)
        self.assertEqual(web.read_config(self.root)['TotpSecret'], '')

    def test_totp_waits_for_fresh_window_near_expiry(self):
        self.enable_totp()
        with patch('time.time', side_effect=[59.2, 60.3]), patch('time.sleep') as sleep:
            code = self.client.automatic_totp()
        self.assertAlmostEqual(sleep.call_args[0][0], 1.0)
        self.assertEqual(code, web.generate_totp(web.totp_settings('JBSWY3DPEHPK3PXP'), 60.3))

    def test_totp_does_not_reuse_same_window(self):
        self.enable_totp()
        with patch('time.time', side_effect=[120.0, 121.0, 150.1]), patch('time.sleep') as sleep:
            first = self.client.automatic_totp()
            second = self.client.automatic_totp()
        sleep.assert_called_once()
        settings = web.totp_settings('JBSWY3DPEHPK3PXP')
        self.assertEqual(first, web.generate_totp(settings, 120.0))
        self.assertEqual(second, web.generate_totp(settings, 150.1))

    def enable_auto_login(self):
        config = web.read_config(self.root)
        config.update({'AutoLogin': True, 'Username': 'test@example.com', 'Password': 'dummy-password'})
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')

    def test_save_login_verifies_and_writes_credentials_to_config(self):
        with patch('builtins.input', return_value='test@example.com'), patch('getpass.getpass', return_value='dummy-password'):
            self.client.configure_login()
        config = web.read_config(self.root)
        self.assertIs(config['AutoLogin'], True)
        self.assertEqual(config['Username'], 'test@example.com')
        self.assertEqual(config['Password'], 'dummy-password')
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))

    def test_invalid_credentials_are_not_saved(self):
        before = (self.root / 'config.json').read_bytes()
        self.site.bad_login = True
        with patch('builtins.input', return_value='bad-user'), patch('getpass.getpass', return_value='bad-password'):
            with self.assertRaises(web.LoginRequired):
                self.client.configure_login()
        self.assertEqual((self.root / 'config.json').read_bytes(), before)

    def test_configure_credentials_validates_even_when_old_session_is_valid(self):
        self.login()
        self.site.bad_login = True
        with patch('builtins.input', return_value='another-user'), patch('getpass.getpass', return_value='bad-password'):
            with self.assertRaises(web.LoginRequired):
                self.client.configure_login()
        self.assertNotIn('Password', web.read_config(self.root))

    def test_expired_cookie_auto_login_continues_upload_without_prompt(self):
        self.login()
        self.enable_auto_login()
        self.site.expired = True
        (self.source / 'file.txt').write_bytes(b'contents')
        count = len(self.site.calls)
        with patch('builtins.input', side_effect=AssertionError('No interactive prompt')), patch('getpass.getpass', side_effect=AssertionError('No password prompt')):
            self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls[count:]), 1)
        self.assertIn('/目标/OGSM/demo/file.txt', self.site.files)
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('AUTO_LOGIN_OK', log)
        self.assertNotIn('dummy-password', log)
        self.assertNotIn('test@example.com', log)

    def test_manual_skip_wait_is_preserved_after_automatic_relogin(self):
        self.upload_job(quiet=300)
        self.enable_auto_login()
        self.site.expired = True
        (self.source / 'file.txt').write_bytes(b'content')
        count = len(self.site.calls)
        with patch('builtins.input', side_effect=AssertionError('No interactive prompt')):
            self.assertEqual(self.client.once(skip_wait=True), (1, 0))
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls[count:]), 1)
        self.assertEqual(self.site.files['/目标/OGSM/demo/file.txt'], b'content')

    def test_missing_session_can_auto_login_from_config(self):
        self.enable_auto_login()
        (self.source / 'file.txt').write_bytes(b'contents')
        self.assertEqual(self.client.once(), (1, 0))
        self.assertTrue((self.client.runtime / 'web-session.bin').exists())

    def test_healthy_cookie_does_not_resubmit_saved_password(self):
        self.login()
        self.enable_auto_login()
        count = len(self.site.calls)
        self.client.once()
        self.assertFalse(any(method == 'POST' for method, _ in self.site.calls[count:]))

    def test_unreadable_cookie_file_can_auto_login(self):
        self.enable_auto_login()
        (self.client.runtime / 'web-session.bin').write_bytes(b'not a valid DPAPI blob')
        self.client.once()
        self.assertTrue(self.site.logged_in())
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 1)

    def test_captcha_stops_automatic_login_before_password_submission(self):
        self.enable_auto_login()
        page = web.PageParser()
        page.feed('<form method="post" action="login"><input name="username"><input name="password" type="password"><input name="captcha" type="text"></form>')
        with patch.object(self.client, 'page', return_value=(page, 'https://logincas.tp-link.com:8443/login?service=x')):
            with self.assertRaises(web.LoginRequired):
                self.client.once()
        self.assertFalse(any(method == 'POST' for method, _ in self.site.calls))

    def test_expiry_during_put_reauthenticates_and_rechecks_files(self):
        self.login()
        self.enable_auto_login()
        (self.source / 'a.txt').write_bytes(b'first')
        (self.source / 'b.txt').write_bytes(b'second')
        self.site.expire_on_put = True
        count = len(self.site.calls)
        self.assertEqual(self.client.once(), (2, 0))
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls[count:]), 1)
        self.assertEqual(len(self.site.files), 2)

    def test_wrong_saved_password_stops_watch_after_one_attempt(self):
        self.login()
        self.enable_auto_login()
        self.site.expired = True
        self.site.bad_login = True
        count = len(self.site.calls)
        with patch('time.sleep') as sleep, patch('getpass.getpass', side_effect=AssertionError('Must not prompt')):
            with self.assertRaises(web.LoginRequired):
                self.client.watch()
            sleep.assert_not_called()
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls[count:]), 1)
        self.assertFalse(any(method == 'PUT' for method, _ in self.site.calls[count:]))
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('AUTO_LOGIN_FAILED', log)
        self.assertNotIn('dummy-password', log)

    def test_second_auth_failure_does_not_cause_another_login(self):
        self.enable_auto_login()
        with patch.object(self.client, '_once', side_effect=[web.LoginRequired('expired'), web.LoginRequired('expired again')]):
            with self.assertRaises(web.LoginRequired):
                self.client.once()
        self.assertEqual(sum(method == 'POST' for method, _ in self.site.calls), 1)

    def test_403_permission_error_does_not_trigger_login(self):
        self.login()
        self.enable_auto_login()
        (self.source / 'no-access.txt').write_bytes(b'data')
        self.site.failure_name = 'no-access.txt'
        count = len(self.site.calls)
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertFalse(any(method == 'POST' for method, _ in self.site.calls[count:]))

    def test_check_can_renew_expired_session_without_upload(self):
        self.login()
        self.enable_auto_login()
        self.site.expired = True
        self.client.check_session()
        self.assertTrue(self.site.logged_in())
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls))

    def test_forget_login_disables_recovery_and_preserves_session(self):
        self.login()
        self.enable_auto_login()
        session = (self.client.runtime / 'web-session.bin').read_bytes()
        self.client.forget_login()
        config = web.read_config(self.root)
        self.assertEqual((config['AutoLogin'], config['Username'], config['Password']), (False, '', ''))
        self.assertEqual((self.client.runtime / 'web-session.bin').read_bytes(), session)

    def test_credentials_menu_and_cli_actions(self):
        with patch('builtins.input', side_effect=['6', 'test@example.com', '0']), patch('getpass.getpass', return_value='dummy-password'):
            self.client.menu()
        self.assertIs(web.read_config(self.root)['AutoLogin'], True)
        with patch.object(web, 'WebSync', return_value=self.client), patch('sys.argv', ['web_login_upload.py', '--forget-login']):
            self.assertEqual(web.main(), 0)
        self.assertFalse(web.read_config(self.root)['AutoLogin'])

    def test_head_user_id_needs_no_ocs_request(self):
        self.site.user_attribute = True
        self.login()
        self.assertFalse(any(path.startswith('/ocs/') for _, path in self.site.calls))

    def test_expired_session_stops_before_upload_without_password_submission(self):
        self.login()
        self.site.expired = True
        count = len(self.site.calls)
        (self.source / 'file.txt').write_text('x', encoding='utf-8')
        with self.assertRaises(web.LoginRequired):
            self.client.once()
        self.assertFalse(any(method != 'GET' for method, _ in self.site.calls[count:]))

    def test_watch_stops_on_expiry_without_sleeping_or_logging_in_again(self):
        self.login()
        self.site.expired = True
        with patch('time.sleep') as sleep:
            with self.assertRaises(web.LoginRequired):
                self.client.watch()
            sleep.assert_not_called()

    def test_session_save_rejects_parent_domain_cookie(self):
        self.login()
        self.client.cookies.set_cookie(cookie('.tp-link.com', 'TGC2', 'parent-domain-secret'))
        self.client.save_session()
        plain = web.protect((self.client.runtime / 'web-session.bin').read_bytes(), decrypt=True)
        self.assertNotIn(b'parent-domain-secret', plain)

    def test_incremental_upload_unicode_empty_directory_and_no_deletion(self):
        self.login()
        nested = self.source / '子目录 #+%'
        nested.mkdir()
        (nested / '空目录').mkdir()
        path = nested / '文件 & #+%.txt'
        path.write_bytes(b'AAAA')
        (self.source / 'zero.bin').write_bytes(b'')
        self.assertEqual(self.client.once(), (2, 0))
        remote = '/目标/OGSM/demo/子目录 #+%/文件 & #+%.txt'
        self.assertEqual(self.site.files[remote], b'AAAA')
        self.assertIn('/目标/OGSM/demo/子目录 #+%/空目录', self.site.directories)
        self.assertEqual(self.client.once(), (0, 2))
        before = path.stat()
        path.write_bytes(b'BBBB')
        os.utime(str(path), ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(self.client.once(), (1, 1))
        self.assertEqual(self.site.files[remote], b'BBBB')
        del self.site.files[remote]
        self.assertEqual(self.client.once(), (1, 1))
        path.unlink()
        self.client.once()
        self.assertIn(remote, self.site.files)
        self.assertFalse(any(method == 'DELETE' for method, _ in self.site.calls))

    def test_failed_file_is_not_marked_success_and_other_files_continue(self):
        self.login()
        (self.source / 'bad.txt').write_bytes(b'bad')
        (self.source / 'good.txt').write_bytes(b'good')
        self.site.failure_name = 'bad.txt'
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertIn('/目标/OGSM/demo/good.txt', self.site.files)
        state = json.loads((self.client.runtime / 'web-state.json').read_text(encoding='utf-8'))
        self.assertNotIn('bad.txt', next(iter(state['jobs'].values()))['files'])
        self.site.failure_name = None
        self.assertEqual(self.client.once(), (1, 1))

    def test_missing_source_does_not_make_remote_requests(self):
        config = web.read_config(self.root)
        config['SourcePath'] = str(self.root / 'missing')
        (self.root / 'config.json').write_text(json.dumps(config), encoding='utf-8')
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertEqual(self.site.calls, [])

    def test_folder_configuration_is_saved_without_login_or_upload(self):
        source = self.root / '自选 文件夹'
        source.mkdir()
        original = web.read_config(self.root)
        original['CustomOption'] = 'keep me'
        (self.root / 'config.json').write_text(json.dumps(original), encoding='utf-8')
        with patch('builtins.input', side_effect=['"' + str(source) + '"', '/目标/OGSM/自选备份']):
            self.client.configure_folders()
        saved = web.read_config(self.root)
        self.assertEqual(saved['SourcePath'], str(source))
        self.assertEqual(saved['RemoteParent'], '/目标/OGSM')
        self.assertEqual(saved['RemoteFolderName'], '自选备份')
        self.assertEqual(saved['CustomOption'], 'keep me')
        self.assertEqual(self.site.calls, [])

    def test_empty_inputs_keep_existing_paths(self):
        before = web.read_config(self.root)
        with patch('builtins.input', side_effect=['', '']):
            self.client.configure_folders()
        self.assertEqual(web.read_config(self.root), before)

    def test_invalid_paths_leave_config_unchanged(self):
        path = self.root / 'config.json'
        before = path.read_bytes()
        for answers in ([str(self.root / 'missing')], [str(self.source), '/目标/../错误']):
            with self.subTest(answers=answers), patch('builtins.input', side_effect=answers):
                with self.assertRaises(web.SyncError):
                    self.client.configure_folders()
            self.assertEqual(path.read_bytes(), before)

    def test_cloud_link_is_decoded_once_and_targets_exact_selected_folder(self):
        from urllib.parse import urlencode
        target = '/目标/OGSM/备份 %2F #+ &'
        url = web.SERVER + '/index.php/apps/files/files/123?' + urlencode({'dir': target})
        with patch('builtins.input', side_effect=['', url]):
            self.client.configure_folders()
        self.login()
        (self.source / 'file.txt').write_bytes(b'contents')
        self.client.once()
        self.assertEqual(self.site.files[target + '/file.txt'], b'contents')
        self.assertNotIn(target + '/source/file.txt', self.site.files)

    def test_changed_source_and_cloud_target_refresh_scope_and_keep_old_uploads(self):
        self.login()
        (self.source / 'file.txt').write_bytes(b'same contents')
        self.assertEqual(self.client.once(), (1, 0))
        another = self.root / 'another'
        another.mkdir()
        (another / 'file.txt').write_bytes(b'same contents')
        with patch('builtins.input', side_effect=[str(another), '']):
            self.client.configure_folders()
        self.assertEqual(self.client.once(), (1, 0))
        with patch('builtins.input', side_effect=['', '/目标/OGSM/new-target']):
            self.client.configure_folders()
        self.assertEqual(self.client.once(), (1, 0))
        self.assertEqual(self.client.once(), (0, 1))
        self.assertIn('/目标/OGSM/demo/file.txt', self.site.files)
        self.assertIn('/目标/OGSM/new-target/file.txt', self.site.files)

    def test_folder_menu_option_and_configure_command(self):
        with patch('builtins.input', side_effect=['5', '', '/目标/OGSM/menu-target', '0']):
            self.client.menu()
        self.assertEqual(web.target_folder(web.read_config(self.root)), '/目标/OGSM/menu-target')
        with patch.object(web, 'WebSync', return_value=self.client), patch('sys.argv', ['web_login_upload.py', '--configure']), patch('builtins.input', side_effect=['', '/目标/OGSM/cli-target']):
            self.assertEqual(web.main(), 0)
        self.assertEqual(web.target_folder(web.read_config(self.root)), '/目标/OGSM/cli-target')
        self.assertEqual(self.site.calls, [])

    def test_missing_selected_cloud_parent_is_reported_before_remote_writes(self):
        self.login()
        with patch('builtins.input', side_effect=['', '/不存在的父目录/backup']):
            self.client.configure_folders()
        count = len(self.site.calls)
        with self.assertRaisesRegex(web.SyncError, '父目录不存在或不可读'):
            self.client.once()
        self.assertFalse(any(method in ('PUT', 'MKCOL') for method, _ in self.site.calls[count:]))

    def test_exclusive_lock(self):
        with web.sync_lock(self.client.runtime):
            with self.assertRaises(web.SyncError):
                with web.sync_lock(self.client.runtime):
                    self.fail('Second lock must not be acquired')

    def test_response_memory_error_closes_connection_and_becomes_sync_error(self):
        response = Response(b'properties')
        with patch.object(self.site, 'open', return_value=response), patch.object(response, 'read', side_effect=MemoryError):
            with self.assertRaisesRegex(web.SyncError, '内存不足'):
                self.client.request('PROPFIND', web.SERVER + '/remote.php/dav/files/actual-uid/')
        self.assertTrue(response.closed)

    def test_interrupted_response_closes_connection_and_reports_retry(self):
        import http.client
        for error in (TimeoutError(), http.client.IncompleteRead(b'partial')):
            response = Response()
            with self.subTest(error=type(error).__name__), patch.object(self.site, 'open', return_value=response), patch.object(response, 'read', side_effect=error):
                with self.assertRaisesRegex(web.SyncError, '响应读取失败'):
                    self.client.request('PROPFIND', web.SERVER + '/remote.php/dav/files/actual-uid/')
            self.assertTrue(response.closed)

    def test_watch_retries_next_cycle_after_memory_error(self):
        with patch.object(self.client, '_once', side_effect=[MemoryError(), (0, 0)]) as attempt, patch('time.sleep', side_effect=[None, KeyboardInterrupt]) as sleep:
            self.client.watch()
        self.assertEqual(attempt.call_count, 2)
        self.assertEqual(sleep.call_count, 2)
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertIn('FAILED', log)
        self.assertIn('内存不足', log)

    def test_memory_pressure_during_login_is_not_reported_as_bad_credentials(self):
        self.enable_auto_login()
        with patch.object(self.client, 'login', side_effect=web.MemoryPressureError('temporary memory pressure')):
            with self.assertRaises(web.MemoryPressureError):
                self.client.auto_login(web.LoginRequired('expired'))
        log = (self.client.runtime / 'web-sync.log').read_text(encoding='utf-8')
        self.assertNotIn('AUTO_LOGIN_FAILED', log)


class ResponseReadTests(unittest.TestCase):
    class SmallReadResponse(Response):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.read_sizes = []

        def read(self, size=-1):
            self.read_sizes.append(size)
            if size < 0 or size > web.RESPONSE_CHUNK_BYTES:
                raise MemoryError('Large read would reproduce the reported allocation failure')
            return super().read(size)

    def test_small_xml_never_requests_a_large_buffer(self):
        body = b'<d:multistatus xmlns:d="DAV:"/>'
        with self.SmallReadResponse(body) as response:
            self.assertEqual(web.read_response_body(response), body)
            self.assertLessEqual(max(response.read_sizes), 16 * 1024)

    def test_multichunk_body_is_complete(self):
        body = bytes(range(256)) * 200
        with self.SmallReadResponse(body, headers={'Content-Length': str(len(body))}) as response:
            self.assertEqual(web.read_response_body(response), body)
            self.assertGreater(len(response.read_sizes), 2)

    def test_oversize_content_length_is_rejected_before_read(self):
        with self.SmallReadResponse(b'', headers={'Content-Length': str(web.MAX_RESPONSE_BYTES + 1)}) as response:
            with self.assertRaisesRegex(web.SyncError, '超过大小上限'):
                web.read_response_body(response)
            self.assertEqual(response.read_sizes, [])

    def test_oversize_without_content_length_is_rejected(self):
        limit = 2 * web.RESPONSE_CHUNK_BYTES
        with self.SmallReadResponse(b'x' * (limit + 1)) as response:
            with self.assertRaisesRegex(web.SyncError, '超过大小上限'):
                web.read_response_body(response, limit=limit)
            self.assertEqual(response.tell(), limit + 1)

    def test_exact_limit_is_accepted(self):
        limit = 2 * web.RESPONSE_CHUNK_BYTES
        with self.SmallReadResponse(b'x' * limit) as response:
            self.assertEqual(len(web.read_response_body(response, limit=limit)), limit)

    def test_truncated_content_length_is_reported(self):
        with self.SmallReadResponse(b'partial', headers={'Content-Length': '100'}) as response:
            with self.assertRaisesRegex(web.SyncError, '读取不完整'):
                web.read_response_body(response)


@unittest.skipUnless(os.name == 'nt', 'Windows DPAPI')
class DpapiMemoryTests(unittest.TestCase):
    def test_repeated_session_encryption_reuses_types_and_dlls(self):
        import ctypes
        sample = b'dummy-memory-regression-check'
        self.assertEqual(web.protect(web.protect(sample), decrypt=True), sample)
        with patch.object(ctypes, 'WinDLL', side_effect=AssertionError('DLL must be reused')):
            count = len(ctypes._pointer_type_cache)
            for _ in range(500):
                self.assertEqual(web.protect(web.protect(sample), decrypt=True), sample)
            self.assertEqual(len(ctypes._pointer_type_cache), count)


class ParserTests(unittest.TestCase):
    def test_archive_prefix_defaults_inheritance_and_per_job_override(self):
        config = json.loads(Path(web.__file__).with_name('config.example.json').read_text(encoding='utf-8-sig'))
        config.pop('ArchiveNamePrefix', None)
        self.assertEqual(web.sync_jobs(config)[0]['ArchiveNamePrefix'], 'demo')
        config['ArchiveNamePrefix'] = 'shared'
        self.assertEqual(web.sync_jobs(config)[0]['ArchiveNamePrefix'], 'shared')
        config['SyncJobs'] = [
            {'SourcePath': 'one', 'RemotePath': '/one'},
            {'SourcePath': 'two', 'RemotePath': '/two', 'ArchiveNamePrefix': 'custom'}]
        self.assertEqual([job['ArchiveNamePrefix'] for job in web.sync_jobs(config)], ['shared', 'custom'])

    def test_archive_prefix_rejects_paths_and_invalid_file_names(self):
        for invalid in ('', ' ', '../bad', 'a\\b', 'a:b', 'a?b', 'a\nb', 'a\x00b', '.', '..', 'a.', ' a', 'a ', None, 12):
            with self.subTest(prefix=invalid), self.assertRaises(web.SyncError):
                web.archive_name_prefix(invalid)

    def test_archive_timestamp_has_seconds_in_beijing_time(self):
        from datetime import datetime, timedelta, timezone
        expected_zone = timezone(timedelta(hours=8))
        with patch.object(web, 'datetime') as clock:
            clock.now.return_value = datetime(2026, 11, 9, 18, 30, 25, tzinfo=expected_zone)
            self.assertEqual(web.archive_timestamp(), '20261109_183025')
            clock.now.assert_called_once_with(expected_zone)

    def test_upload_options_default_and_validation(self):
        config = json.loads(Path(web.__file__).with_name('config.example.json').read_text(encoding='utf-8-sig'))
        config.pop('QuietSeconds', None)
        self.assertEqual(web.sync_jobs(config)[0]['QuietSeconds'], 300)
        self.assertFalse(web.sync_jobs(config)[0]['UploadAsZip'])
        for invalid in (-1, True, '300'):
            config['QuietSeconds'] = invalid
            with self.subTest(quiet=invalid), self.assertRaises(web.SyncError):
                web.sync_jobs(config)
        config['QuietSeconds'] = 0
        config['UploadAsZip'] = 'yes'
        with self.assertRaises(web.SyncError):
            web.sync_jobs(config)

    def test_direct_script_startup(self):
        import subprocess
        result = subprocess.run([sys.executable, '-X', 'utf8', web.__file__, '--help'],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=15)
        self.assertEqual(result.returncode, 0, result.stdout.decode('utf-8', 'replace'))
        self.assertIn(b'--manage-jobs', result.stdout)

    def test_rfc6238_test_vectors(self):
        import base64
        keys = {'SHA1': b'12345678901234567890', 'SHA256': b'12345678901234567890123456789012',
                'SHA512': b'1234567890123456789012345678901234567890123456789012345678901234'}
        vectors = [
            (59, '94287082', '46119246', '90693936'),
            (1111111109, '07081804', '68084774', '25091201'),
            (1111111111, '14050471', '67062674', '99943326'),
            (1234567890, '89005924', '91819424', '93441116'),
            (2000000000, '69279037', '90698825', '38618901'),
            (20000000000, '65353130', '77737706', '47863826')]
        for timestamp, *expected in vectors:
            for algorithm, code in zip(('SHA1', 'SHA256', 'SHA512'), expected):
                settings = web.totp_settings(base64.b32encode(keys[algorithm]).decode('ascii'),
                    {'TotpDigits': 8, 'TotpAlgorithm': algorithm})
                with self.subTest(timestamp=timestamp, algorithm=algorithm):
                    self.assertEqual(web.generate_totp(settings, timestamp), code)

    def test_totp_uri_parameters_and_invalid_inputs(self):
        value = web.totp_settings('otpauth://totp/Test?secret=JBSWY3DPEHPK3PXP&digits=8&period=60&algorithm=SHA256')
        self.assertEqual((value['TotpDigits'], value['TotpPeriod'], value['TotpAlgorithm']), (8, 60, 'SHA256'))
        value = web.totp_settings('otpauth://totp/Test?secret=JBSWY3DPEHPK3PXP', {'TotpDigits': 8, 'TotpPeriod': 60})
        self.assertEqual((value['TotpDigits'], value['TotpPeriod']), (6, 30))
        for seed in ('', 'not_a_key!', 'otpauth://hotp/Test?secret=JBSWY3DPEHPK3PXP',
                     'otpauth://totp/Test?secret=JBSWY3DPEHPK3PXP&digits=5',
                     'otpauth://totp/Test?secret=JBSWY3DPEHPK3PXP&period=0',
                     'otpauth://totp/Test?secret=A&secret=B'):
            with self.subTest(seed=seed), self.assertRaises(web.SyncError):
                web.totp_settings(seed)

    def test_totp_form_requires_visible_code_field_and_cas_host(self):
        page = web.PageParser()
        page.feed('<form method="post"><input type="hidden" name="execution" value="x"><input type="text" name="token"></form>')
        self.assertEqual(web.totp_challenge(page, 'https://logincas.tp-link.com:8443/login')[1], 'token')
        self.assertIsNone(web.totp_challenge(page, web.SERVER))
        hidden = web.PageParser()
        hidden.feed('<form method="post"><input type="hidden" name="execution" value="x"><input type="hidden" name="token" value="csrf"></form>')
        self.assertIsNone(web.totp_challenge(hidden, 'https://logincas.tp-link.com:8443/login'))

    def test_fresh_config_is_created_from_template(self):
        with tempfile.TemporaryDirectory(prefix='demo-config-test-') as directory:
            root = Path(directory)
            template = Path(web.__file__).with_name('config.example.json').read_bytes()
            (root / 'config.example.json').write_bytes(template)
            self.assertFalse((root / 'config.json').exists())
            config = web.read_config(root)
            self.assertEqual((root / 'config.json').read_bytes(), template)
            self.assertFalse(config['AutoLogin'])
            self.assertEqual(config['Password'], '')

    def test_cloud_paths_and_rejected_inputs(self):
        self.assertEqual(web.cloud_folder('"项目/中文 文件夹/"'), '/项目/中文 文件夹')
        self.assertEqual(web.cloud_folder('/项目/含%2F字符'), '/项目/含%2F字符')
        for value in ('/', '', '/a/../b', 'C:\\local', '\\\\server\\share',
                      web.SERVER + '/index.php/apps/files/files/123',
                      'https://evil.example/?dir=/a', web.SERVER + '/?dir=/a&dir=/b'):
            with self.subTest(value=value), self.assertRaises(web.SyncError):
                web.cloud_folder(value)

    @unittest.skipUnless(os.name == 'nt', 'Windows path syntax')
    def test_unc_local_folder_syntax(self):
        from types import SimpleNamespace
        with patch.object(Path, 'is_dir', return_value=True), patch.object(Path, 'is_symlink', return_value=False), patch.object(Path, 'lstat', return_value=SimpleNamespace(st_file_attributes=0)):
            self.assertEqual(web.local_folder('"\\\\192.168.250.50\\yyf\\demo"'), '\\\\192.168.250.50\\yyf\\demo')

    def test_cas_action_preserves_service_query(self):
        action = web.login_action('https://logincas.tp-link.com:8443/login?service=https%3A%2F%2Ffileshare-sz.tp-link.com', 'login')
        self.assertIn('service=', action)
        self.assertEqual(urlsplit(action).port, 8443)

    def test_known_cas_8443_is_allowed_only_for_cas(self):
        self.assertEqual(web.validate_url('https://logincas.tp-link.com:8443/login'), 'https://logincas.tp-link.com:8443/login')
        with self.assertRaises(web.SyncError):
            web.validate_url('https://fileshare-sz.tp-link.com:8443/login')

    def test_form_and_csrf_parser(self):
        parser = web.PageParser()
        parser.feed('<head data-requesttoken="a&amp;b" data-user="uid"></head><form method="post"><input type="hidden" name="execution" value="secret"><input type="checkbox" name="rememberMe" checked></form>')
        self.assertEqual(parser.request_token, 'a&b')
        self.assertEqual(parser.forms[0]['fields'], {'execution': 'secret'})

    def test_reject_untrusted_hosts_and_non_https(self):
        for value in ('http://fileshare-sz.tp-link.com/', 'https://evil.example/', 'https://fileshare-sz.tp-link.com:444/', 'https://user:secret@fileshare-sz.tp-link.com/'):
            with self.subTest(url=value), self.assertRaises(web.SyncError):
                web.validate_url(value)

    def test_redirect_rejects_untrusted_host(self):
        import urllib.request
        request = urllib.request.Request(web.SERVER)
        with self.assertRaises(web.SyncError):
            web.SafeRedirect().redirect_request(request, None, 302, '', {}, 'https://evil.example/')

    def test_login_action_rejects_other_form_target(self):
        for action in ('https://fileshare-sz.tp-link.com/upload', '/somewhere-else'):
            with self.subTest(action=action), self.assertRaises(web.SyncError):
                web.login_action('https://logincas.tp-link.com/login?service=x', action)


if __name__ == '__main__':
    unittest.main(verbosity=2)
