# -*- coding: utf-8 -*-
"""Python 3.7+ CAS login + cookie-authenticated Nextcloud upload (stdlib only)."""
import argparse
import base64
import binascii
import ctypes
import gc
import getpass
import hashlib
import hmac
import http.cookiejar
import http.client
import json
import os
import sys
import struct
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SERVER = 'https://fileshare-sz.tp-link.com'
AUTH_HOSTS = frozenset(('fileshare-sz.tp-link.com', 'logincas.tp-link.com'))
DAV_PROPS = b'<?xml version="1.0"?><d:propfind xmlns:d="DAV:"><d:prop><d:resourcetype/><d:getetag/><d:getcontentlength/></d:prop></d:propfind>'
NS = {'d': 'DAV:'}
RESPONSE_CHUNK_BYTES = 16 * 1024
MAX_RESPONSE_BYTES = 4 * 1024 * 1024
_DPAPI = None


class _DataBlob(ctypes.Structure):
    # A single reusable type prevents ctypes' pointer-type cache growing per call.
    _fields_ = [('length', ctypes.c_uint32), ('data', ctypes.POINTER(ctypes.c_ubyte))]


class SyncError(Exception):
    pass


class LoginRequired(SyncError):
    pass


class SecondFactorRequired(LoginRequired):
    pass


class TotpRejected(LoginRequired):
    pass


class MemoryPressureError(SyncError):
    pass


class SourceChanged(SyncError):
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


def totp_challenge(page, page_url):
    if urllib.parse.urlsplit(page_url).hostname != 'logincas.tp-link.com':
        return None
    matches = []
    for form in page.forms:
        if form['method'] != 'post' or 'execution' not in form['fields'] or 'password' in form['inputs']:
            continue
        fields = [name for name, kind in form['inputs'].items()
                  if name.lower() in ('token', 'totp', 'otp', 'otp_token', 'onetimepassword', 'verificationcode')
                  and kind in ('text', 'password', 'tel', 'number')]
        if len(fields) == 1:
            matches.append((form, fields[0]))
    if len(matches) > 1:
        raise SecondFactorRequired('检测到多个二次认证表单，无法确定要提交哪一个。')
    return matches[0] if matches else None


def totp_settings(value, defaults=None):
    defaults = defaults or {}
    secret = value.strip() if isinstance(value, str) else ''
    digits = defaults.get('TotpDigits', 6)
    period = defaults.get('TotpPeriod', 30)
    algorithm = defaults.get('TotpAlgorithm', 'SHA1')
    if secret.lower().startswith('otpauth://'):
        parsed = urllib.parse.urlsplit(secret)
        if parsed.netloc.lower() != 'totp':
            raise SyncError('需要 TOTP 类型的 otpauth 链接。')
        query = urllib.parse.parse_qs(parsed.query, keep_blank_values=True)
        if any(len(query[key]) != 1 for key in ('secret', 'digits', 'period', 'algorithm') if key in query):
            raise SyncError('TOTP 链接中包含重复参数。')
        secret = query.get('secret', [''])[0]
        digits = query.get('digits', [6])[0]
        period = query.get('period', [30])[0]
        algorithm = query.get('algorithm', ['SHA1'])[0]
    secret = ''.join(secret.split()).upper().rstrip('=')
    try:
        key = base64.b32decode(secret + '=' * (-len(secret) % 8), casefold=True)
        digits, period = int(digits), int(period)
        algorithm = str(algorithm).upper().replace('-', '')
        if not key or digits not in (6, 8) or period <= 0 or algorithm not in ('SHA1', 'SHA256', 'SHA512'):
            raise ValueError()
    except (ValueError, TypeError, binascii.Error):
        raise SyncError('TOTP 设置无效：请检查 Base32 密钥、6/8 位数字、正数周期和 SHA1/SHA256/SHA512 算法。') from None
    return {'TotpSecret': secret, 'TotpDigits': digits, 'TotpPeriod': period, 'TotpAlgorithm': algorithm}


def generate_totp(settings, timestamp=None):
    timestamp = time.time() if timestamp is None else timestamp
    if timestamp < 0:
        raise SyncError('系统时间无效，无法生成 TOTP。')
    secret = settings['TotpSecret']
    key = base64.b32decode(secret + '=' * (-len(secret) % 8), casefold=True)
    counter = int(timestamp) // settings['TotpPeriod']
    algorithm = {'SHA1': hashlib.sha1, 'SHA256': hashlib.sha256, 'SHA512': hashlib.sha512}[settings['TotpAlgorithm']]
    digest = hmac.new(key, struct.pack('>Q', counter), algorithm).digest()
    offset = digest[-1] & 15
    number = struct.unpack('>I', digest[offset:offset + 4])[0] & 0x7fffffff
    return str(number % (10 ** settings['TotpDigits'])).zfill(settings['TotpDigits'])


def dpapi_functions():
    global _DPAPI
    if os.name != 'nt':
        raise SyncError('会话加密保存需要 Windows。')
    if _DPAPI is None:
        from ctypes import wintypes
        library = ctypes.WinDLL('crypt32', use_last_error=True)
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel.LocalFree.argtypes = [ctypes.c_void_p]
        kernel.LocalFree.restype = ctypes.c_void_p
        for function in (library.CryptProtectData, library.CryptUnprotectData):
            function.argtypes = [ctypes.POINTER(_DataBlob), ctypes.c_void_p, ctypes.c_void_p,
                                 ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD,
                                 ctypes.POINTER(_DataBlob)]
            function.restype = wintypes.BOOL
        _DPAPI = (library, kernel)
    return _DPAPI


