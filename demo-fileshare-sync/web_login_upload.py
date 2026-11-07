"""Python 3.7+ CAS login + cookie-authenticated Nextcloud upload (stdlib only)."""
import argparse
import ctypes
import getpass
import hashlib
import http.cookiejar
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from contextlib import contextmanager
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVER = 'https://fileshare-sz.tp-link.com'
AUTH_HOSTS = frozenset(('fileshare-sz.tp-link.com', 'logincas.tp-link.com'))
DAV_PROPS = b'<?xml version="1.0"?><d:propfind xmlns:d="DAV:"><d:prop><d:resourcetype/><d:getetag/><d:getcontentlength/></d:prop></d:propfind>'
NS = {'d': 'DAV:'}


class SyncError(Exception):
    pass


class LoginRequired(SyncError):
    pass


def validate_url(url, hosts=AUTH_HOSTS):
    parsed = urllib.parse.urlsplit(url)
    allowed_ports = (None, 443, 8443) if parsed.hostname == 'logincas.tp-link.com' else (None, 443)
    if (parsed.scheme != 'https' or parsed.hostname not in hosts or
            parsed.port not in allowed_ports or parsed.username or parsed.password):
        raise SyncError('拒绝向未配置的服务器或非 HTTPS 地址发送请求。')
    return url


class SafeRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.forms = []
        self.current = None
        self.request_token = ''
        self.user_id = ''

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.request_token = attrs.get('data-requesttoken', '') or self.request_token
        self.user_id = attrs.get('data-user', '') or self.user_id
        if tag == 'form':
            self.current = {'action': attrs.get('action', ''),
                            'method': attrs.get('method', 'get').lower(),
                            'fields': {}, 'inputs': {}}
            self.forms.append(self.current)
        elif tag == 'input' and self.current is not None and attrs.get('name'):
            name = attrs['name']
            kind = attrs.get('type', 'text').lower()
            self.current['inputs'][name] = kind
            if kind in ('hidden', 'submit'):
                self.current['fields'][name] = attrs.get('value', '')

    def handle_endtag(self, tag):
        if tag == 'form':
            self.current = None


def login_action(page_url, action):
    """CAS's JS appends the original service query to the login form action."""
    target = urllib.parse.urljoin(page_url, action or page_url)
    parts = urllib.parse.urlsplit(target)
    page = urllib.parse.urlsplit(page_url)
    if parts.netloc.lower() != page.netloc.lower() or parts.path.rstrip('/') != page.path.rstrip('/'):
        raise SyncError('登录表单目标与当前认证页不匹配，已停止提交。')
    if not parts.query and page.query and parts.hostname == page.hostname:
        target = urllib.parse.urlunsplit(parts._replace(query=page.query, fragment=''))
    return validate_url(target)


def protect(data, decrypt=False):
    """Windows DPAPI, current user, without displaying any OS prompt."""
    if os.name != 'nt':
        raise SyncError('会话加密保存需要 Windows。')
    from ctypes import wintypes

    class Blob(ctypes.Structure):
        _fields_ = [('length', wintypes.DWORD), ('data', ctypes.POINTER(ctypes.c_ubyte))]

    buffer = ctypes.create_string_buffer(data)
    incoming = Blob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_ubyte)))
    outgoing = Blob()
    library = ctypes.WinDLL('crypt32', use_last_error=True)
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    kernel.LocalFree.restype = ctypes.c_void_p
    function = library.CryptUnprotectData if decrypt else library.CryptProtectData
    function.argtypes = [ctypes.POINTER(Blob), ctypes.c_void_p, ctypes.c_void_p,
                         ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD,
                         ctypes.POINTER(Blob)]
    function.restype = wintypes.BOOL
    if not function(ctypes.byref(incoming), None, None, None, None, 1, ctypes.byref(outgoing)):
        raise SyncError('Windows 会话加密/解密失败；请用创建会话的 Windows 账号重新登录。')
    try:
        return ctypes.string_at(outgoing.data, outgoing.length)
    finally:
        kernel.LocalFree(ctypes.cast(outgoing.data, ctypes.c_void_p))


