"""Headless offline UI test against a script-stripped copy of the supplied HTML.

Uses fictional passwords and the real extension in a fresh headless Edge profile.
No original router JavaScript is executed and no real router is contacted.
"""
import base64
import html
import json
import mimetypes
import re
import subprocess
import threading
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import websocket

ROOT = Path(__file__).resolve().parents[2]
EXTENSION = ROOT / 'tplink-password-helper'
TESTS = Path(__file__).resolve().parent
SOURCE = Path(r'\\192.168.250.50\Downloads\TP-LinkBox 7.html')
ASSETS = SOURCE.parent / 'TP-LinkBox 7_files'
OUTPUT = TESTS / 'artifacts'
OUTPUT.mkdir(exist_ok=True)


class Snapshot(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            self.skip += 1
            return
        if self.skip or tag in ('base', 'iframe', 'frame', 'object', 'embed'):
            return
        values = dict(attrs)
        if tag == 'meta' and 'http-equiv' in values:
            return
        safe = []
        for key, value in attrs:
            if key.startswith('on') or key in ('value', 'action', 'formaction', 'srcdoc', 'integrity', 'nonce'):
                continue
            if key in ('src', 'href', 'srcset') and value:
                if key == 'srcset':
                    continue
                if value.startswith('./TP-LinkBox 7_files/'):
                    value = '/snapshot-assets/' + urllib.parse.quote(value.split('/TP-LinkBox 7_files/', 1)[1])
                elif value.startswith(('http:', 'https:', '//', 'javascript:')):
                    value = '#'
            safe.append(key if value is None else '{}="{}"'.format(key, html.escape(value, quote=True)))
        self.out.append('<{}{}>'.format(tag, (' ' + ' '.join(safe)) if safe else ''))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == 'script':
            self.skip = max(0, self.skip - 1)
            return
        if not self.skip and tag not in ('iframe', 'frame', 'object', 'embed'):
            self.out.append('</{}>'.format(tag))

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

    def handle_entityref(self, name):
        if not self.skip:
            self.out.append('&{};'.format(name))

    def handle_charref(self, name):
        if not self.skip:
            self.out.append('&#{};'.format(name))


parsed = Snapshot()
parsed.feed(SOURCE.read_text(encoding='utf-8', errors='replace'))
snapshot = ''.join(parsed.out)
scripts = '<script src="/test-instrumentation.js"></script>'
snapshot = re.sub(r'</body>', scripts + '</body>', snapshot, count=1, flags=re.I)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route = urllib.parse.unquote(urllib.parse.urlsplit(self.path).path)
        content_type = 'text/javascript; charset=utf-8'
        if route in ('/', '/login.html'):
            body = snapshot.encode('utf-8')
            content_type = 'text/html; charset=utf-8'
        elif route == '/test-instrumentation.js':
            body = b'''globalThis.testLoginClicks=0; globalThis.testFieldEvents=[];
            document.addEventListener('click',e=>{if(e.target.closest('#pc-login-btn,#ph-login-btn'))testLoginClicks++;});
            for(const name of ['input','change','keyup'])document.addEventListener(name,e=>{
              if(['pc-login-password','ph-login-password'].includes(e.target.id))testFieldEvents.push({type:name,id:e.target.id});});'''
        elif route.lstrip('/') in ('background.js', 'ui.js', 'content.js'):
            body = (EXTENSION / route.lstrip('/')).read_bytes()
        elif route.startswith('/snapshot-assets/'):
            file = (ASSETS / route[len('/snapshot-assets/'):]).resolve()
            if ASSETS.resolve() not in file.parents or not file.is_file() or file.suffix in ('.download', '.html', '.js'):
                self.send_error(404)
                return
            body = file.read_bytes()
            content_type = mimetypes.guess_type(str(file))[0] or 'application/octet-stream'
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class CDP:
    def __init__(self, url=None, root=None, session=None):
        self.root = root or self
        self.session = session
        if root:
            self.ws = root.ws
            self.errors = root.errors
        else:
            self.ws = websocket.create_connection(url, timeout=10, suppress_origin=True)
            self.counter = 0
            self.errors = []

    def attach(self, target):
        session = self.root.call('Target.attachToTarget', {'targetId': target, 'flatten': True})['sessionId']
        child = CDP(root=self.root, session=session)
        child.call('Runtime.enable')
        return child

    def call(self, method, params=None):
        self.root.counter += 1
        request_id = self.root.counter
        payload = {'id': request_id, 'method': method, 'params': params or {}}
        if self.session:
            payload['sessionId'] = self.session
        self.ws.send(json.dumps(payload))
        while True:
            message = json.loads(self.ws.recv())
            if message.get('method') == 'Runtime.exceptionThrown':
                self.errors.append(message['params']['exceptionDetails'].get('text'))
            if message.get('id') == request_id:
                if 'error' in message:
                    raise RuntimeError(str(message['error']))
                return message.get('result', {})

    def evaluate(self, expression):
        result = self.call('Runtime.evaluate', {'expression': expression, 'returnByValue': True, 'awaitPromise': True})
        if 'exceptionDetails' in result:
            raise RuntimeError(str(result['exceptionDetails']))
        return result['result'].get('value')

    def shadow(self):
        tree = self.call('DOM.getDocument', {'depth': -1, 'pierce': True})['root']
        def find(node):
            attrs = node.get('attributes', [])
            if any(name in attrs for name in ('tplink-password-helper-host', 'manager')) and node.get('shadowRoots'):
                return node['shadowRoots'][0]['nodeId']
            for child in node.get('children', []) + node.get('shadowRoots', []):
                result = find(child)
                if result:
                    return result
        return find(tree)

    def find(self, selector):
        root = self.shadow()
        try:
            return self.call('DOM.querySelector', {'nodeId': root, 'selector': selector}).get('nodeId', 0) if root else 0
        except RuntimeError as error:
            if 'Could not find node' in str(error):
                return 0  # A render occurred between the two CDP requests.
            raise

    def wait_for(self, selector, timeout=8):
        end = time.time() + timeout
        while time.time() < end:
            node = self.find(selector)
            if node:
                return node
            time.sleep(.08)
        raise AssertionError('UI element not found: ' + selector)

    def click(self, selector):
        node = self.wait_for(selector)
        obj = self.call('DOM.resolveNode', {'nodeId': node})['object']['objectId']
        self.call('Runtime.callFunctionOn', {'objectId': obj, 'functionDeclaration': 'function(){this.click();}'})

    def fill(self, selector, text):
        node = self.wait_for(selector)
        obj = self.call('DOM.resolveNode', {'nodeId': node})['object']['objectId']
        self.call('Runtime.callFunctionOn', {'objectId': obj, 'functionDeclaration': 'function(value){this.value=value;this.dispatchEvent(new Event("input",{bubbles:true}));this.dispatchEvent(new Event("change",{bubbles:true}));}', 'arguments': [{'value': text}]})

    def text(self):
        root = self.shadow()
        obj = self.call('DOM.resolveNode', {'nodeId': root})['object']['objectId']
        result = self.call('Runtime.callFunctionOn', {'objectId': obj, 'functionDeclaration': 'function(){return Array.from(this.querySelectorAll("h2,.notice,.name,.empty")).map(n=>n.textContent).join("\\n");}', 'returnByValue': True})
        return result['result']['value']

    def screenshot(self, name):
        result = self.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': False})
        (OUTPUT / name).write_bytes(base64.b64decode(result['data']))



server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
profile = OUTPUT / ('edge-profile-' + str(int(time.time() * 1000)))
browser = subprocess.Popen([
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new',
    '--remote-debugging-port=0', '--user-data-dir=' + str(profile), '--no-first-run',
    '--no-default-browser-check', '--disable-background-networking', '--disable-sync',
    '--no-proxy-server', '--host-resolver-rules=MAP tplinkmodem.net 127.0.0.1',
    '--load-extension=' + str(EXTENSION), '--window-size=1440,1050', 'about:blank'
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
root = None
checks = []

try:
    active = profile / 'DevToolsActivePort'
    for _ in range(150):
        if active.exists():
            break
        time.sleep(.1)
    active_lines = active.read_text().splitlines()
    port = int(active_lines[0])
    root = CDP('ws://127.0.0.1:' + str(port) + active_lines[1])
    targets = root.call('Target.getTargets')['targetInfos']
    page_target = next(t for t in targets if t['type'] == 'page' and t['url'] == 'about:blank')
    page = root.attach(page_target['targetId'])
    page.call('Page.enable')
    page.call('Network.enable')
    # This hostname is explicitly mapped to our local HTTP fixture, never the router.
    url = 'http://tplinkmodem.net:{}/login.html'.format(server.server_port)
    page.call('Page.navigate', {'url': url})

    last_manager_target = [None]
    def manager_frame():
        end = time.time() + 10
        while time.time() < end:
            targets = root.call('Target.getTargets')['targetInfos']
            candidates = [t for t in targets if t['type'] == 'iframe' and t['url'].endswith('/manager.html') and t['url'].startswith('chrome-extension://') and t['targetId'] != last_manager_target[0]]
            if candidates:
                try:
                    child = root.attach(candidates[-1]['targetId'])
                except RuntimeError:
                    time.sleep(.1)
                    continue
                last_manager_target[0] = candidates[-1]['targetId']
                return child
            time.sleep(.1)
        raise AssertionError('Real extension manager iframe was not found: ' + str([(t['type'], t['url']) for t in targets]))

    ui = manager_frame()
    ui.wait_for('#master-confirm')
    assert page.evaluate('document.querySelector("#tplink-password-helper-host").shadowRoot === null')
    assert ui.evaluate('location.protocol === "chrome-extension:" && window.parent !== window')
    checks.append('Real unpacked extension auto popup; management UI uses an isolated extension-origin iframe')

    ui.fill('#master-password', 'Fictional-master-2026!')
    ui.fill('#master-confirm', 'Fictional-master-2026!')
    ui.click('form button[type=submit]')
    ui.wait_for('.toolbar')
    checks.append('Create encrypted vault using real chrome.storage.local and session APIs')

    def add(label, password):
        ui.click('.toolbar .primary')
        ui.fill('#entry-label', label)
        ui.fill('#entry-password', password)
        ui.click('form button[type=submit]')
        ui.wait_for('.toolbar')
        assert label in ui.text()

    add('实验室路由器', 'Fictional-router-A!')
    add('家用路由器', 'Fictional-router-B!')
    time.sleep(.3)
    page.screenshot('password-list.png')
    assert ui.evaluate('chrome.storage.local.get(null).then(x=>!JSON.stringify(x).includes("Fictional-router-A!"))')
    checks.append('Add entries; names and passwords are encrypted in persistent extension storage')

    ui.fill('input[type=search]', '家用')
    assert '家用路由器' in ui.text() and '实验室路由器' not in ui.text()
    ui.fill('input[type=search]', '')
    ui.click('button[aria-label="修改 实验室路由器"]')
    ui.wait_for('#entry-password')
    ui.fill('#entry-label', '实验室路由器（已更新）')
    ui.fill('#entry-password', 'Fictional-updated-password!')
    ui.click('form button[type=submit]')
    ui.wait_for('.toolbar')
    checks.append('Search and edit saved entries')

    ui.click('button[aria-label="填入并登录 实验室路由器（已更新）"]')
    time.sleep(.4)
    assert page.evaluate('document.getElementById("pc-login-password").value === "Fictional-updated-password!"')
    assert page.evaluate('testLoginClicks === 1'), 'Select must click Log in exactly once'
    assert page.evaluate('testFieldEvents.some(x=>x.type==="input") && testFieldEvents.some(x=>x.type==="change") && testFieldEvents.some(x=>x.type==="keyup")')
    assert page.evaluate('Array.from(document.querySelectorAll("#pc-setPwd-new,#pc-setPwd-confirm,#cloud-bind-password,#ph-setPwd-new,#ph-setPwd-confirm")).every(x=>x.value==="")')
    assert page.evaluate('getComputedStyle(document.querySelector("#pc-login-password").closest(".input-container").querySelector(".input-placeholder")).display === "none"')
    page.screenshot('filled-login.png')
    checks.append('Select fills exact PC field, updates placeholder and clicks PC Log in exactly once; other fields untouched')

    page.call('Page.reload')
    ui = manager_frame()
    ui.wait_for('.toolbar')
    assert '实验室路由器（已更新）' in ui.text() and '家用路由器' in ui.text()
    assert page.evaluate('testLoginClicks === 0'), 'Revisiting alone must not submit a password'
    checks.append('Revisit displays saved list; no login until an entry is explicitly selected')

    ui.click('button[aria-label="删除 家用路由器"]')
    ui.click('.buttons .secondary')
    ui.wait_for('.toolbar')
    assert '家用路由器' in ui.text()
    ui.click('button[aria-label="删除 家用路由器"]')
    ui.click('.buttons .danger')
    ui.wait_for('.toolbar')
    assert '家用路由器' not in ui.text()
    checks.append('Delete cancel and confirm')

    page.evaluate('document.getElementById("pc-login-btn").disabled=true')
    ui.click('button[aria-label="填入并登录 实验室路由器（已更新）"]')
    end = time.time() + 5
    while time.time() < end and '不可用' not in ui.text():
        time.sleep(.1)
    assert '不可用' in ui.text() and page.evaluate('testLoginClicks===0')
    page.evaluate('document.getElementById("pc-login-btn").disabled=false')
    checks.append('Disabled or locked login button prevents submission')

    ui.click('.footer button')
    ui.wait_for('#master-password')
    ui.fill('#master-password', 'Wrong-master-password')
    ui.click('form button[type=submit]')
    end = time.time() + 8
    while time.time() < end and '不正确' not in ui.text():
        time.sleep(.1)
    assert '不正确' in ui.text()
    ui.fill('#master-password', 'Fictional-master-2026!')
    ui.click('form button[type=submit]')
    ui.wait_for('.toolbar')
    checks.append('Lock and wrong/correct unlock retain entries')

    ui.evaluate('chrome.storage.session.clear()')
    page.call('Page.reload')
    ui = manager_frame()
    ui.wait_for('#master-password')
    assert not ui.find('#master-confirm')
    ui.fill('#master-password', 'Fictional-master-2026!')
    ui.click('form button[type=submit]')
    ui.wait_for('.toolbar')
    assert '实验室路由器（已更新）' in ui.text()
    checks.append('A new session requires unlock and preserves encrypted saved entries')

    ui.click('button[aria-label="关闭密码助手"]')
    page.evaluate('''(() => {
      document.getElementById('pc-login').style.display='none';
      let node=document.getElementById('ph-login-password');
      while(node && node!==document.body){node.style.display='block';node.style.visibility='visible';node.hidden=false;node=node.parentElement;}
    })()''')
    time.sleep(.3)
    page.click('.launcher')
    ui = manager_frame()
    ui.wait_for('.toolbar')
    ui.click('button[aria-label="填入并登录 实验室路由器（已更新）"]')
    time.sleep(.4)
    assert page.evaluate('document.getElementById("ph-login-password").value === "Fictional-updated-password!"')
    assert page.evaluate('document.getElementById("ph-login-user").value === "" && testLoginClicks === 1')
    checks.append('Mobile selection fills mobile password and clicks mobile Log in exactly once')

    assert not root.errors, root.errors
    result = {'passed': True, 'checks': checks, 'fixture': 'Script-stripped user-provided TP-LinkBox 7.html', 'transport': 'Real unpacked extension in a separate headless Edge profile', 'realRouterRequests': False, 'realPasswordsUsed': False}
    (OUTPUT / 'browser-test-result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))
except Exception:
    if root:
        try:
            page.screenshot('failure.png')
            print('UI at failure:', ui.text())
        except Exception:
            pass
    raise
finally:
    if root:
        try:
            root.call('Browser.close')
        except Exception:
            pass
        root.ws.close()
    if browser.poll() is None:
        browser.terminate()
    server.shutdown()
