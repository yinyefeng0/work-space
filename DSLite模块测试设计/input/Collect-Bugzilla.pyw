"""Read Bugzilla bugs through a separate Edge/Chrome window; Python 3, no extra packages."""
from __future__ import annotations
import argparse, base64, datetime, hashlib, json, os, queue, re, shutil, socket
import struct, subprocess, sys, tempfile, threading, time, urllib.parse, urllib.request, uuid
from pathlib import Path

CONFIG_B64 = "__CONFIG_B64__"
HOST = "bugzilla.tp-link.com"

EXTRACT_JS = r'''async (profile) => {
 const bugId = new URL(location.href).searchParams.get('id');
 if(location.hostname!==profile.host || !/^Bug\s+\d+\s*[–-]/.test(document.title) || !document.getElementById('short_desc'))
  return {ready:false,loggedIn:location.hostname===profile.host && Boolean(document.querySelector('a[href*="logout"],a[href*="relogin"]'))};
 const request=async url=>{
   const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),20000);
   try{
     const response=await fetch(url,{credentials:'same-origin',cache:'no-store',signal:controller.signal});
     if(!response.ok || new URL(response.url).hostname!==profile.host)throw Error('无法读取Bug原文，请确认登录与访问权限');
     return await response.text();
   }finally{clearTimeout(timer);}
 };
 // The page loads each field group asynchronously. Read the complete server
 // export instead of treating document.readyState or Product/Module as complete.
 // Attachment bodies and all authentication tokens are excluded from the output.
 const [xmlText,basicText]=await Promise.all([
   request(`show_bug.cgi?id=${encodeURIComponent(bugId)}&ctype=xml&excludefield=attachmentdata`),
   request(`show_bug.cgi?is_ajax=1&bug_id=${encodeURIComponent(bugId)}&basic_info_loading=1`)
 ]);
 const xml=new DOMParser().parseFromString(xmlText,'application/xml');
 if(xml.querySelector('parsererror') || xml.documentElement.tagName!=='bugzilla')throw Error('Bug XML原文未返回，请确认登录与访问权限');
 const bug=[...xml.getElementsByTagName('bug')].find(b=>[...b.children].some(e=>e.tagName==='bug_id'&&e.textContent.trim()===bugId));
 if(!bug || bug.hasAttribute('error'))throw Error('Bug不存在或当前账号无访问权限');
 const nodes=(parent,tag)=>[...parent.children].filter(e=>e.tagName===tag);
 const value=(parent,tag)=>nodes(parent,tag).map(e=>e.textContent.replace(/\r\n?/g,'\n')).join('\n');
 let markup=basicText;
 try{const data=JSON.parse(basicText);markup=data.divHtml||'';}catch(e){if(basicText.trim().startsWith('{'))throw e;}
 if(!markup.includes('field_label_product'))throw Error('基本信息未返回，请确认登录与访问权限');
 const basic=document.createElement('template');basic.innerHTML=markup;
 basic.content.querySelectorAll('script').forEach(e=>e.remove());
 const find=(root,id)=>root.querySelector('#'+CSS.escape(id));
 const readDOM=id=>{
   const el=find(basic.content,id)||document.getElementById(id);
  if(el){
   if(el.type==='checkbox')return el.checked?'1':'0';
   if(id==='cc' && el.tagName==='SELECT')return [...el.options].map(o=>o.value||o.textContent.trim()).join('\n');
   if('value' in el)return String(el.value??'');
  }
  const special={'__reported':'Reported','__modified':'Modified','__push_to':'Push to'}[id];
   const label=special?[...basic.content.querySelectorAll('.field_label')].find(e=>e.textContent.replace(/\s+/g,' ').trim()===special+':'):find(basic.content,'field_label_'+id)||document.getElementById('field_label_'+id);
   const cell=label?.nextElementSibling || find(basic.content,'field_container_'+id)||document.getElementById('field_container_'+id);
  if(!cell)return '';
  const copy=cell.cloneNode(true);copy.querySelectorAll('script,style,input,select,textarea,button,.edit,.bz_default_hidden').forEach(e=>e.remove());
  return copy.textContent.replace(/\(\s*(edit|History)\s*\)/g,'').replace(/\s+/g,' ').replace(/\bedit\s*$/,'').trim();
 };
 const read=id=>{
   if(id==='__reported')return readDOM(id)||[value(bug,'creation_ts'),nodes(bug,'reporter')[0]?.getAttribute('name')||value(bug,'reporter')].filter(Boolean).join(' by ');
   if(id==='__modified')return readDOM(id)||value(bug,'delta_ts');
   if(id==='__push_to')return readDOM(id);
   if(id==='checkbox_tse_user_must_reply')return /^(1|true|yes)$/i.test(value(bug,'cf_tse_user_must_reply').trim())?'1':'0';
   return nodes(bug,id).length?value(bug,id):readDOM(id);
 };
 const fields=Object.fromEntries(profile.fields.map(f=>[f.key,read(f.source_id)]));
 if(!fields.Summary || !fields.Product || !fields.Module)throw Error('Bug主要字段未加载完整');
 const visible=(field,seen=new Set())=>{
   if(!field.visible_when?.length)return true;
   if(seen.has(field.key))return false;seen.add(field.key);
   return field.visible_when.some(c=>c.values.includes(String(fields[c.key]||''))&&visible(profile.fields.find(f=>f.key===c.key)||{},new Set(seen)));
 };
 const missing_required=profile.fields.filter(f=>f.required&&visible(f)&&(!String(fields[f.key]).trim()||['---','--'].includes(String(fields[f.key]).trim()))).map(f=>f.key);
 const attachments=nodes(bug,'attachment').map(a=>({
   name:value(a,'desc')||value(a,'filename')||value(a,'attachid'),
   url:new URL('attachment.cgi?id='+encodeURIComponent(value(a,'attachid')),location.href).href
 }));
 const seen=new Set();
 const descriptions=nodes(bug,'long_desc');
 const comments=descriptions.map((c,index)=>({
   id:'c'+(descriptions.length-index-1),author:nodes(c,'who')[0]?.getAttribute('name')||value(c,'who'),
   date:value(c,'bug_when'),text:value(c,'thetext')
 }));
 return {ready:true,id:bugId,url:location.href,fields,missing_required,
  comments,attachments:attachments.filter(a=>!seen.has(a.url)&&seen.add(a.url))};
}'''

