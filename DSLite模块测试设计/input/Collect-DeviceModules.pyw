"""Collect a router's Help and menus; Python 3/Tkinter plus Edge or Chrome."""
from __future__ import annotations
import argparse, base64, datetime, hashlib, json, os, queue, re, shutil, socket
import struct, subprocess, sys, tempfile, threading, time, urllib.parse, urllib.request, uuid
from pathlib import Path

CONFIG_B64 = "__CONFIG_B64__"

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

SNAPSHOT_JS = r'''async (host) => {
 if(location.hostname !== host)return {ready:false};
 const help=window.jQuery?.helpContent;
 if(!help || typeof help!=='object' || !Object.keys(help).length)return {ready:false};
 const clean=value=>String(value||'').replace(/\s+/g,' ').trim();
 const safeURL=value=>{const u=new URL(value,location.href);return u.origin+u.pathname.replace(/;?stok=[^/;]+/gi,'[session]');};
 const menus=[...document.querySelectorAll('[id*="menu"] a,[class*="menu"] a,nav a,[role="menuitem"]')].map(el=>{
  const title=clean(el.textContent);if(!title || title.length>120 || /^(Basic|Advanced|Quick Setup|基本|高级|快速设置)$/i.test(title))return null;
  const id=el.id||'',match=id.match(/^ml[12]-(.+?)-\d+$/);
  const key=match?.[1]||el.getAttribute('data-name')||el.getAttribute('data-id')||'';
  const ancestors=[];for(let p=el.parentElement;p&&ancestors.length<4;p=p.parentElement){
   if(p.tagName==='LI'){const a=[...p.children].find(c=>c.tagName==='A');if(a&&a!==el){const t=clean(a.textContent);if(t&&t!==title&&!ancestors.includes(t))ancestors.unshift(t);}}
  }
  return {key,title,group:ancestors.join(' / '),disabled:el.getAttribute('aria-disabled')==='true'};
 }).filter(Boolean);
 if(!menus.length)return {ready:false};
 const text=clean(document.body.innerText);
 const firmware=text.match(/Firmware Version\s*[:：]\s*(.*?)(?=Hardware Version|Support|Accessibility|$)/i)?.[1]?.trim()||'';
 const hardware=text.match(/Hardware Version\s*[:：]\s*(.*?)(?=Support|Accessibility|$)/i)?.[1]?.trim()||'';
 const model=hardware.replace(/\s+v\d.*$/i,'').trim()||'';
 const urls=[...new Set(performance.getEntriesByType('resource').map(e=>e.name).filter(value=>{
  try{const u=new URL(value);return u.hostname===host&&/\/help\.(js|json)$/i.test(u.pathname);}catch(e){return false;}
 }))];
 const resources=[],errors=[];
 for(const url of urls.slice(0,4)){
  try{const response=await fetch(url,{credentials:'same-origin'});if(!response.ok)throw Error('HTTP '+response.status);
   const source=await response.text();if(!/helpContent|"CONTENT"|"TITLE"/.test(source)||/^\s*<!?html/i.test(source))throw Error('响应不是帮助文档');
   if(new TextEncoder().encode(source).length>4*1024*1024)throw Error('帮助文档超过4MB');
   resources.push({url:safeURL(url),text:source});
  }catch(error){errors.push({stage:'help-resource',message:String(error.message).slice(0,200)});}
 }
 return {ready:true,device:{model,hardware,firmware,title:document.title,management_url:location.origin+'/'},
  help:JSON.parse(JSON.stringify(help)),menus,resources,errors};
}'''

ADVANCED_JS = r'''() => {
 const candidates=[...document.querySelectorAll('a,[role="tab"]')];
 const tab=candidates.find(e=>e.getClientRects().length&&/^(Advanced|高级)$/.test(e.textContent.trim()));
 if(!tab)return false;tab.click();return true;
}'''