def atomic_write(path, data):
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_bytes(data)
    os.replace(str(temporary), str(path))


@contextmanager
def sync_lock(runtime):
    runtime.mkdir(parents=True, exist_ok=True)
    try:
        stream = (runtime / 'sync.lock').open('a+b')
    except OSError:
        raise SyncError('已有同步任务运行，请稍后重试。')
    acquired = False
    try:
        stream.seek(0)
        if os.name == 'nt':
            import msvcrt
            try:
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError:
                raise SyncError('已有同步任务运行，请稍后重试。')
        else:
            import fcntl
            try:
                fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                raise SyncError('已有同步任务运行，请稍后重试。')
        acquired = True
        yield
    finally:
        if acquired and os.name == 'nt':
            import msvcrt
            stream.seek(0)
            msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
        stream.close()


def read_config(root):
    path = root / 'config.json'
    if not path.exists():
        template = root / 'config.example.json'
        if not template.exists():
            raise SyncError('未找到 config.json 或 config.example.json。')
        atomic_write(path, template.read_bytes())
    config = json.loads(path.read_text(encoding='utf-8-sig'))
    if config['ServerUrl'].rstrip('/') != SERVER:
        raise SyncError('此登录实现仅用于配置的 fileshare-sz 网盘。')
    if config['RemoteFolderName'] in ('', '.', '..') or any(c in config['RemoteFolderName'] for c in '/\\'):
        raise SyncError('RemoteFolderName 必须是单个目录名。')
    if int(config['IntervalMinutes']) < 1 or int(config['TimeoutSeconds']) < 1:
        raise SyncError('间隔和超时必须大于零。')
    return config