def parse_ids(text):
    ids=[]
    for token in re.split(r"[\s,，;；]+", text.strip()):
        if not token:continue
        if re.fullmatch(r"[1-9]\d{0,8}",token):value=token
        elif token.startswith(('https://','http://')):
            u=urllib.parse.urlsplit(token)
            if u.hostname!=HOST or u.path!='/show_bug.cgi':raise ValueError('只接受本公司Bugzilla的Bug链接。')
            value=urllib.parse.parse_qs(u.query).get('id',[''])[0]
            if not re.fullmatch(r"[1-9]\d{0,8}",value):raise ValueError('Bug链接中缺少有效ID。')
        else:raise ValueError('请使用Bug ID或完整Bug链接，以换行、空格或逗号分隔。')
        if value not in ids:ids.append(value)
    if not ids:raise ValueError('请先输入Bug列表。')
    if len(ids)>1000:raise ValueError('单次最多采集1000个Bug。')
    return ids

class CDP:
    """Minimal loopback WebSocket client for Chrome DevTools Protocol."""
    def __init__(self,url):
        u=urllib.parse.urlsplit(url)
        if u.scheme!='ws' or u.hostname not in ('127.0.0.1','localhost'):raise ValueError('调试连接必须位于本机。')
        self.sock=socket.create_connection((u.hostname,u.port),timeout=30);self.buffer=b'';self.next_id=0
        key=base64.b64encode(os.urandom(16)).decode()
        request=f'GET {u.path} HTTP/1.1\r\nHost: {u.netloc}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'
        self.sock.sendall(request.encode());response=b''
        while b'\r\n\r\n' not in response:response+=self.sock.recv(4096)
        header,self.buffer=response.split(b'\r\n\r\n',1)
        if b' 101 ' not in header.split(b'\r\n')[0]:raise RuntimeError('浏览器调试连接失败。')
        expected=base64.b64encode(hashlib.sha1((key+'258EAFA5-E914-47DA-95CA-C5AB0DC85B11').encode()).digest())
        if expected not in header:raise RuntimeError('调试连接握手校验失败。')
    def read(self,n):
        while len(self.buffer)<n:
            data=self.sock.recv(max(4096,n-len(self.buffer)))
            if not data:raise RuntimeError('浏览器窗口已关闭。')
            self.buffer+=data
        out,self.buffer=self.buffer[:n],self.buffer[n:];return out
    def send_frame(self,data,opcode=1):
        mask=os.urandom(4);length=len(data);head=bytes([128|opcode])
        head+=bytes([128|length]) if length<126 else bytes([254])+struct.pack('!H',length) if length<65536 else bytes([255])+struct.pack('!Q',length)
        self.sock.sendall(head+mask+bytes(c^mask[i%4] for i,c in enumerate(data)))
    def receive(self):
        chunks=[]
        while True:
            first,second=self.read(2);length=second&127
            if length==126:length=struct.unpack('!H',self.read(2))[0]
            elif length==127:length=struct.unpack('!Q',self.read(8))[0]
            if length>32*1024*1024:raise RuntimeError('浏览器返回的数据超过32MB。')
            mask=self.read(4) if second&128 else None;data=self.read(length)
            if mask:data=bytes(c^mask[i%4] for i,c in enumerate(data))
            opcode=first&15
            if opcode==8:raise RuntimeError('浏览器窗口已关闭。')
            if opcode==9:self.send_frame(data,10);continue
            if opcode==10:continue
            chunks.append(data)
            if first&128:return b''.join(chunks).decode('utf-8')
    def call(self,method,params=None,timeout=45):
        self.next_id+=1;wanted=self.next_id;self.sock.settimeout(timeout)
        self.send_frame(json.dumps({'id':wanted,'method':method,'params':params or {}}).encode())
        while True:
            result=json.loads(self.receive())
            if result.get('id')!=wanted:continue
            if 'error' in result:raise RuntimeError(result['error'].get('message','浏览器读取失败'))
            return result.get('result',{})
    def evaluate(self,expression,timeout=45):
        result=self.call('Runtime.evaluate',{'expression':expression,'returnByValue':True,'awaitPromise':True},timeout)
        if 'exceptionDetails' in result:raise RuntimeError(result['exceptionDetails'].get('exception',{}).get('description','页面读取失败'))
        return result.get('result',{}).get('value')
    def close(self):self.sock.close()