def normalize_address(value):
    value=str(value or '').strip()
    if '://' not in value:value='https://'+value
    u=urllib.parse.urlsplit(value)
    if u.scheme not in ('http','https') or not u.hostname or u.username or u.password:
        raise ValueError('请填写不含账号密码的设备HTTP/HTTPS地址。')
    if u.path not in ('','/') or u.query or u.fragment:raise ValueError('请只填写设备管理首页地址。')
    return urllib.parse.urlunsplit((u.scheme,u.netloc,'/','',''))

def atomic_json(path,data):
    content=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    temp=path.with_name('.'+path.name+'.'+uuid.uuid4().hex+'.tmp');temp.write_bytes(content);temp.replace(path)
    return content

def plain_text(value):
    from html import unescape
    return re.sub(r'\s+',' ',unescape(re.sub(r'<[^>]*>',' ',str(value or '')))).strip()

def build_modules(help_content,menus):
    observed={};seen=set()
    for menu in menus:
        title=plain_text(menu.get('title'))
        if not title:continue
        key=str(menu.get('key') or '')
        signature=(key,title,str(menu.get('group') or ''))
        if signature not in seen:observed.setdefault(key,[]).append(menu);seen.add(signature)
    modules=[];matched=set()
    for key,entry in help_content.items():
        if not isinstance(entry,dict):continue
        title=plain_text(entry.get('TITLE')) or str(key)
        matches=observed.get(key,[])
        for m in matches:matched.add((str(m.get('key') or ''),plain_text(m.get('title'))))
        names=[]
        def walk(value):
            if isinstance(value,list):
                for v in value:walk(v)
            elif isinstance(value,dict):
                name=plain_text(value.get('title'))
                if name and name not in names:names.append(name)
                for k in ('content','children'):walk(value.get(k))
        walk(entry.get('CONTENT',[]))
        modules.append({'key':str(key),'title':title,'group':' / '.join(dict.fromkeys(str(m.get('group') or '') for m in matches if m.get('group'))),
          'menu_titles':list(dict.fromkeys(plain_text(m.get('title')) for m in matches)),
          'availability':'menu' if matches else 'help_only','items':names,'help_key':str(key)})
    for key,items in observed.items():
        for m in items:
            title=plain_text(m.get('title'))
            if (key,title) in matched:continue
            item_key='menu:'+ (key or hashlib.sha256(title.encode()).hexdigest()[:16])
            if any(v['key']==item_key for v in modules):continue
            modules.append({'key':item_key,'title':title,'group':str(m.get('group') or ''),'menu_titles':[title],
              'availability':'menu_only','items':[],'help_key':None})
    return modules

def source_file(path,content,kind):
    return {'original_name':path.name,'stored_name':path.name,'path':path.name,
      'size':len(content),'type':kind,'sha256':hashlib.sha256(content).hexdigest(),'status':'已保存'}

