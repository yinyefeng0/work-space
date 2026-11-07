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

    def logged_in(self):
        return not self.expired and any(c.name == 'oc_test' and c.value == 'session-secret'
                                       for c in self.client.cookies)

    def open(self, request, timeout):
        path = urlsplit(request.full_url).path
        method = request.get_method()
        self.calls.append((method, path))
        if path == '/index.php/login':
            form = b'<form action="login" method="post"><input name="username"><input type="password" name="password"><input type="hidden" name="execution" value="one-use-token"><input type="hidden" name="_eventId" value="submit"></form>'
            return Response(form, url='https://logincas.tp-link.com:8443/login?service=fileshare-service')
        if path == '/login' and method == 'POST':
            self.post_fields = parse_qs(request.data.decode('utf-8'))
            assert parse_qs(urlsplit(request.full_url).query)['service'] == ['fileshare-service']
            assert self.post_fields['execution'] == ['one-use-token']
            if not self.bad_login:
                self.expired = False
                self.client.cookies.set_cookie(cookie('logincas.tp-link.com', 'TGC', 'broad-sso-secret'))
                self.client.cookies.set_cookie(cookie('fileshare-sz.tp-link.com', 'oc_test', 'session-secret'))
                return Response(b'logged in', url=web.SERVER + '/index.php/apps/files/')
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
                  'RemoteFolderName': 'demo', 'IntervalMinutes': 1, 'TimeoutSeconds': 10}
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
        self.assertNotIn('bad.txt', state['files'])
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


class ParserTests(unittest.TestCase):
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