def protect(data, decrypt=False):
    """Windows DPAPI, current user, without displaying any OS prompt."""
    library, kernel = dpapi_functions()
    buffer = ctypes.create_string_buffer(data)
    incoming = _DataBlob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_ubyte)))
    outgoing = _DataBlob()
    function = library.CryptUnprotectData if decrypt else library.CryptProtectData
    if not function(ctypes.byref(incoming), None, None, None, None, 1, ctypes.byref(outgoing)):
        raise SyncError('Windows 会话加密/解密失败；请用创建会话的 Windows 账号重新登录。')
    try:
        return ctypes.string_at(outgoing.data, outgoing.length)
    finally:
        kernel.LocalFree(ctypes.cast(outgoing.data, ctypes.c_void_p))


def read_response_body(response, limit=MAX_RESPONSE_BYTES):
    """Bound total response size without a large preallocation for tiny XML replies."""
    length = response.headers.get('Content-Length')
    try:
        length = int(length) if length is not None else None
    except (TypeError, ValueError):
        length = None
    if length is not None and length > limit:
        raise SyncError('网盘响应超过大小上限（4 MB），已停止读取。')
    body = bytearray()
    try:
        while True:
            # Read one byte beyond the limit to detect oversized chunked responses.
            chunk = response.read(min(RESPONSE_CHUNK_BYTES, limit - len(body) + 1))
            if not chunk:
                if length is not None and length >= 0 and len(body) != length:
                    raise SyncError('网盘响应读取不完整，下次同步将重试。')
                return bytes(body)
            body.extend(chunk)
            if len(body) > limit:
                raise SyncError('网盘响应超过大小上限（4 MB），已停止读取。')
    finally:
        body.clear()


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
    if config.get('SyncJobs') is None and (config['RemoteFolderName'] in ('', '.', '..') or any(c in config['RemoteFolderName'] for c in '/\\')):
        raise SyncError('RemoteFolderName 必须是单个目录名。')
    if int(config['IntervalMinutes']) < 1 or int(config['TimeoutSeconds']) < 1:
        raise SyncError('间隔和超时必须大于零。')
    sync_jobs(config)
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


def archive_name_prefix(value):
    if (not isinstance(value, str) or not value.strip() or value != value.strip()
            or value.endswith('.') or value in ('.', '..')
            or any(char in '<>:"/\\|?*' or ord(char) < 32 or ord(char) == 127 for char in value)):
        raise SyncError('ArchiveNamePrefix 请输入有效文件名前缀，不能含路径、特殊字符或首尾空格；默认 demo。')
    return value


def sync_jobs(config):
    raw = config.get('SyncJobs')
    if raw is None:
        raw = [{'SourcePath': config['SourcePath'], 'RemotePath': target_folder(config),
                'InitialSync': config.get('InitialSync', 'upload_all'),
                'UploadAsZip': config.get('UploadAsZip', False),
                'ArchiveNamePrefix': config.get('ArchiveNamePrefix', 'demo'),
                'QuietSeconds': config.get('QuietSeconds', 300)}]
    if not isinstance(raw, list):
        raise SyncError('SyncJobs 必须是任务数组，或为 null 以使用原单组配置。')
    jobs, seen = [], set()
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or not isinstance(item.get('SourcePath'), str) or not item['SourcePath'].strip():
            raise SyncError('第 {} 组任务缺少本地 SourcePath。'.format(index + 1))
        if not isinstance(item.get('RemotePath'), str):
            raise SyncError('第 {} 组任务缺少云盘 RemotePath。'.format(index + 1))
        target = cloud_folder(item['RemotePath'])
        mode = item.get('InitialSync', config.get('InitialSync', 'upload_all'))
        if mode not in ('upload_all', 'skip_existing') or not isinstance(item.get('Enabled', True), bool):
            raise SyncError('任务 InitialSync 应为 upload_all / skip_existing，Enabled 应为 true / false。')
        zipped = item.get('UploadAsZip', config.get('UploadAsZip', False))
        quiet = item.get('QuietSeconds', config.get('QuietSeconds', 300))
        prefix = archive_name_prefix(item.get('ArchiveNamePrefix', config.get('ArchiveNamePrefix', 'demo')))
        if not isinstance(zipped, bool) or isinstance(quiet, bool) or not isinstance(quiet, int) or quiet < 0:
            raise SyncError('UploadAsZip 应为 true / false；QuietSeconds 应为大于等于 0 的整数。')
        source = str(Path(os.path.abspath(os.path.expandvars(os.path.expanduser(item['SourcePath'])))))
        identity = (os.path.normcase(source), target)
        if identity in seen:
            raise SyncError('本地和云盘路径完全相同的任务不能重复添加。')
        seen.add(identity)
        jobs.append({'Name': str(item.get('Name') or '任务{}'.format(index + 1)),
                     'SourcePath': source, 'RemotePath': target, 'InitialSync': mode,
                     'Enabled': item.get('Enabled', True), 'UploadAsZip': zipped, 'QuietSeconds': quiet,
                     'ArchiveNamePrefix': prefix})
    return jobs


def job_scope(job, dav_base):
    return job['SourcePath'] + '|' + dav_base + '|' + job['RemotePath']


def scope_key(scope):
    return hashlib.sha256(scope.encode('utf-8')).hexdigest()


def load_sync_state(path):
    if not path.exists():
        return {'version': 2, 'jobs': {}}
    saved = json.loads(path.read_text(encoding='utf-8'))
    if saved.get('version') == 2 and isinstance(saved.get('jobs'), dict):
        return saved
    if isinstance(saved.get('scope'), str) and isinstance(saved.get('files'), dict):
        return {'version': 2, 'jobs': {scope_key(saved['scope']):
                {'scope': saved['scope'], 'initialized': True, 'files': saved['files']}}}
    raise SyncError('同步状态文件格式无效，已停止；请保留原状态文件并检查。')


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


