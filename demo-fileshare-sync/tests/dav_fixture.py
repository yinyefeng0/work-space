"""Local-only WebDAV fixture. No external requests or real credentials."""
import argparse
import base64
import hashlib
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.sax.saxutils import escape

parser = argparse.ArgumentParser()
parser.add_argument('--work', required=True)
args = parser.parse_args()
work = Path(args.work).resolve()
data = work / 'remote'
prefix = '/remote.php/dav/files/test'
data.mkdir(parents=True, exist_ok=True)


def etag(path):
    value = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else 'directory'
    return '"' + value + '"'


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body=b'', headers=None):
        self.send_response(status)
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def route(self):
        length = int(self.headers.get('Content-Length', '0'))
        self.body = self.rfile.read(length)
        decoded = unquote(urlsplit(self.path).path)
        record = {'method': self.command, 'path': decoded}
        with (work / 'requests.jsonl').open('a', encoding='utf-8') as stream:
            stream.write(json.dumps(record, ensure_ascii=False) + '\n')
        expected = 'Basic ' + base64.b64encode(b'test:dummy-test-password').decode('ascii')
        if self.headers.get('Authorization') != expected:
            self.reply(401)
            return None
        if not decoded.startswith(prefix + '/'):
            self.reply(404)
            return None
        relative = decoded[len(prefix):].strip('/')
        path = (data / relative).resolve()
        if os.path.commonpath([str(data), str(path)]) != str(data):
            self.reply(400)
            return None
        control = work / 'control.json'
        if control.exists():
            config = json.loads(control.read_text(encoding='utf-8-sig'))
            if config.get('method') == self.command and config.get('name') == path.name:
                self.reply(int(config.get('status', 403)))
                return None
        return path

    def do_PROPFIND(self):
        path = self.route()
        if path is None:
            return
        if not path.exists():
            self.reply(404)
            return
        collection = '<d:collection/>' if path.is_dir() else ''
        size = path.stat().st_size if path.is_file() else 0
        xml = ('<?xml version="1.0" encoding="utf-8"?>'
               '<d:multistatus xmlns:d="DAV:"><d:response>'
               '<d:propstat><d:prop><d:resourcetype>{}</d:resourcetype>'
               '<d:getetag>{}</d:getetag><d:getcontentlength>{}</d:getcontentlength>'
               '</d:prop><d:status>HTTP/1.1 200 OK</d:status></d:propstat>'
               '</d:response></d:multistatus>').format(collection, escape(etag(path)), size)
        self.reply(207, xml.encode('utf-8'), {'Content-Type': 'application/xml; charset=utf-8'})

    def do_MKCOL(self):
        path = self.route()
        if path is None:
            return
        if path.exists():
            self.reply(405)
        elif not path.parent.is_dir():
            self.reply(409)
        else:
            path.mkdir()
            self.reply(201)

    def do_PUT(self):
        path = self.route()
        if path is None:
            return
        if not path.parent.is_dir():
            self.reply(409)
            return
        if self.headers.get('If-None-Match') == '*' and path.exists():
            self.reply(412)
            return
        match = self.headers.get('If-Match')
        if match and (not path.exists() or match != etag(path)):
            self.reply(412)
            return
        existed = path.exists()
        path.write_bytes(self.body)
        uploaded_etag = etag(path)
        control = work / 'control.json'
        if control.exists():
            config = json.loads(control.read_text(encoding='utf-8-sig'))
            if config.get('after_put_replace_name') == path.name:
                path.write_bytes(b'other writer')
        self.reply(204 if existed else 201, headers={'ETag': uploaded_etag})


server = HTTPServer(('127.0.0.1', 0), Handler)
(work / 'ready.tmp').write_text(str(server.server_port), encoding='ascii')
os.replace(str(work / 'ready.tmp'), str(work / 'ready.txt'))
server.serve_forever()