def browser_executable():
    candidates=[Path(os.environ.get('PROGRAMFILES(X86)','C:/Program Files (x86)'))/'Microsoft/Edge/Application/msedge.exe',
                Path(os.environ.get('PROGRAMFILES','C:/Program Files'))/'Microsoft/Edge/Application/msedge.exe',
                Path(os.environ.get('PROGRAMFILES','C:/Program Files'))/'Google/Chrome/Application/chrome.exe',
                Path(os.environ.get('LOCALAPPDATA',''))/'Google/Chrome/Application/chrome.exe']
    return next((str(p) for p in candidates if p.is_file()),None)

def read_profile(input_dir):
    text=(input_dir/'form.html').read_text('utf-8')
    match=re.search(r'<script[^>]*id="formSchema"[^>]*>(.*?)</script>',text,re.S)
    if not match:raise ValueError('请选择包含form.html的资料目录。')
    return next(s for s in json.loads(match[1]) if s['id']=='bugs')

def atomic_json(path,data):
    content=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    temporary=path.with_name('.'+path.name+'.'+uuid.uuid4().hex+'.tmp')
    temporary.write_bytes(content);temporary.replace(path);return content

def collect(config,notify=print,cancel=None):
    ids=parse_ids('\n'.join(config.get('ids',[])));input_dir=Path(config['input_dir']).resolve()
    profile=read_profile(input_dir);folder=input_dir/(profile.get('folder') or profile['sheet'])
    if folder.parent!=input_dir or '/' in folder.name or '\\' in folder.name:raise ValueError('Buglist目录不合法。')
    folder.mkdir(exist_ok=True)
    token=config.get('token') or uuid.uuid4().hex
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',token):raise ValueError('采集任务标识不合法。')
    output=folder/f'bugzilla-import-{token}.json'
    result={'schema_version':'bugzilla-import/v1','token':token,'host':HOST,'requested_ids':ids,'bugs':[],'errors':[],'warnings':[],'complete':False}
    executable=browser_executable()
    if not executable:raise RuntimeError('没有找到Microsoft Edge或Google Chrome。')
    temp_root=Path(tempfile.gettempdir()).resolve();session=Path(tempfile.mkdtemp(prefix='bugzilla-reader-')).resolve()
    process=None;client=None
    def check_cancel():
        if cancel and cancel.is_set():raise InterruptedError('已停止采集。')
    def write_result():atomic_json(output,result)
    try:
        first=f'https://{HOST}/show_bug.cgi?id={ids[0]}'
        process=subprocess.Popen([executable,'--remote-debugging-port=0','--no-first-run','--no-default-browser-check',
          '--user-data-dir='+str(session),'--inprivate','--new-window',first],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        active=session/'DevToolsActivePort';deadline=time.monotonic()+40
        while not active.exists():
            check_cancel()
            if time.monotonic()>deadline:raise RuntimeError('浏览器启动超时。')
            time.sleep(.2)
        port=int(active.read_text().splitlines()[0]);debug=f'http://127.0.0.1:{port}'
        targets=[]
        while not targets:
            check_cancel()
            with urllib.request.urlopen(debug+'/json/list',timeout=5) as r:targets=[t for t in json.load(r) if t.get('type')=='page']
            if not targets:time.sleep(.2)
        client=CDP(targets[0]['webSocketDebuggerUrl'])
        notify('浏览器已打开，请在浏览器中完成登录。登录后将自动读取Bug列表。')
        expression='('+EXTRACT_JS+')('+json.dumps({'host':HOST,'fields':profile['fields']},ensure_ascii=False)+')'
        for index,bug_id in enumerate(ids):
            check_cancel();url=f'https://{HOST}/show_bug.cgi?id={bug_id}'
            client.call('Page.navigate',{'url':url})
            deadline=time.monotonic()+int(config.get('login_timeout',900));last_navigation=time.monotonic()
            notify(f'{index+1}/{len(ids)}  等待读取 Bug {bug_id}')
            try:
                while True:
                    check_cancel()
                    if time.monotonic()>deadline:raise TimeoutError('登录或页面读取超时。')
                    try:state=client.evaluate('({url:location.href,title:document.title,ready:document.readyState,logged:!!document.querySelector(\'a[href*="logout"],a[href*="relogin"]\')})') or {}
                    except RuntimeError as e:
                        if 'context' in str(e).lower():time.sleep(.3);continue
                        raise
                    u=urllib.parse.urlsplit(state.get('url',''))
                    if u.hostname==HOST and state.get('ready')=='complete':
                        if re.match(r'^Bug\s+'+re.escape(bug_id)+r'\s*[–-]',state.get('title','')):
                            snapshot=client.evaluate(expression)
                            if snapshot and snapshot.get('ready') and str(snapshot.get('id'))==bug_id:break
                        elif state.get('logged') and urllib.parse.parse_qs(u.query).get('id')!=[bug_id] and time.monotonic()-last_navigation>1:
                            client.call('Page.navigate',{'url':url});last_navigation=time.monotonic()
                        elif 'Access Denied' in state.get('title','') or 'Invalid Bug' in state.get('title',''):raise RuntimeError('Bug不存在或当前账号无访问权限。')
                    time.sleep(.6)
                snapshot.pop('ready',None);snapshot['fetched_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
                raw_name=f'Bugzilla_{bug_id}.json';data=atomic_json(folder/raw_name,snapshot)
                snapshot['source_file']={'original_name':raw_name,'stored_name':raw_name,'path':'input/'+folder.name+'/'+raw_name,
                  'size':len(data),'type':'application/json','sha256':hashlib.sha256(data).hexdigest(),'status':'已保存'}
                result['bugs'].append(snapshot)
                missing=snapshot.get('missing_required',[])
                if missing:
                    result['warnings'].append({'id':bug_id,'fields':missing,'message':'原页面必填字段为空：'+'、'.join(missing)})
                notify(f'{index+1}/{len(ids)}  已读取 Bug {bug_id}'+('；原页面字段为空：'+'、'.join(missing) if missing else ''))
            except InterruptedError:raise
            except Exception as error:
                result['errors'].append({'id':bug_id,'message':str(error)[:400]});notify(f'Bug {bug_id}：{str(error)[:200]}')
                if not result['bugs'] and isinstance(error,TimeoutError):break
            write_result()
        result['complete']=True;write_result()
        notify(f'完成：成功{len(result["bugs"])}个，失败{len(result["errors"])}个'+(f'；{len(result["warnings"])}个Bug的原页面字段为空' if result['warnings'] else '')+'。返回form.html，结果会自动回填。')
        return result
    finally:
        if client:
            try:client.call('Browser.close',timeout=3)
            except Exception:pass
            client.close()
        if process:
            try:process.wait(timeout=5)
            except subprocess.TimeoutExpired:process.terminate()
        if session.is_relative_to(temp_root) and session.name.startswith('bugzilla-reader-'):
            for attempt in range(5):
                try:shutil.rmtree(session);break
                except OSError:time.sleep(.3)

def gui(config):
    import tkinter as tk
    from tkinter import filedialog,messagebox,ttk
    root=tk.Tk();root.title('Bugzilla 批量采集');root.geometry('700x490')
    messages=queue.Queue();cancel=threading.Event();running=False
    ttk.Label(root,text='Bug ID / 链接列表').pack(anchor='w',padx=16,pady=(16,5))
    ids=tk.Text(root,height=6);ids.pack(fill='x',padx=16);ids.insert('1.0','\n'.join(config.get('ids',[])))
    bar=ttk.Frame(root);bar.pack(fill='x',padx=16,pady=10)
    directory=tk.StringVar(value=config.get('input_dir') or str(Path(__file__).resolve().parent))
    ttk.Label(bar,text='资料目录').pack(side='left');ttk.Entry(bar,textvariable=directory).pack(side='left',fill='x',expand=True,padx=8)
    ttk.Button(bar,text='选择文件夹',command=lambda:directory.set(filedialog.askdirectory() or directory.get())).pack(side='left')
    log=tk.Text(root,height=13,state='disabled',wrap='word');log.pack(fill='both',expand=True,padx=16)
    buttons=ttk.Frame(root);buttons.pack(fill='x',padx=16,pady=12)
    def start():
        nonlocal running
        if running:return
        try:
            config.update(ids=parse_ids(ids.get('1.0','end')),input_dir=directory.get());read_profile(Path(directory.get()))
        except Exception as e:messagebox.showerror('请检查输入',str(e));return
        cancel.clear();running=True;start_button.config(state='disabled');finish_button.config(state='disabled')
        def worker():
            try:collect(config,lambda x:messages.put(x),cancel)
            except Exception as error:messages.put(str(error))
            finally:messages.put(None)
        threading.Thread(target=worker,daemon=True).start()
    def tick():
        nonlocal running
        try:
            while True:
                message=messages.get_nowait()
                if message is None:
                    running=False;start_button.config(state='normal');finish_button.config(state='normal');finish_button.focus_set()
                else:log.config(state='normal');log.insert('end',message+'\n');log.see('end');log.config(state='disabled')
        except queue.Empty:pass
        root.after(150,tick)
    def close():
        cancel.set()
        if running:root.after(300,close)
        else:root.destroy()
    finish_button=ttk.Button(buttons,text='完成',command=close,state='disabled');finish_button.pack(side='right')
    start_button=ttk.Button(buttons,text='开始采集',command=start);start_button.pack(side='right',padx=8)
    ttk.Button(buttons,text='停止',command=cancel.set).pack(side='right',padx=8)
    root.protocol('WM_DELETE_WINDOW',close);tick()
    if config.get('ids') and config.get('input_dir'):root.after(250,start)
    root.mainloop()

if __name__=='__main__':
    defaults=json.loads(base64.b64decode(CONFIG_B64)) if CONFIG_B64!='__CONFIG_B64__' else {}
    parser=argparse.ArgumentParser();parser.add_argument('--ids',nargs='*');parser.add_argument('--input-dir');parser.add_argument('--no-gui',action='store_true')
    args=parser.parse_args()
    if args.ids is not None:defaults['ids']=args.ids
    if args.input_dir:defaults['input_dir']=args.input_dir
    if args.no_gui:collect(defaults)
    else:gui(defaults)
