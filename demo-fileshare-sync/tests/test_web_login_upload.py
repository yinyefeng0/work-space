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
        self.client.config['SourcePath'] = str(self.root / 'missing')
        with self.assertRaises(web.SyncError):
            self.client.once()
        self.assertEqual(self.site.calls, [])

    def test_exclusive_lock(self):
        with web.sync_lock(self.client.runtime):
            with self.assertRaises(web.SyncError):
                with web.sync_lock(self.client.runtime):
                    self.fail('Second lock must not be acquired')


class ParserTests(unittest.TestCase):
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