def save_catalog(folder,token,snapshots):
    latest=snapshots[-1];help_content={};menus=[];resources={};errors=[]
    for data in snapshots:
        help_content.update(data['help']);menus.extend(data['menus']);errors.extend(data.get('errors',[]))
        for resource in data.get('resources',[]):resources[resource['url']]=resource['text']
    device=latest['device'];device_key=hashlib.sha256(json.dumps(device,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:24]
    modules=build_modules(help_content,menus)
    if not modules:raise RuntimeError('没有提取到帮助或菜单条目。')
    stamp=datetime.datetime.now(datetime.timezone.utc).isoformat();prefix='DeviceModules_'+token
    raw={'schema_version':'device-module-catalog/v1','device_key':device_key,'device':device,'collected_at':stamp,
      'modules':modules,'help':help_content,'menus':menus,'errors':errors,
      'coverage':{'menu_views':len(snapshots),'help_chapters':len(help_content),'menu_modules':sum(m['availability']!='help_only' for m in modules),
        'help_only_modules':sum(m['availability']=='help_only' for m in modules),'hidden_modules_verified':False}}
    manifest=folder/(prefix+'.json');content=atomic_json(manifest,raw);sources=[source_file(manifest,content,'application/json')]
    for index,(url,text) in enumerate(resources.items(),1):
        target=folder/(prefix+f'_help_{index}.js');content=text.encode('utf-8');target.write_bytes(content)
        meta=source_file(target,content,'text/javascript');meta['source_relative_path']=url;sources.append(meta)
    lines=['# 功能全表与模块全集','',f"设备：{device.get('model') or device.get('title')}；固件：{device.get('firmware') or '未读取'}。",'',
      '菜单可定位条目与仅帮助包条目分别保留；帮助包出现不等于本设备支持，隐性/底层模块需另行核对。','',
      '| 模块原名 | 帮助 key | 菜单来源 | 帮助中的字段/动作标题 |','| --- | --- | --- | --- |']
    for m in modules:
        values=[m['title'],m.get('help_key') or '', ' / '.join(m['menu_titles']) or '仅帮助包，适用性待确认','；'.join(m['items'])]
        lines.append('| '+' | '.join(v.replace('|','\\|').replace('\n',' ') for v in values)+' |')
    target=folder/(prefix+'.md');content=('\n'.join(lines)+'\n').encode('utf-8');target.write_bytes(content);sources.append(source_file(target,content,'text/markdown'))
    import csv,io
    table=io.StringIO(newline='');writer=csv.writer(table)
    writer.writerow(['模块原名','帮助 key','子模块或分组','菜单名称','来源类型','适用性依据','帮助中的字段或动作标题','设备型号','硬件版本','固件版本'])
    for m in sorted(modules,key=lambda value:(value['availability']=='help_only',value['title'].casefold())):
        writer.writerow([m['title'],m.get('help_key') or '',m['group'],' / '.join(m['menu_titles']),m['availability'],
          '仅帮助包，适用性待确认' if m['availability']=='help_only' else '设备菜单可定位',
          '；'.join(m['items']),device.get('model',''),device.get('hardware',''),device.get('firmware','')])
    target=folder/(prefix+'.csv');content=table.getvalue().encode('utf-8-sig');target.write_bytes(content);sources.append(source_file(target,content,'text/csv'))
    return raw|{'source_files':sources}

def write_form_result(folder,token,catalog=None,errors=None,complete=False):
    """Atomic local handoff, polled by the already-authorized form.html."""
    result={'schema_version':'device-modules-import/v1','token':token,'complete':complete,
      'catalog':{k:v for k,v in catalog.items() if k!='source_files'} if catalog else None,
      'source_files':catalog.get('source_files',[]) if catalog else [],'errors':errors or []}
    atomic_json(folder/f'device-modules-import-{token}.json',result)
    return result

def collect(config,notify=print,cancel=None):
    address=normalize_address(config.get('address','https://192.168.1.1/'));host=urllib.parse.urlsplit(address).hostname
    if not str(config.get('input_dir') or '').strip():raise ValueError('请先选择输出资料目录。')
    input_dir=Path(config['input_dir']).resolve()
    if not input_dir.is_dir():raise ValueError('输出资料目录不存在，请点击按钮重新选择。')
    folder=input_dir/'11_功能全表与模块全集'
    folder.mkdir(exist_ok=True);token=config.get('token') or datetime.datetime.now().strftime('%Y%m%d_%H%M%S')+'_'+uuid.uuid4().hex[:6]
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,80}',token):raise ValueError('采集任务标识不合法。')
    write_form_result(folder,token)
    executable=browser_executable()
    if not executable:
        write_form_result(folder,token,errors=[{'message':'没有找到Microsoft Edge或Google Chrome。'}],complete=True)
        raise RuntimeError('没有找到Microsoft Edge或Google Chrome。')
    temp_root=Path(tempfile.gettempdir()).resolve();session=Path(tempfile.mkdtemp(prefix='device-help-reader-')).resolve()
    process=None;client=None
    def check_cancel():
        if cancel and cancel.is_set():raise InterruptedError('已停止采集。')
    try:
        process=subprocess.Popen([executable,'--remote-debugging-port=0','--no-first-run','--no-default-browser-check',
          '--user-data-dir='+str(session),'--inprivate','--new-window','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        active=session/'DevToolsActivePort';deadline=time.monotonic()+40
        while not active.exists():
            check_cancel()
            if time.monotonic()>deadline:raise RuntimeError('浏览器启动超时。')
            time.sleep(.2)
        port=int(active.read_text().splitlines()[0]);debug=f'http://127.0.0.1:{port}';targets=[]
        while not targets:
            check_cancel()
            if time.monotonic()>deadline:raise RuntimeError('浏览器窗口读取超时。')
            with urllib.request.urlopen(debug+'/json/list',timeout=5) as r:targets=[t for t in json.load(r) if t.get('type')=='page']
            if not targets:time.sleep(.2)
        client=CDP(targets[0]['webSocketDebuggerUrl'])
        # The isolated browser visits this lab device only; allow its self-signed certificate.
        client.call('Security.setIgnoreCertificateErrors',{'ignore':True});client.call('Page.navigate',{'url':address})
        notify('请在独立浏览器中登录设备。密码仅在设备网页输入；脚本不会保存。若提示其他会话在线，由你决定是否继续登录。')
        deadline=time.monotonic()+int(config.get('login_timeout',900));expression='('+SNAPSHOT_JS+')('+json.dumps(host)+')'
        first=None
        while not first:
            check_cancel()
            if time.monotonic()>deadline:raise TimeoutError('等待登录或完整帮助资源超时；可在设备页面打开帮助后重试。')
            try:
                data=client.evaluate(expression)
                if data and data.get('ready'):first=data;break
            except RuntimeError as e:
                if not any(k in str(e).lower() for k in ('context','frame','loading')):raise
            time.sleep(.6)
        notify('已读取帮助包，正在核对高级菜单。');snapshots=[first]
        if client.evaluate('('+ADVANCED_JS+')()'):
            time.sleep(1)
            for attempt in range(5):
                check_cancel()
                try:
                    data=client.evaluate(expression)
                    if data and data.get('ready'):
                        snapshots.append(data);break
                except RuntimeError:pass
                time.sleep(.5)
            if len(snapshots)<2:
                first.setdefault('errors',[]).append({'stage':'advanced-menu','message':'高级菜单未成功读取，模块范围需人工核对。'})
            elif {(m.get('key'),m.get('title')) for m in snapshots[-1]['menus']}=={(m.get('key'),m.get('title')) for m in first['menus']}:
                first.setdefault('errors',[]).append({'stage':'advanced-menu','message':'切换后菜单清单未变化，需核对高级菜单是否已完整加载。'})
        result=save_catalog(folder,token,snapshots)
        write_form_result(folder,token,catalog=result,errors=result['errors'],complete=True)
        menu_count=len({str(m.get('key')) for m in result['menus'] if m.get('key')})
        notify(f"完成：菜单入口{menu_count}项；帮助或同名变体的适用性以表单归一化结果为准。")
        notify('已保存CSV模块清单、Markdown清单、JSON原始数据及取得的帮助源文件。')
        for error in result['errors']:notify('读取限制：'+str(error.get('message','')))
        notify('输出位置：'+str(folder));notify('返回 form.html，采集结果会自动回填。请核对清单，再点击“完成”结束采集窗口并保存资料。')
        return result
    except Exception as error:
        write_form_result(folder,token,errors=[{'message':str(error)[:500]}],complete=True)
        raise
    finally:
        if client:
            try:client.call('Browser.close',timeout=3)
            except Exception:pass
            client.close()
        if process:
            try:process.wait(timeout=5)
            except subprocess.TimeoutExpired:process.terminate()
        if session.is_relative_to(temp_root) and session.name.startswith('device-help-reader-'):
            for attempt in range(5):
                try:shutil.rmtree(session);break
                except OSError:time.sleep(.3)

def gui(config):
    import tkinter as tk
    from tkinter import filedialog,messagebox,ttk
    root=tk.Tk();root.title('设备帮助与模块全集提取');root.geometry('740x470')
    messages=queue.Queue();cancel=threading.Event();running=False
    bar=ttk.Frame(root);bar.pack(fill='x',padx=16,pady=(16,8))
    address=tk.StringVar(value=config.get('address','https://192.168.1.1/'))
    ttk.Label(bar,text='设备管理地址').pack(side='left');ttk.Entry(bar,textvariable=address).pack(side='left',fill='x',expand=True,padx=8)
    row=ttk.Frame(root);row.pack(fill='x',padx=16,pady=8)
    directory=tk.StringVar(value=config.get('input_dir') or '')
    ttk.Label(row,text='form.html 所在目录').pack(side='left');ttk.Entry(row,textvariable=directory,state='readonly').pack(side='left',fill='x',expand=True,padx=8)
    ttk.Button(row,text='选择文件夹',command=lambda:directory.set(filedialog.askdirectory() or directory.get())).pack(side='left')
    ttk.Label(root,text='仅提取帮助和菜单，不点击配置保存、重启、升级或初始化。隐性/底层模块仍需正式清单补充。',wraplength=690).pack(anchor='w',padx=16,pady=8)
    log=tk.Text(root,height=14,state='disabled',wrap='word');log.pack(fill='both',expand=True,padx=16)
    buttons=ttk.Frame(root);buttons.pack(fill='x',padx=16,pady=12)
    def start():
        nonlocal running
        if running:return
        try:
            config.update(address=normalize_address(address.get()),input_dir=directory.get())
            if not directory.get().strip() or not Path(directory.get()).is_dir():raise ValueError('请点击“选择文件夹”设置输出目录。')
        except Exception as e:messagebox.showerror('请检查输入',str(e));return
        cancel.clear();running=True;start_button.config(state='disabled');finish_button.config(state='disabled')
        def worker():
            try:collect(config,lambda message:messages.put(message),cancel)
            except Exception as error:messages.put(str(error))
            finally:messages.put(None)
        threading.Thread(target=worker,daemon=True).start()
    def close():
        cancel.set()
        if running:root.after(300,close)
        else:root.destroy()
    def tick():
        nonlocal running
        try:
            while True:
                message=messages.get_nowait()
                if message is None:running=False;start_button.config(state='normal');finish_button.config(state='normal');finish_button.focus_set()
                else:log.config(state='normal');log.insert('end',message+'\n');log.see('end');log.config(state='disabled')
        except queue.Empty:pass
        root.after(150,tick)
    finish_button=ttk.Button(buttons,text='完成',command=close,state='disabled');finish_button.pack(side='right')
    start_button=ttk.Button(buttons,text='开始提取',command=start);start_button.pack(side='right',padx=8)
    ttk.Button(buttons,text='停止',command=cancel.set).pack(side='right',padx=8)
    root.protocol('WM_DELETE_WINDOW',close);tick()
    if config.get('address') and config.get('input_dir'):root.after(250,start)
    root.mainloop()

if __name__=='__main__':
    defaults=json.loads(base64.b64decode(CONFIG_B64)) if CONFIG_B64!='__CONFIG_B64__' else {}
    parser=argparse.ArgumentParser();parser.add_argument('--address');parser.add_argument('--input-dir');parser.add_argument('--token');parser.add_argument('--no-gui',action='store_true');args=parser.parse_args()
    if args.address:defaults['address']=args.address
    if args.input_dir:defaults['input_dir']=args.input_dir
    if args.token:defaults['token']=args.token
    if args.no_gui:collect(defaults)
    else:gui(defaults)