def directory_signature(source, entries):
    result = hashlib.sha256()
    for path, directory in entries:
        info = path.stat()
        record = [path.relative_to(source).as_posix(), directory, info.st_size if not directory else 0,
                  info.st_mtime_ns, info.st_ctime_ns]
        result.update(json.dumps(record, ensure_ascii=False).encode('utf-8'))
        result.update(b'\n')
    return result.hexdigest()


def content_tree(files, directories):
    result = hashlib.sha256()
    for name in sorted(directories):
        result.update(('D:' + name + '\n').encode('utf-8'))
    for name, item in sorted(files.items()):
        result.update(json.dumps([name, item['hash']], ensure_ascii=False).encode('utf-8'))
        result.update(b'\n')
    return result.hexdigest()


def archive_timestamp():
    return datetime.now(timezone(timedelta(hours=8))).strftime('%Y%m%d_%H%M%S')


def archive_folder_name(job):
    name = Path(job['SourcePath']).name or job['Name'] or 'folder'
    return ''.join('_' if char in '<>:"/\\|?*' else char for char in name).rstrip('. ') or 'folder'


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
        self._last_totp_counter = None

    def show_folders(self):
        jobs = sync_jobs(self.config)
        if not jobs:
            print('尚未配置同步任务，请通过菜单 10 添加。')
        for index, job in enumerate(jobs, 1):
            print('[{}] {}（{}；首次{}）'.format(index, job['Name'], '启用' if job['Enabled'] else '停用',
                  '只建基线、不上传' if job['InitialSync'] == 'skip_existing' else '全量上传'))
            print('    本地：' + job['SourcePath'])
            print('    云盘：' + job['RemotePath'])
            print('    上传：{}；静默等待 {} 秒'.format('整个目录压缩为 ZIP' if job['UploadAsZip'] else '逐文件', job['QuietSeconds']))
            print('    压缩包名：' + job['ArchiveNamePrefix'] + '_年月日_时分秒.zip')

    def configure_folders(self):
        current = read_config(self.root)
        jobs = sync_jobs(current)
        if not jobs:
            raise SyncError('没有任务，请通过菜单 10 添加。')
        first = jobs[0]
        print('\n设置同步文件夹（回车保留当前值；不执行上传）')
        print('当前本地文件夹：' + first['SourcePath'])
        source = input('要监控的本地文件夹：').strip() or first['SourcePath']
        source = local_folder(source)
        print('当前云盘文件夹：' + first['RemotePath'])
        print('可填 /项目资料/备份，或粘贴带 dir= 参数的本网盘文件夹链接。')
        target = cloud_folder(input('上传到的云盘文件夹：').strip() or first['RemotePath'])
        parent, name = target.rsplit('/', 1)
        with sync_lock(self.runtime):
            # Preserve unrelated settings if another process changed them during input.
            updated = read_config(self.root)
            updated.update({'SourcePath': source, 'RemoteParent': parent or '/', 'RemoteFolderName': name})
            if updated.get('SyncJobs') is not None:
                jobs = sync_jobs(updated)
                jobs[0].update({'SourcePath': source, 'RemotePath': target})
                updated['SyncJobs'] = jobs
                sync_jobs(updated)
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
        print('设置已保存。')
        self.show_folders()
        print('本地文件夹的内容将直接上传到上述云盘目录。父目录须已存在，末级目录可在同步时创建。')

    def save_jobs(self, jobs):
        with sync_lock(self.runtime):
            updated = read_config(self.root)
            updated['SyncJobs'] = jobs
            sync_jobs(updated)
            if jobs:
                parent, name = jobs[0]['RemotePath'].rsplit('/', 1)
                updated.update({'SourcePath': jobs[0]['SourcePath'], 'RemoteParent': parent or '/',
                                'RemoteFolderName': name})
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated

    def select_job(self, jobs):
        value = input('任务编号：').strip()
        if not value.isdigit() or not 1 <= int(value) <= len(jobs):
            raise SyncError('任务编号无效。')
        return int(value) - 1

    def select_initial_mode(self, current='skip_existing'):
        print('首次同步：1.上传全部文件  2.只记录现有文件，以后上传新增和修改的文件')
        default = '2' if current == 'skip_existing' else '1'
        choice = input('请选择 [{}]：'.format(default)).strip() or default
        if choice not in ('1', '2'):
            raise SyncError('请输入 1 或 2。')
        return 'skip_existing' if choice == '2' else 'upload_all'

    def manage_jobs(self):
        while True:
            self.config = read_config(self.root)
            jobs = sync_jobs(self.config)
            self.show_folders()
            print('1.添加任务  2.编辑任务路径  3.启用/停用任务  4.移除任务\n'
                  '5.设置首次同步方式  6.重建所选任务基线（当前全部文件不上传）\n'
                  '7.配置压缩上传和更新完成等待时间  8.修改压缩包名前缀  0.返回')
            action = input('请选择：').strip()
            if action == '0':
                return
            try:
                if action == '1':
                    source = local_folder(input('本地监控文件夹：'))
                    target = cloud_folder(input('云盘目标路径或文件夹链接：'))
                    mode = self.select_initial_mode()
                    jobs.append({'Name': '任务{}'.format(len(jobs) + 1), 'SourcePath': source,
                                 'RemotePath': target, 'InitialSync': mode, 'Enabled': True})
                elif action in ('2', '3', '4', '5', '6', '7', '8'):
                    index = self.select_job(jobs)
                    if action == '2':
                        jobs[index]['SourcePath'] = local_folder(input('本地文件夹 [回车保留]：').strip() or jobs[index]['SourcePath'])
                        jobs[index]['RemotePath'] = cloud_folder(input('云盘文件夹 [回车保留]：').strip() or jobs[index]['RemotePath'])
                    elif action == '3':
                        jobs[index]['Enabled'] = not jobs[index]['Enabled']
                    elif action == '4':
                        jobs.pop(index)
                    elif action == '5':
                        jobs[index]['InitialSync'] = self.select_initial_mode(jobs[index]['InitialSync'])
                        print('此选项只影响尚未建立状态的任务；已有任务可选择 6 立即重建基线。')
                    elif action == '7':
                        default = '2' if jobs[index]['UploadAsZip'] else '1'
                        mode = input('上传方式：1.逐文件  2.整个目录压缩为 ZIP [{}]：'.format(default)).strip() or default
                        if mode not in ('1', '2'):
                            raise SyncError('请输入 1 或 2。')
                        value = input('连续无变化多少秒后上传 [{}]（0 表示不等待）：'.format(jobs[index]['QuietSeconds'])).strip()
                        quiet = int(value) if value else jobs[index]['QuietSeconds']
                        if quiet < 0:
                            raise SyncError('等待秒数不能为负数。')
                        jobs[index].update({'UploadAsZip': mode == '2', 'QuietSeconds': quiet})
                    elif action == '8':
                        value = input('压缩包名前缀 [{}]（时间和 .zip 自动添加；回车保留）：'.format(jobs[index]['ArchiveNamePrefix'])).strip()
                        jobs[index]['ArchiveNamePrefix'] = archive_name_prefix(value or jobs[index]['ArchiveNamePrefix'])
                    else:
                        print('重建基线后，当前已有文件（含尚未上传的修改）会被视为现状，以后发生变化才上传。')
                        if input('确认重建？输入 YES：').strip().upper() == 'YES':
                            self.baseline_job(index)
                        continue
                else:
                    raise SyncError('请输入 0 到 8。')
                self.save_jobs(jobs)
                print('任务设置已保存；移除任务不会删除本地或云盘文件。')
            except (SyncError, OSError, ValueError) as error:
                print('操作失败：' + str(error))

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

    def configure_totp(self):
        current = read_config(self.root)
        value = getpass.getpass('TOTP Base32 密钥或 otpauth:// 链接（隐藏输入；回车保留已有密钥）：')
        value = value.strip() or current.get('TotpSecret', '')
        if not value:
            raise SyncError('TOTP 密钥为空，未保存设置。')
        settings = totp_settings(value, current)
        with sync_lock(self.runtime):
            updated = read_config(self.root)
            updated.update(settings)
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
            self._last_totp_counter = None
        print('TOTP 密钥已保存至本地 config.json；遇到 CAS 二次认证时将自动生成动态码。')
        print('参数：{} 位，{} 秒，{}。请确保电脑时间准确。'.format(settings['TotpDigits'], settings['TotpPeriod'], settings['TotpAlgorithm']))

    def forget_totp(self):
        with sync_lock(self.runtime):
            updated = read_config(self.root)
            updated['TotpSecret'] = ''
            atomic_write(self.root / 'config.json', (json.dumps(updated, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
            self.config = updated
            self._last_totp_counter = None
        print('TOTP 密钥已清除，后续二次认证将提示手动输入动态码。')

    def automatic_totp(self):
        settings = totp_settings(self.config.get('TotpSecret', ''), self.config)
        now = time.time()
        period = settings['TotpPeriod']
        counter = int(now) // period
        remaining = period - (now % period)
        if remaining < min(3, period / 10.0) or counter == self._last_totp_counter:
            print('等待下一个 TOTP 时间窗口，避免提交即将过期或已使用的动态码。')
            time.sleep(remaining + 0.2)
            now = time.time()
            counter = int(now) // period
            if counter == self._last_totp_counter:
                raise SecondFactorRequired('系统时间未正常前进，未重复提交同一时间窗口的动态码。')
        code = generate_totp(settings, now)
        self._last_totp_counter = counter
        return code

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
            self.login(username, password, allow_totp=sys.stdin.isatty(), check_folders=False)
        except MemoryPressureError:
            raise  # Resource pressure should retry next cycle, not become an authentication failure.
        except (SecondFactorRequired, TotpRejected):
            raise  # Keep second-factor errors distinct from a primary-password failure.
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
                self.verify()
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
            try:
                response = opener.open(request, timeout=int(self.config['TimeoutSeconds']))
            except urllib.error.HTTPError as error:
                response = error
            with response:
                # Never include cookies, query tokens or response bodies in errors/logs.
                body = read_response_body(response)
                return response.code, dict(response.headers.items()), body, response.url
        except MemoryError:
            gc.collect()
            raise MemoryPressureError('读取网盘响应时内存不足，已关闭连接；下次同步将重试。') from None
        except (urllib.error.URLError, OSError, http.client.HTTPException):
            raise SyncError('网络请求或响应读取失败，请检查网络、服务器或证书；下次同步将重试。') from None

    def page(self, url, require_session=False):
        status, _, body, final_url = self.request('GET', url, follow=True)
        if require_session and status == 401:
            raise LoginRequired('网盘会话已失效，需要重新登录。')
        if status != 200:
            raise SyncError('登录页面请求失败：HTTP ' + str(status))
        page = PageParser()
        page.feed(body.decode('utf-8', 'replace'))
        return page, final_url

    def submit_auth_form(self, form, page_url, values):
        action = login_action(page_url, form['action'])
        fields = dict(form['fields'])
        fields.update(values)
        payload = urllib.parse.urlencode(fields).encode('utf-8')
        try:
            return self.request('POST', action, payload,
                {'Content-Type': 'application/x-www-form-urlencoded',
                 'Referer': page_url, 'Origin': urllib.parse.urlunsplit(urllib.parse.urlsplit(action)[:2] + ('', '', ''))}, follow=True)
        finally:
            fields.clear()
            payload = None

    def complete_totp(self, challenge, page_url, allow_totp):
        form, field = challenge
        # Validate the form destination before requesting a sensitive code.
        login_action(page_url, form['action'])
        automatic = bool(self.config.get('TotpSecret'))
        if not automatic and not allow_totp:
            self.log('TOTP_REQUIRED 登录还需要 TOTP；请在交互终端重新登录并输入动态码。')
            raise SecondFactorRequired('账密步骤之后需要 TOTP；当前环境不能交互输入，请在 Python 菜单选择 1 或 6 登录。')
        if automatic:
            self.log('TOTP_AUTO 检测到 CAS 二次认证，使用本地密钥生成动态码。')
            try:
                code = self.automatic_totp()
            except MemoryPressureError:
                raise
            except (SyncError, ValueError, KeyError, OverflowError):
                self.log('TOTP_SETTINGS_ERROR 本地 TOTP 设置或系统时间无效，未提交动态码。')
                raise SecondFactorRequired('TOTP 设置或系统时间无效，请在菜单 8 检查密钥和参数，并确认电脑时间准确。') from None
        else:
            print('CAS 需要 TOTP 二次认证，请输入认证器当前的动态码。')
            try:
                code = getpass.getpass('TOTP 动态码（输入不显示；回车取消）：').strip().replace(' ', '')
            except EOFError:
                raise SecondFactorRequired('无法读取 TOTP 动态码，请在交互终端重新登录。') from None
        if not code:
            raise SecondFactorRequired('已取消 TOTP 验证，尚未取得网盘登录会话。')
        if len(code) not in (6, 8) or not all('0' <= char <= '9' for char in code):
            raise TotpRejected('TOTP 动态码应为 6 或 8 位数字，未提交验证码。')
        try:
            result = self.submit_auth_form(form, page_url, {field: code})
        finally:
            code = None
        status, _, body, final = result
        returned = PageParser()
        returned.feed(body.decode('utf-8', 'replace'))
        if status != 200 or totp_challenge(returned, final):
            self.log('TOTP_REJECTED 动态码未通过或已过期；未自动重复提交。')
            raise TotpRejected('TOTP 动态码未通过或已过期，请检查电脑时间、密钥及参数后重新登录。')
        if urllib.parse.urlsplit(final).hostname != 'fileshare-sz.tp-link.com':
            raise SecondFactorRequired('TOTP 提交后仍停留在认证服务器，可能还有其他认证步骤。')
        return result

    def login(self, username=None, password=None, allow_totp=True, check_folders=True):
        page, page_url = self.page(SERVER + '/index.php/login')
        if urllib.parse.urlsplit(page_url).hostname == 'fileshare-sz.tp-link.com' and page.request_token:
            self.discard_auth_cookies()
            self.verify(check_folders=check_folders)
            self.save_session()
            print('当前网页会话有效，已刷新保存；未上传文件。')
            return
        challenge = totp_challenge(page, page_url)
        if challenge:
            self.complete_totp(challenge, page_url, allow_totp)
            self.discard_auth_cookies()
            self.verify(check_folders=check_folders)
            self.save_session()
            print('TOTP 验证成功，会话已加密保存；未上传文件。')
            return
        forms = [form for form in page.forms if form['method'] == 'post' and
                 'password' in form['inputs'] and any(key in form['inputs'] for key in ('username', 'user'))]
        if len(forms) != 1:
            raise SyncError('未找到唯一的普通登录表单；当前页面结构或认证方式不受支持。')
        form = forms[0]
        if any(kind not in ('hidden', 'submit') and any(word in key.lower() for word in ('captcha', 'otp', 'token'))
               for key, kind in form['inputs'].items()):
            raise SyncError('账密页包含其他验证码或混合认证字段，当前无法处理该表单。')
        action = login_action(page_url, form['action'])
        print('认证服务器：' + urllib.parse.urlsplit(action).hostname)
        if username is None and password is None:
            username = input('统一认证用户名：').strip()
            password = getpass.getpass('统一认证密码：')
        if not username or not password:
            raise SyncError('账号或密码为空，已取消。')
        values = {'username' if 'username' in form['inputs'] else 'user': username, 'password': password}
        if page.request_token and 'requesttoken' not in form['fields'] and urllib.parse.urlsplit(action).hostname != 'logincas.tp-link.com':
            values['requesttoken'] = page.request_token
        try:
            status, _, body, final = self.submit_auth_form(form, page_url, values)
        finally:
            # Clear transient form values. Persistent credentials are handled only by configure_login.
            values.clear()
            password = None
        returned = PageParser()
        returned.feed(body.decode('utf-8', 'replace'))
        challenge = totp_challenge(returned, final)
        if status == 200 and challenge:
            status, _, _, final = self.complete_totp(challenge, final, allow_totp)
        if status != 200 or urllib.parse.urlsplit(final).hostname != 'fileshare-sz.tp-link.com':
            raise LoginRequired('网页登录未完成，请核对账号密码及 CAS 返回的认证步骤。')
        # CAS's SSO cookie grants broader access: discard it and persist only this file server's cookies.
        self.discard_auth_cookies()
        self.verify(check_folders=check_folders)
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

    def load_session(self, check_folders=True):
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
        self.verify(check_folders=check_folders)

    def verify(self, check_folders=True):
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
        if check_folders:
            for job in sync_jobs(self.config):
                if job['Enabled']:
                    self.assert_job_parent(job)

    def assert_job_parent(self, job):
        parent_path = job['RemotePath'].rsplit('/', 1)[0] or '/'
        parent = self.stat(parent_path)
        if not parent or not parent['directory']:
            raise SyncError('云盘目标的父目录不存在或不可读：' + parent_path)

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

    def once(self, skip_wait=False):
        try:
            if skip_wait:
                self.log('MANUAL 立即检查全部启用任务，跳过本轮静默等待；仍遵守首次同步和增量规则。')
            return self._once_with_relogin(skip_wait=skip_wait)
        except MemoryError:
            gc.collect()
            raise MemoryPressureError('本轮同步内存不足，已中止本轮；下次同步将重试。') from None

    def _once_with_relogin(self, skip_wait=False):
        try:
            return self._once(skip_wait=skip_wait)
        except LoginRequired as reason:
            with sync_lock(self.runtime):
                self.auto_login(reason)
            # Outside the except/try: authentication failures here cannot trigger another login.
            return self._once(skip_wait=skip_wait)

    def _once(self, skip_wait=False):
        with sync_lock(self.runtime):
            self.config = read_config(self.root)
            jobs = [job for job in sync_jobs(self.config) if job['Enabled']]
            if not jobs:
                self.log('DONE 没有启用的同步任务。')
                return 0, 0
            ready, failures, errors = [], 0, []
            for job in jobs:
                if Path(job['SourcePath']).is_dir():
                    ready.append(job)
                else:
                    failures += 1
                    errors.append(job['Name'] + ' 来源目录不可访问')
                    self.log('ERROR {} 来源目录不可访问：{}'.format(job['Name'], job['SourcePath']))
            if not ready:
                raise SyncError('来源目录不可访问，本轮没有可执行的任务。')
            self.load_session(check_folders=False)
            state_path = self.runtime / 'web-state.json'
            state = load_sync_state(state_path)
            uploaded = unchanged = baselined = 0
            for job in ready:
                try:
                    counts = self.sync_job(job, state, state_path, skip_wait=skip_wait)
                    uploaded += counts[0]
                    unchanged += counts[1]
                    baselined += counts[2]
                    failures += counts[3]
                    if counts[3]:
                        errors.append('{} 有 {} 个文件失败'.format(job['Name'], counts[3]))
                except LoginRequired:
                    raise
                except (SyncError, OSError) as error:
                    failures += 1
                    errors.append(job['Name'] + ': ' + str(error))
                    self.log('ERROR {}: {}'.format(job['Name'], error))
            self.save_sync_state(state_path, state)
            self.save_session()
            self.log('DONE uploaded={} unchanged={} failed={} baseline={}'.format(uploaded, unchanged, failures, baselined))
            if failures:
                raise SyncError('有任务或文件失败，下次同步会重新检查；其他任务已继续处理。' + '；'.join(errors[:3]))
            return uploaded, unchanged

    def save_sync_state(self, path, state):
        atomic_write(path, json.dumps(state, ensure_ascii=False).encode('utf-8'))

    def quiet_ready(self, job, snapshot, signature, skip_wait=False):
        now = time.time()
        observed = snapshot.get('settling', {})
        since = observed.get('since')
        if (observed.get('signature') != signature or not isinstance(since, (int, float)) or now < since):
            since = now
            snapshot['settling'] = {'signature': signature, 'since': since}
        elapsed = now - since
        if not skip_wait and elapsed < job['QuietSeconds']:
            self.log('WAITING {} 连续无变化 {} 秒，需 {} 秒；本轮不上传。'.format(
                job['Name'], max(0, int(elapsed)), job['QuietSeconds']))
            return False
        return True

    def reset_quiet(self, job, snapshot):
        source = Path(job['SourcePath'])
        entries = source_entries(source)
        snapshot['settling'] = {'signature': directory_signature(source, entries), 'since': time.time()}
        self.log('WAITING {} 检测到目录仍在更新，重新计时。'.format(job['Name']))

    def record_baseline(self, job, entries, announce=True):
        source = Path(job['SourcePath'])
        signature = directory_signature(source, entries)
        files = {}
        if announce:
            self.log('BASELINE_START {} 正在记录现有文件，不上传。'.format(job['Name']))
        for path, directory in entries:
            if directory:
                continue
            with path.open('rb') as stream:
                before = os.fstat(stream.fileno())
                checksum = digest(stream)
                after = os.fstat(stream.fileno())
            if before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns:
                raise SourceChanged('建立基线时文件发生变化，请下一轮重试：' + str(path))
            files[path.relative_to(source).as_posix()] = {'hash': checksum, 'etag': '', 'baseline': True}
            if len(files) % 1000 == 0:
                self.log('{} {} recorded={}'.format('BASELINE_PROGRESS' if announce else 'SCAN_PROGRESS', job['Name'], len(files)))
        if directory_signature(source, source_entries(source)) != signature:
            raise SourceChanged('建立基线期间目录发生变化，请下一轮重试。')
        directories = [path.relative_to(source).as_posix() for path, directory in entries if directory]
        return {'scope': job_scope(job, self.dav_base), 'initialized': True, 'files': files,
                'directories': directories, 'tree_hash': content_tree(files, directories),
                'settling': {'signature': signature, 'since': time.time()}}

    def baseline_job(self, index):
        with sync_lock(self.runtime):
            self.config = read_config(self.root)
            jobs = sync_jobs(self.config)
            if not 0 <= index < len(jobs):
                raise SyncError('任务编号无效。')
            job = jobs[index]
            entries = source_entries(Path(job['SourcePath']))
            try:
                self.load_session(check_folders=False)
            except LoginRequired as reason:
                self.auto_login(reason)
            self.assert_job_parent(job)
            path = self.runtime / 'web-state.json'
            state = load_sync_state(path)
            snapshot = self.record_baseline(job, entries)
            state['jobs'][scope_key(snapshot['scope'])] = snapshot
            self.save_sync_state(path, state)
            self.save_session()
            self.log('BASELINE_DONE {} recorded={} uploaded=0'.format(job['Name'], len(snapshot['files'])))

    def sync_job(self, job, state, state_path, skip_wait=False):
        source = Path(job['SourcePath'])
        entries = source_entries(source)  # Complete this job's enumeration before remote writes.
        self.assert_job_parent(job)
        scope = job_scope(job, self.dav_base)
        key = scope_key(scope)
        previous = state['jobs'].get(key)
        snapshot = previous or {'scope': scope, 'initialized': False, 'files': {}}
        signature = directory_signature(source, entries)
        if not self.quiet_ready(job, snapshot, signature, skip_wait=skip_wait):
            state['jobs'][key] = snapshot
            self.save_sync_state(state_path, state)
            return 0, 0, 0, 0
        if (not previous or not previous.get('initialized')) and job['InitialSync'] == 'skip_existing':
            baseline = self.record_baseline(job, entries)
            baseline['settling'] = snapshot['settling']
            state['jobs'][key] = baseline
            self.save_sync_state(state_path, state)
            self.log('BASELINE_DONE {} recorded={} uploaded=0'.format(job['Name'], len(baseline['files'])))
            return 0, len(baseline['files']), len(baseline['files']), 0
        state['jobs'][key] = snapshot
        if job['UploadAsZip']:
            return self.sync_archive(job, snapshot, entries, signature, state, state_path)
        # Recheck immediately before this batch starts writing to the remote folder.
        if directory_signature(source, source_entries(source)) != signature:
            self.reset_quiet(job, snapshot)
            self.save_sync_state(state_path, state)
            return 0, 0, 0, 0
        present = {path.relative_to(source).as_posix() for path, directory in entries if not directory}
        for missing in set(snapshot['files']) - present:
            del snapshot['files'][missing]  # Forget local deletions without deleting remote data.
        target = job['RemotePath']
        directories = set()

        def ensure_path(relative=''):
            current = target
            for part in ([''] + relative.split('/') if relative else ['']):
                if part:
                    current += '/' + part
                if current not in directories:
                    self.ensure_directory(current)
                    directories.add(current)

        if job['InitialSync'] == 'upload_all':
            ensure_path()
        uploaded = unchanged = failed = 0
        for path, directory in entries:
            relative = path.relative_to(source).as_posix()
            remote_path = target + '/' + relative
            try:
                if directory:
                    if job['InitialSync'] == 'upload_all':
                        ensure_path(relative)
                    continue
                with path.open('rb') as stream:
                    before = os.fstat(stream.fileno())
                    checksum = digest(stream)
                    stream.seek(0)
                    old = snapshot['files'].get(relative, {})
                    if old.get('baseline') and old.get('hash') == checksum:
                        unchanged += 1
                        continue
                    remote = self.stat(remote_path)
                    if remote and remote['directory']:
                        raise SyncError('远端存在同名目录。')
                    if (remote and old.get('hash') == checksum and remote['size'] == before.st_size
                            and old.get('etag') and old['etag'] == remote['etag']):
                        unchanged += 1
                        continue
                    ensure_path(relative.rsplit('/', 1)[0] if '/' in relative else '')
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
                snapshot['files'][relative] = {'hash': checksum, 'etag': verified['etag'], 'baseline': False}
                self.save_sync_state(state_path, state)
                uploaded += 1
                self.log('UPLOADED ' + relative)
            except LoginRequired:
                raise
            except (SyncError, OSError) as error:
                failed += 1
                self.log('ERROR {}: {}'.format(relative, error))
        self.save_sync_state(state_path, state)
        if not failed:
            snapshot['initialized'] = True
            snapshot['directories'] = [path.relative_to(source).as_posix() for path, directory in entries if directory]
            snapshot['tree_hash'] = content_tree(snapshot['files'], snapshot['directories'])
            self.save_sync_state(state_path, state)
        self.log('JOB_DONE {} uploaded={} unchanged={} failed={}'.format(job['Name'], uploaded, unchanged, failed))
        return uploaded, unchanged, 0, failed

    def write_snapshot_zip(self, job, entries, hashes, path):
        source = Path(job['SourcePath'])
        folder = archive_folder_name(job)
        with zipfile.ZipFile(str(path), 'w', compression=zipfile.ZIP_DEFLATED, allowZip64=True) as archive:
            archive.writestr(zipfile.ZipInfo(folder + '/'), b'')
            for item, directory in entries:
                relative = item.relative_to(source).as_posix()
                if directory:
                    archive.writestr(zipfile.ZipInfo(folder + '/' + relative + '/'), b'')
                    continue
                with item.open('rb') as incoming:
                    before = os.fstat(incoming.fileno())
                    stamp = time.localtime(before.st_mtime)[:6]
                    if stamp[0] < 1980 or stamp[0] > 2107:
                        stamp = (1980, 1, 1, 0, 0, 0)
                    info = zipfile.ZipInfo(folder + '/' + relative, stamp)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.file_size = before.st_size
                    actual = hashlib.sha256()
                    with archive.open(info, 'w', force_zip64=True) as outgoing:
                        for block in iter(lambda: incoming.read(1024 * 1024), b''):
                            outgoing.write(block)
                            actual.update(block)
                    after = os.fstat(incoming.fileno())
                if (before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns
                        or actual.hexdigest() != hashes[relative]['hash']):
                    raise SourceChanged('压缩期间文件发生变化：' + relative)

    def next_archive_path(self, job):
        stem = job['ArchiveNamePrefix'] + '_' + archive_timestamp()
        number = 1
        while True:
            name = stem + ('' if number == 1 else '_{:03d}'.format(number)) + '.zip'
            remote = job['RemotePath'] + '/' + name
            if self.stat(remote) is None:
                return name, remote
            number += 1

    def sync_archive(self, job, snapshot, entries, signature, state, state_path):
        source = Path(job['SourcePath'])
        try:
            captured = self.record_baseline(job, entries, announce=False)
            previous_tree = snapshot.get('tree_hash')
            if previous_tree is None and snapshot.get('initialized'):
                previous_tree = content_tree(snapshot['files'], snapshot.get('directories', captured['directories']))
            if snapshot.get('initialized') and previous_tree == captured['tree_hash']:
                snapshot['directories'] = captured['directories']
                snapshot['tree_hash'] = captured['tree_hash']
                self.save_sync_state(state_path, state)
                return 0, len(captured['files']), 0, 0
            with tempfile.TemporaryDirectory(prefix='demo-sync-zip-') as directory:
                zipped = Path(directory) / 'snapshot.zip'
                self.log('ARCHIVE_START {} 打包整个本地目录。'.format(job['Name']))
                self.write_snapshot_zip(job, entries, captured['files'], zipped)
                if directory_signature(source, source_entries(source)) != signature:
                    raise SourceChanged('打包后目录又发生变化。')
                self.ensure_directory(job['RemotePath'])
                name, remote = self.next_archive_path(job)
                # The naming checks may involve network waits; verify again before PUT.
                if directory_signature(source, source_entries(source)) != signature:
                    raise SourceChanged('上传前目录又发生变化。')
                size = zipped.stat().st_size
                with zipped.open('rb') as outgoing:
                    _, headers, _, _ = self.dav('PUT', remote, outgoing,
                        {'Content-Type': 'application/zip', 'Content-Length': str(size), 'If-None-Match': '*'})
                verified = self.stat(remote)
                etag = next((value for key, value in headers.items() if key.lower() == 'etag'), '')
                if (not verified or verified['directory'] or verified['size'] != size
                        or (etag and verified['etag'] != etag)):
                    raise SyncError('压缩包上传后大小或 ETag 验证失败，下轮重试。')
                for item in captured['files'].values():
                    item.update({'baseline': False, 'archive': name})
                snapshot.update({'initialized': True, 'files': captured['files'],
                                 'directories': captured['directories'], 'tree_hash': captured['tree_hash'],
                                 'last_archive': name})
                self.save_sync_state(state_path, state)
                self.log('ARCHIVE_UPLOADED {} {} files={} bytes={}'.format(job['Name'], name, len(captured['files']), size))
                return 1, 0, 0, 0
        except SourceChanged:
            self.reset_quiet(job, snapshot)
            self.save_sync_state(state_path, state)
            return 0, 0, 0, 0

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
            print('TOTP 动态码：' + ('本机自动生成' if self.config.get('TotpSecret') else '需要时手动输入'))
            print(
                '1. 网页登录并验证（不上传）\n'
                '2. 验证已保存会话\n'
                '3. 手动更新全部启用的任务（立即检查，跳过静默等待）\n'
                '4. 自动更新（保持窗口开启；Ctrl+C 停止）\n'
                '5. 设置第一组本地和云盘文件夹\n'
                '6. 保存账号密码并开启自动重新登录\n'
                '7. 关闭自动重新登录并清除保存的账号密码\n'
                '8. 设置 TOTP 密钥（本机自动生成动态码）\n'
                '9. 清除 TOTP 密钥（改为手动输入）\n'
                '10. 管理任务 / 首次同步 / 压缩上传 / 静默等待\n'
                '0. 返回')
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
                    self.once(skip_wait=True)
                elif choice == '4':
                    self.watch()
                elif choice == '5':
                    self.configure_folders()
                elif choice == '6':
                    self.configure_login()
                elif choice == '7':
                    self.forget_login()
                elif choice == '8':
                    self.configure_totp()
                elif choice == '9':
                    self.forget_totp()
                elif choice == '10':
                    self.manage_jobs()
                else:
                    print('请输入 0 到 10。')
            except KeyboardInterrupt:
                print('\n操作已取消。')
            except (SyncError, OSError, ValueError) as error:
                print('操作失败：' + str(error))


def main():
    parser = argparse.ArgumentParser(description='CAS 网页会话登录和单向上传；支持保存账号密码并自动重新登录。')
    group = parser.add_mutually_exclusive_group()
    for action in ('login', 'check', 'once', 'watch', 'menu', 'configure', 'save-login', 'forget-login', 'configure-totp', 'forget-totp', 'manage-jobs'):
        group.add_argument('--' + action, action='store_true')
    parser.add_argument('--skip-wait', action='store_true', help='与 --once 合用：手动立即检查，跳过本轮静默等待')
    args = parser.parse_args()
    if args.skip_wait and not args.once:
        parser.error('--skip-wait 必须与 --once 一起使用。')
    try:
        client = WebSync()
        if args.manage_jobs:
            client.manage_jobs()
        elif args.configure_totp:
            client.configure_totp()
        elif args.forget_totp:
            client.forget_totp()
        elif args.save_login:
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
            client.once(skip_wait=args.skip_wait)
        elif args.watch:
            client.watch()
        else:
            client.menu()
        return 0
    except KeyboardInterrupt:
        print('\n操作已取消。')
        return 130
    except LoginRequired as error:
        print('认证未完成：' + str(error))
        return 2
    except (SyncError, OSError, ValueError) as error:
        print('操作失败：' + str(error))
        return 1


if __name__ == '__main__':
    sys.exit(main())