def unquote_input(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        value = value[1:-1]
    return value


def local_folder(value):
    path = Path(os.path.expandvars(os.path.expanduser(unquote_input(value))))
    if not path.is_absolute():
        raise SyncError('请输入本地文件夹的完整路径，例如 D:\\资料 或 \\\\服务器\\共享目录。')
    if not path.is_dir():
        raise SyncError('本地文件夹不存在或不可访问：' + str(path))
    info = path.lstat()
    if path.is_symlink() or getattr(info, 'st_file_attributes', 0) & 0x400:
        raise SyncError('监控目录不能是符号链接或目录联接：' + str(path))
    return str(path)


def cloud_folder(value):
    """Accept a path relative to Files root, or a Files URL carrying dir=."""
    value = unquote_input(value)
    if '://' in value:
        validate_url(value, hosts=frozenset(('fileshare-sz.tp-link.com',)))
        paths = urllib.parse.parse_qs(urllib.parse.urlsplit(value).query, keep_blank_values=True).get('dir', [])
        if len(paths) != 1 or not paths[0]:
            raise SyncError('网盘链接需要包含 dir= 目录参数；也可以直接填写云盘内的完整文件夹路径。')
        value = paths[0]  # parse_qs decodes once; preserve literal percent characters in folder names.
    elif value.startswith('\\\\') or (len(value) >= 2 and value[1] == ':'):
        raise SyncError('云盘目标需要填写云盘中的路径，例如 /项目资料/备份，而非本地磁盘路径。')
    if any(ord(char) < 32 for char in value):
        raise SyncError('云盘目录不能包含控制字符。')
    parts = [part for part in value.replace('\\', '/').split('/') if part]
    if not parts or any(part in ('.', '..') for part in parts):
        raise SyncError('请选择云盘内的具体文件夹，例如 /项目资料/备份；不能使用根目录或 .、..。')
    return '/' + '/'.join(parts)


def target_folder(config):
    return config['RemoteParent'].rstrip('/') + '/' + config['RemoteFolderName']


def source_entries(root):
    if not root.is_dir():
        raise SyncError('来源目录不可访问：' + str(root))
    entries = []

    def failed(error):
        raise error

    for current, directories, files in os.walk(str(root), onerror=failed, followlinks=False):
        directories.sort()
        files.sort()
        for name in directories + files:
            path = Path(current) / name
            info = path.lstat()
            if path.is_symlink() or getattr(info, 'st_file_attributes', 0) & 0x400:
                raise SyncError('来源包含符号链接或目录联接，本轮停止：' + str(path))
            entries.append((path, name in directories))
    return entries


def digest(stream):
    result = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(block)
    return result.hexdigest()


class WebSync:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.config = read_config(self.root)
        self.runtime = self.root / '.runtime'
        self.runtime.mkdir(parents=True, exist_ok=True)
        self.cookies = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies), SafeRedirect())
        self.direct = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cookies), NoRedirect())
        self.token = ''
        self.user_id = ''
        self.dav_base = ''

    def show_folders(self):
        print('监控本地文件夹：' + self.config['SourcePath'])
        print('上传云盘文件夹：' + target_folder(self.config))

    def configure_folders(self):
        current = read_config(self.root)
        print('\n设置同步文件夹（回车保留当前值；不执行上传）')
        print('当前本地文件夹：' + current['SourcePath'])
        source = input('要监控的本地文件夹：').strip() or current['SourcePath']
        source = local_folder(source)
        print('当前云盘文件夹：' + target_folder(current))
        print('可填 /项目资料/备份，或粘贴带 dir= 参数的本网盘文件夹链接。')
        target = cloud_folder(input('上传到的云盘文件夹：').strip() or target_folder(current))
        parent, name = target.rsplit('/', 1)
        with sync_lock(self.runtime):
            # Preserve unrelated settings if another process changed them during input.
            updated = read_config(self.root)
            updated.update({'SourcePath': source, 'RemoteParent': parent or '/', 'RemoteFolderName': name})
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
        print('设置已保存。')
        self.show_folders()
        print('本地文件夹的内容将直接上传到上述云盘目录。父目录须已存在，末级目录可在同步时创建。')

    def reset_session(self):
        self.cookies.clear()
        self.token = self.user_id = self.dav_base = ''

    def configure_login(self):
        current = read_config(self.root)
        previous_user = current.get('Username', '')
        print('账号密码将写入本机 config.json，供会话过期时自动重新登录。')
        username = input('统一认证用户名{}：'.format(' [回车保留当前账号]' if previous_user else '')).strip() or previous_user
        password = getpass.getpass('统一认证密码（隐藏输入；同一账号可回车保留已保存密码）：')
        if not password and username == previous_user:
            password = current.get('Password', '')
        if not isinstance(username, str) or not username or not isinstance(password, str) or not password:
            raise SyncError('账号和密码不能为空，未保存设置。')
        with sync_lock(self.runtime):
            self.config = read_config(self.root)
            self.reset_session()
            # Verify the supplied credentials before enabling unattended retries.
            self.login(username, password)
            updated = read_config(self.root)
            updated.update({'AutoLogin': True, 'Username': username, 'Password': password})
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
        print('账号密码已保存，自动重新登录已开启。')

    def forget_login(self):
        with sync_lock(self.runtime):
            updated = read_config(self.root)
            updated.update({'AutoLogin': False, 'Username': '', 'Password': ''})
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
        print('自动重新登录已关闭，config.json 中保存的账号密码已清除；当前会话可继续使用。')

    def auto_login(self, reason):
        self.config = read_config(self.root)
        if self.config.get('AutoLogin') is not True:
            raise reason
        username = self.config.get('Username', '')
        password = self.config.get('Password', '')
        if not isinstance(username, str) or not username or not isinstance(password, str) or not password:
            self.log('AUTO_LOGIN_FAILED 配置中缺少账号或密码。')
            raise LoginRequired('自动登录缺少账号或密码，请在 Python 菜单选择 6 保存登录信息。')
        self.log('AUTO_LOGIN 会话不可用，尝试使用配置中的账号密码重新登录一次。')
        self.reset_session()
        try:
            self.login(username, password)
        except (SyncError, OSError, ValueError):
            # Do not include server response bodies or credential values in errors.
            self.log('AUTO_LOGIN_FAILED 自动登录失败，已停止；请检查账号密码、认证步骤及目标目录权限。')
            raise LoginRequired('自动重新登录失败，已停止；请更新保存的账号密码或手动登录。') from None
        self.log('AUTO_LOGIN_OK 已保存新会话，将继续同步。')

    def check_session(self):
        with sync_lock(self.runtime):
            self.config = read_config(self.root)
            try:
                self.load_session()
            except LoginRequired as reason:
                self.auto_login(reason)
            self.save_session()

    def request(self, method, url, data=None, headers=None, follow=False):
        validate_url(url)
        if not follow and urllib.parse.urlsplit(url).hostname != 'fileshare-sz.tp-link.com':
            raise SyncError('上传和会话请求只允许发送到目标网盘。')
        request_headers = {'User-Agent': 'YYF-Demo-WebSync/1.0'}
        if self.token and urllib.parse.urlsplit(url).hostname == 'fileshare-sz.tp-link.com':
            request_headers.update({'requesttoken': self.token, 'X-Requested-With': 'XMLHttpRequest'})
        request_headers.update(headers or {})
        request = urllib.request.Request(url, data=data, headers=request_headers, method=method)
        opener = self.opener if follow else self.direct
        try:
            response = opener.open(request, timeout=int(self.config['TimeoutSeconds']))
        except urllib.error.HTTPError as error:
            response = error
        except (urllib.error.URLError, OSError):
            raise SyncError('网络请求失败，请检查网络、服务器或证书。') from None
        with response:
            # Never include cookies, query tokens or response bodies in errors/logs.
            body = response.read(4 * 1024 * 1024)
            return response.code, dict(response.headers.items()), body, response.url

    def page(self, url, require_session=False):
        status, _, body, final_url = self.request('GET', url, follow=True)
        if require_session and status == 401:
            raise LoginRequired('网盘会话已失效，需要重新登录。')
        if status != 200:
            raise SyncError('登录页面请求失败：HTTP ' + str(status))
        page = PageParser()
        page.feed(body.decode('utf-8', 'replace'))
        return page, final_url

    def login(self, username=None, password=None):
        page, page_url = self.page(SERVER + '/index.php/login')
        if urllib.parse.urlsplit(page_url).hostname == 'fileshare-sz.tp-link.com' and page.request_token:
            self.discard_auth_cookies()
            self.verify()
            self.save_session()
            print('当前网页会话有效，已刷新保存；未上传文件。')
            return
        forms = [form for form in page.forms if form['method'] == 'post' and
                 'password' in form['inputs'] and any(key in form['inputs'] for key in ('username', 'user'))]
        if len(forms) != 1:
            raise SyncError('未找到唯一的普通登录表单；此版本不支持验证码、二次验证或需要 JavaScript 的登录。')
        form = forms[0]
        if any(kind not in ('hidden', 'submit') and any(word in key.lower() for word in ('captcha', 'otp', 'token'))
               for key, kind in form['inputs'].items()):
            raise SyncError('登录需要验证码或二次验证；此版本不能自动完成。')
        action = login_action(page_url, form['action'])
        fields = dict(form['fields'])
        if page.request_token and 'requesttoken' not in fields and urllib.parse.urlsplit(action).hostname != 'logincas.tp-link.com':
            fields['requesttoken'] = page.request_token
        print('认证服务器：' + urllib.parse.urlsplit(action).hostname)
        if username is None and password is None:
            username = input('统一认证用户名：').strip()
            password = getpass.getpass('统一认证密码：')
        if not username or not password:
            raise SyncError('账号或密码为空，已取消。')
        fields['username' if 'username' in form['inputs'] else 'user'] = username
        fields['password'] = password
        payload = urllib.parse.urlencode(fields).encode('utf-8')
        try:
            status, _, _, final = self.request('POST', action, payload,
                {'Content-Type': 'application/x-www-form-urlencoded',
                 'Referer': page_url, 'Origin': urllib.parse.urlunsplit(urllib.parse.urlsplit(action)[:2] + ('', '', ''))}, follow=True)
        finally:
            # Clear transient form values. Persistent credentials are handled only by configure_login.
            fields.clear()
            password = payload = None
        if status != 200 or urllib.parse.urlsplit(final).hostname != 'fileshare-sz.tp-link.com':
            raise LoginRequired('网页登录未完成，请核对账号密码；如出现验证码、二次验证或认证异常，此 HTTP 版本无法处理。')
        # CAS's SSO cookie grants broader access: discard it and persist only this file server's cookies.
        self.discard_auth_cookies()
        self.verify()
        self.save_session()
        print('网页登录验证成功，会话已加密保存；未上传文件。')

    def discard_auth_cookies(self):
        for cookie in list(self.cookies):
            if cookie.domain.lstrip('.').lower() != 'fileshare-sz.tp-link.com':
                self.cookies.clear(cookie.domain, cookie.path, cookie.name)

    def save_session(self):
        self.discard_auth_cookies()
        cookies = []
        for cookie in self.cookies:
            cookies.append({key: getattr(cookie, key) for key in ('version', 'name', 'value', 'port',
                'port_specified', 'domain', 'domain_specified', 'domain_initial_dot', 'path',
                'path_specified', 'secure', 'expires', 'discard', 'comment', 'comment_url')})
        document = {'server': SERVER, 'cookies': cookies}
        atomic_write(self.runtime / 'web-session.bin', protect(json.dumps(document).encode('utf-8')))

    def load_session(self):
        path = self.runtime / 'web-session.bin'
        if not path.exists():
            raise LoginRequired('尚未保存网页会话，请先选择“网页登录并验证”。')
        try:
            try:
                plain = protect(path.read_bytes(), decrypt=True)
            except SyncError:
                raise LoginRequired('保存的会话无法解密，需要重新登录。') from None
            document = json.loads(plain.decode('utf-8'))
            if document['server'] != SERVER:
                raise ValueError()
            for values in document['cookies']:
                if values['domain'].lstrip('.').lower() != 'fileshare-sz.tp-link.com':
                    raise ValueError()
                self.cookies.set_cookie(http.cookiejar.Cookie(rest={}, **values))
        except (KeyError, ValueError, TypeError):
            raise LoginRequired('会话文件格式无效，请重新登录。') from None
        self.verify()

    def verify(self):
        page, final_url = self.page(SERVER + '/index.php/apps/files/', require_session=True)
        if (urllib.parse.urlsplit(final_url).hostname != 'fileshare-sz.tp-link.com' or
                not page.request_token):
            raise LoginRequired('会话已失效或网页未提供 CSRF 令牌，请重新登录。')
        self.token = page.request_token
        self.user_id = page.user_id
        if not self.user_id:
            status, _, body, _ = self.request('GET', SERVER + '/ocs/v2.php/cloud/user?format=json',
                headers={'OCS-APIRequest': 'true', 'Accept': 'application/json'})
            try:
                ocs = json.loads(body.decode('utf-8'))['ocs']
                if status != 200 or str(ocs['meta']['statuscode']) not in ('100', '200'):
                    raise ValueError()
                self.user_id = ocs['data']['id']
            except (ValueError, KeyError, TypeError):
                raise LoginRequired('网页登录后未能取得实际用户 ID，请检查网盘认证配置。') from None
        self.dav_base = SERVER + '/remote.php/dav/files/' + urllib.parse.quote(self.user_id, safe='')
        parent = self.stat(self.config['RemoteParent'])
        if not parent or not parent['directory']:
            raise SyncError('云盘目标的父目录不存在或不可读：' + self.config['RemoteParent'])

    def dav_url(self, path):
        parts = [part for part in path.strip('/').split('/') if part]
        if any(part in ('.', '..') or '\\' in part for part in parts):
            raise SyncError('无效的远端路径。')
        return self.dav_base + '/' + '/'.join(urllib.parse.quote(part, safe='') for part in parts)

    def dav(self, method, path, data=None, headers=None, allowed=()):
        result = self.request(method, self.dav_url(path), data, headers)
        status, _, body, _ = result
        if status in (301, 302, 303, 307, 308, 401) or (status == 200 and method == 'PROPFIND'):
            raise LoginRequired('网页会话已失效或接口要求重新认证，请重新登录。')
        if not 200 <= status < 300 and status not in allowed:
            raise SyncError('WebDAV {} 失败：HTTP {} ({})。'.format(method, status, path))
        return result

    def stat(self, path):
        status, _, body, _ = self.dav('PROPFIND', path, DAV_PROPS,
            {'Depth': '0', 'Content-Type': 'application/xml; charset=utf-8'}, allowed=(404,))
        if status == 404:
            return None
        if status != 207:
            raise SyncError('远端属性响应不是 207。')
        try:
            root = ET.fromstring(body)
            for propstat in root.findall('d:response/d:propstat', NS):
                if ' 200 ' in propstat.findtext('d:status', default='', namespaces=NS):
                    prop = propstat.find('d:prop', NS)
                    return {'directory': prop.find('d:resourcetype/d:collection', NS) is not None,
                            'etag': prop.findtext('d:getetag', default='', namespaces=NS),
                            'size': int(prop.findtext('d:getcontentlength', default='-1', namespaces=NS))}
        except (ET.ParseError, ValueError, AttributeError):
            pass
        raise SyncError('未取得有效的 WebDAV 属性，无法验证登录或上传结果。')

    def ensure_directory(self, path):
        item = self.stat(path)
        if item is None:
            self.dav('MKCOL', path, allowed=(405,))
            item = self.stat(path)
        if not item or not item['directory']:
            raise SyncError('远端路径不是目录：' + path)

    def log(self, message):
        line = time.strftime('%Y-%m-%d %H:%M:%S ') + message
        print(line)
        path = self.runtime / 'web-sync.log'
        if path.exists() and path.stat().st_size > 5 * 1024 * 1024:
            os.replace(str(path), str(self.runtime / 'web-sync.previous.log'))
        with path.open('a', encoding='utf-8') as stream:
            stream.write(line + '\n')

    def once(self):
        try:
            return self._once()
        except LoginRequired as reason:
            with sync_lock(self.runtime):
                self.auto_login(reason)
            # Outside the except/try: authentication failures here cannot trigger another login.
            return self._once()

    def _once(self):
        with sync_lock(self.runtime):
            self.config = read_config(self.root)
            source = Path(os.path.abspath(self.config['SourcePath']))
            entries = source_entries(source)  # Fully enumerate before remote writes.
            self.load_session()
            target = target_folder(self.config)
            scope = str(source) + '|' + self.dav_base + '|' + target
            state_path = self.runtime / 'web-state.json'
            state = json.loads(state_path.read_text(encoding='utf-8')) if state_path.exists() else {}
            if state.get('scope') != scope:
                state = {'scope': scope, 'files': {}}
            self.ensure_directory(target)
            uploaded = unchanged = failed = 0
            for path, directory in entries:
                relative = path.relative_to(source).as_posix()
                remote_path = target + '/' + relative
                try:
                    if directory:
                        self.ensure_directory(remote_path)
                        continue
                    with path.open('rb') as stream:
                        before = os.fstat(stream.fileno())
                        checksum = digest(stream)
                        stream.seek(0)
                        remote = self.stat(remote_path)
                        if remote and remote['directory']:
                            raise SyncError('远端存在同名目录。')
                        old = state['files'].get(relative, {})
                        if (remote and old.get('hash') == checksum and remote['size'] == before.st_size
                                and old.get('etag') and old['etag'] == remote['etag']):
                            unchanged += 1
                            continue
                        headers = {'Content-Type': 'application/octet-stream',
                                   'Content-Length': str(before.st_size), 'X-OC-Mtime': str(int(before.st_mtime))}
                        if remote and remote['etag']:
                            headers['If-Match'] = remote['etag']
                        elif not remote:
                            headers['If-None-Match'] = '*'
                        _, response_headers, _, _ = self.dav('PUT', remote_path, stream, headers)
                        after = os.fstat(stream.fileno())
                        stream.seek(0)
                        if (before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns
                                or digest(stream) != checksum):
                            raise SyncError('上传期间源文件变化，下次运行将重试。')
                    verified = self.stat(remote_path)
                    put_etag = next((value for key, value in response_headers.items() if key.lower() == 'etag'), '')
                    if (not verified or verified['directory'] or verified['size'] != before.st_size
                            or (put_etag and put_etag != verified['etag'])):
                        raise SyncError('上传结果未通过大小/ETag 验证，下次运行将重试。')
                    state['files'][relative] = {'hash': checksum, 'etag': verified['etag']}
                    atomic_write(state_path, json.dumps(state, ensure_ascii=False).encode('utf-8'))
                    uploaded += 1
                    self.log('UPLOADED ' + relative)
                except LoginRequired:
                    raise
                except (SyncError, OSError) as error:
                    failed += 1
                    self.log('ERROR {}: {}'.format(relative, error))
            atomic_write(state_path, json.dumps(state, ensure_ascii=False).encode('utf-8'))
            self.save_session()
            self.log('DONE uploaded={} unchanged={} failed={}'.format(uploaded, unchanged, failed))
            if failed:
                raise SyncError('有文件上传失败，下一轮会重新检查。')
            return uploaded, unchanged

    def watch(self):
        self.config = read_config(self.root)
        self.show_folders()
        print('自动更新已开始；保持此窗口开启，按 Ctrl+C 停止。')
        try:
            while True:
                try:
                    self.once()
                except LoginRequired:
                    raise  # One automatic login attempt is handled by once(); stop if it fails.
                except (SyncError, OSError) as error:
                    self.log('FAILED ' + str(error))
                time.sleep(int(self.config['IntervalMinutes']) * 60)
        except KeyboardInterrupt:
            print('\n自动更新已停止。')

    def menu(self):
        while True:
            self.config = read_config(self.root)
            print('\n===== Python 网页会话上传 =====')
            self.show_folders()
            print('自动重新登录：' + ('已开启' if self.config.get('AutoLogin') is True else '未开启'))
            print('1. 网页登录并验证（不上传）\n2. 验证已保存会话\n3. 手动更新一次\n4. 自动更新（保持窗口开启；Ctrl+C 停止）\n5. 设置本地监控文件夹和云盘目标文件夹\n6. 保存账号密码并开启自动重新登录\n7. 关闭自动重新登录并清除保存的账号密码\n0. 返回')
            choice = input('请选择：').strip()
            if choice == '0':
                return
            try:
                if choice == '1':
                    with sync_lock(self.runtime):
                        self.login()
                elif choice == '2':
                    self.check_session()
                    print('会话有效，目标目录可读。')
                elif choice == '3':
                    self.once()
                elif choice == '4':
                    self.watch()
                elif choice == '5':
                    self.configure_folders()
                elif choice == '6':
                    self.configure_login()
                elif choice == '7':
                    self.forget_login()
                else:
                    print('请输入 0 到 7。')
            except KeyboardInterrupt:
                print('\n操作已取消。')
            except (SyncError, OSError, ValueError) as error:
                print('操作失败：' + str(error))


def main():
    parser = argparse.ArgumentParser(description='CAS 网页会话登录和单向上传；支持保存账号密码并自动重新登录。')
    group = parser.add_mutually_exclusive_group()
    for action in ('login', 'check', 'once', 'watch', 'menu', 'configure', 'save-login', 'forget-login'):
        group.add_argument('--' + action, action='store_true')
    args = parser.parse_args()
    try:
        client = WebSync()
        if args.save_login:
            client.configure_login()
        elif args.forget_login:
            client.forget_login()
        elif args.configure:
            client.configure_folders()
        elif args.login:
            with sync_lock(client.runtime):
                client.login()
        elif args.check:
            client.check_session()
            print('会话有效，目标目录可读。')
        elif args.once:
            client.once()
        elif args.watch:
            client.watch()
        else:
            client.menu()
        return 0
    except KeyboardInterrupt:
        print('\n操作已取消。')
        return 130
    except (SyncError, OSError, ValueError) as error:
        print('操作失败：' + str(error))
        return 1


if __name__ == '__main__':
    sys.exit(main())
