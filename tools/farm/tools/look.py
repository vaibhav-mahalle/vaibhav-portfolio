"""Take a picture of a farm page. Run: uv run -q --no-project --with websockets python look.py PAGE_AND_QUERY OUT.png [WIDTH HEIGHT] [WAIT_SECONDS] [JAVASCRIPT]
Example: python look.py 'workshop/sheet.html?part=cow&walk=6' /tmp/cow.png 1260 640
It starts its own server and its own Chrome on free ports, so many can run at the same time."""
import asyncio,json,sys,subprocess,base64,urllib.request,os,socket,tempfile,threading,functools,http.server,shutil,websockets
CH='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
def free():
    s=socket.socket(); s.bind(('127.0.0.1',0)); p=s.getsockname()[1]; s.close(); return p
async def main(page,out,w=1260,h=640,wait=0,js=''):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
    port=free(); d=tempfile.mkdtemp(prefix='farm-look-'); p=subprocess.Popen([CH,'--headless=new',f'--remote-debugging-port={port}',f'--user-data-dir={d}','--hide-scrollbars','about:blank'],stderr=subprocess.DEVNULL)
    try:
        for _ in range(80):
            try: t=[q for q in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if q['type']=='page'][0]; break
            except Exception: await asyncio.sleep(.15)
        async with websockets.connect(t['webSocketDebuggerUrl'],max_size=None) as ws:
            n=0; bad=[]
            async def c(m,**a):
                nonlocal n; n+=1; i=n; await ws.send(json.dumps(dict(id=i,method=m,params=a)))
                while True:
                    r=json.loads(await ws.recv())
                    if r.get('method')=='Runtime.exceptionThrown': bad.append(1); d=r['params']['exceptionDetails']; print('EXCEPTION',d.get('exception',{}).get('description',json.dumps(d))[:500])
                    if r.get('id')==i: return r.get('result',r)
            async def e(x): r=await c('Runtime.evaluate',expression=x,awaitPromise=True,returnByValue=True); return r.get('result',{}).get('value',r.get('exceptionDetails'))
            await c('Page.enable')
            if os.environ.get('CALM'): await c('Emulation.setEmulatedMedia',features=[dict(name='prefers-reduced-motion',value='reduce')])
            if os.environ.get('NOJS'): await c('Emulation.setScriptExecutionDisabled',value=True)
            if os.environ.get('BEFORE'): await c('Page.addScriptToEvaluateOnNewDocument',source=os.environ['BEFORE'])
            await c('Runtime.enable'); await c('Emulation.setDeviceMetricsOverride',width=int(w),height=int(h),deviceScaleFactor=float(os.environ.get('DPR','1')),mobile=False); 
            if os.environ.get('SLOWSTART'): await c('Emulation.setCPUThrottlingRate',rate=float(os.environ['SLOWSTART']))   # slow from the first moment
            await c('Page.navigate',url=page if page.startswith('http') else f'http://127.0.0.1:{srv.server_port}/{page}')
            for _ in range(int(os.environ.get('NOFARM') or 100)):
                await asyncio.sleep(.15)
                if bad or await e('!!(window.done||window.ok||window.farm)'): break
            else: os.environ.get('NOFARM') or print('NOT READY')
            if os.environ.get('SLOW'): await c('Emulation.setCPUThrottlingRate',rate=float(os.environ['SLOW']))   # a slower processor
            if js: print(await e(js))
            await asyncio.sleep(float(wait)); print(await e('document.title')); open(out,'wb').write(base64.b64decode((await c('Page.captureScreenshot',format='png'))['data']))
    finally: p.terminate(); p.wait(); shutil.rmtree(d,ignore_errors=True); srv.shutdown()
asyncio.run(main(*sys.argv[1:]))
