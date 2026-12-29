import json, re, shutil, subprocess, threading, time, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
W=Path('@TMP@/cwrun'); shutil.rmtree(W,ignore_errors=True); shutil.copytree('@APP@',W)
def serve():
    __import__('os').makedirs('@TMP@/cwrun/data',exist_ok=True); open('@TMP@/cwrun/data/sync-code.txt','w').write('test-code-1234567')
    p=subprocess.Popen(['python3',str(W/'server.py')],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); return p,p.stdout.readline().strip()
srv,line=serve(); code='test-code-1234567'; U='http://localhost:8075/'
def st(path,**k):
    try: return urllib.request.urlopen(urllib.request.Request(U+path,**k)).status
    except urllib.error.HTTPError as e: return e.code
print('server: no code',st('sync'),'| data file',st('data/progress.json'),'| script',st('server.py'),'| traversal',st('../../etc/passwd'),'| bad put',st('sync',method='PUT',data=b'{}',headers={'Authorization':'Bearer '+code}))
class AI(BaseHTTPRequestHandler):
    seen=[]
    def log_message(s,*a): pass
    def h(s): s.send_header('Access-Control-Allow-Origin','*'); s.send_header('Access-Control-Allow-Headers','*'); s.end_headers()
    def do_OPTIONS(s): s.send_response(204); s.h()
    def do_POST(s):
        b=json.loads(s.rfile.read(int(s.headers['Content-Length']))); AI.seen.append(b); s.send_response(200); s.h()
        s.wfile.write(json.dumps({'choices':[{'message':{'content':'E E'}}]}).encode())
ai=HTTPServer(('127.0.0.1',9911),AI); threading.Thread(target=ai.serve_forever,daemon=True).start()
FAST="""(c)=>{db.set={...db.set,...c};save();render()}"""
def lesson(pg,wrong=(),hintat=None):
    n=0
    while True:
        ph=pg.evaluate("lesson.phase")
        if ph=='end': return pg.evaluate("[lesson.right,lesson.total]")
        if ph=='review' and not pg.evaluate("lesson.marks[lesson.i]"): pg.keyboard.press('Enter'); pg.wait_for_timeout(30); continue
        if ph!='answer': pg.wait_for_timeout(25); continue
        i=pg.evaluate("lesson.i")
        if hintat==i: pg.click('[data-act=hint]')
        for c in pg.evaluate("lesson.groups[lesson.i]"): pg.keyboard.press('x' if c in wrong else {'BT':'=','AR':'+','SK':'*','BK':'&'}.get(c,c.lower()))
        pg.wait_for_function(f"lesson.phase!=='answer'||lesson.i!=={i}"); n+=1
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def ctx(**k):
        c=b.new_context(**k); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(U); return c,g
    mc,mac=ctx(viewport={'width':1200,'height':850}); pc,ph=ctx(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,color_scheme='dark')
    quick={'cw':40,'eff':40,'groups':10,'maxLen':3,'syncCode':code}
    mac.evaluate(FAST,quick); ph.evaluate(FAST,quick)
    # receive lesson on the Mac: M always wrong, one hint
    mac.click('[data-act=lesson][data-kind=new]'); mac.screenshot(path='@TMP@/intro.png'); mac.click('[data-act=begin]')
    print('mac lesson',lesson(mac,wrong=('M',),hintat=0)); mac.screenshot(path='@TMP@/end.png'); mac.click('[data-act=quit]'); mac.wait_for_timeout(900)
    print('mac weak',mac.evaluate("Core.weak(db.stats.rx,['K','M'])"),'|',mac.evaluate("syncMsg"))
    # both offline and diverging
    mac.wait_for_function("navigator.serviceWorker.controller||navigator.serviceWorker.ready"); ph.wait_for_function("navigator.serviceWorker.ready.then(()=>true)")
    ph.wait_for_timeout(500); srv.kill(); srv.wait(); mc.set_offline(True); pc.set_offline(True)
    ph.reload(); mac.reload(); print('offline reload titles:',ph.locator('h1').inner_text(),mac.locator('h1').inner_text())
    ph.evaluate(FAST,{}); ph.click('[data-act=lesson][data-kind=new]'); ph.click('[data-act=begin]'); print('phone lesson offline',lesson(ph,wrong=('K',)))
    ph.wait_for_timeout(600); print('phone msg:',ph.evaluate("syncMsg")); ph.click('[data-act=quit]')
    mac.click('[data-act=lesson][data-kind=new]'); mac.click('[data-act=begin]'); print('mac lesson offline',lesson(mac)); mac.click('[data-act=quit]')
    tot="Object.fromEntries(Object.entries(db.stats.rx).map(([k,s])=>[k,Core.tries(s)]))"; print('before sync mac',mac.evaluate(tot),'phone',ph.evaluate(tot))
    srv,_=serve(); mc.set_offline(False); pc.set_offline(False)
    for g in (mac,ph,mac,ph): g.evaluate("sync()"); g.wait_for_timeout(300)
    print('after sync  mac',mac.evaluate(tot),'phone',ph.evaluate(tot),'identical',mac.evaluate("Core.canon(toDoc())")==ph.evaluate("Core.canon(toDoc())"))
    # simultaneous sync -> 409 path
    for g in (mac,ph): g.evaluate("Core.record(db.stats.rx,'R',true,'R',db.dev,stamp())")
    mac.evaluate("void sync()"); ph.evaluate("void sync()"); mac.wait_for_timeout(700); mac.evaluate("sync()"); mac.wait_for_timeout(300); print('concurrent: R tries',mac.evaluate("Core.tries(db.stats.rx.R)"))
    ph.evaluate(FAST,{'syncCode':'nope'}); ph.evaluate("sync()"); ph.wait_for_timeout(300); print('wrong code:',ph.evaluate("syncMsg")); ph.evaluate(FAST,{'syncCode':code})
    # sending through VBand keys
    mac.evaluate(FAST,{'sendWpm':20,'eff':20,'cw':20,'groups':10}); mac.click('nav [data-v=tx]'); mac.click('[data-act=lesson][data-kind=new]'); mac.click('[data-act=begin]')
    for _ in range(3):
        i=mac.evaluate("lesson.i"); g=mac.evaluate("lesson.groups[lesson.i].join('')")
        mac.evaluate("""async g=>{const k=(c,d)=>dispatchKey(c,d);function dispatchKey(c,d){document.dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c,key:'Control',bubbles:true}))}
          const w=ms=>new Promise(r=>setTimeout(r,ms));for(const ch of g){for(const e of Core.MORSE[ch]){const c=e==='.'?'ControlLeft':'ControlRight';k(c,true);await w(25);k(c,false);await w(e==='.'?80:200)}await w(200)}}""",g)
        mac.wait_for_timeout(900); print('sent',g,'decoded -> marks',mac.evaluate("lesson.marks"))
    mac.screenshot(path='@TMP@/send.png'); mac.evaluate('closeStage()')
    # tone really comes out at the right pitch and speed
    print('tone',mac.evaluate("""async()=>{db.set.tone=700;const ctx=Audio_.on(),an=ctx.createAnalyser();an.fftSize=16384;const c=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d){if(d===Audio_.out)c.call(this,an);return c.call(this,d)};
      const t0=performance.now();const p=Audio_.play(Core.tokenize('TTTTT'));await new Promise(r=>setTimeout(r,700));const f=new Float32Array(an.frequencyBinCount);an.getFloatFrequencyData(f);let m=0;f.forEach((v,i)=>{if(v>f[m])m=i});await p;AudioNode.prototype.connect=c;return {hz:Math.round(m*ctx.sampleRate/an.fftSize),ms:Math.round(performance.now()-t0),expect:Math.round(Core.schedule(Core.tokenize('TTTTT'),rxTiming()).total*1000+100)}}"""))
    # QSO with built-in partner, typed
    mac.evaluate(FAST,{'cw':40,'eff':40}); mac.click('nav [data-v=qso]'); mac.click('[data-act=qstart]')
    for t in ('W9XYZ','R UR 5NN 5NN OR BK','73 EE'):
        mac.wait_for_function("qso.status==='Your turn'",timeout=30000); mac.fill('#qtype',t); mac.keyboard.press('Enter'); mac.wait_for_timeout(300)
    mac.wait_for_function("qso.status.startsWith('QSO finished')",timeout=30000); call=mac.evaluate("qso.e.p.call"); mac.fill('[data-log=call]',call); mac.fill('[data-log=rst]','111'); mac.click('[data-act=qcheck]'); mac.click('[data-act=qshow]'); mac.screenshot(path='@TMP@/qso.png',full_page=True); mac.evaluate('closeStage()')
    # phone layout
    ph.evaluate(FAST,{'cw':20,'eff':10,'maxLen':5,'groups':25})
    for v in ('rx','tx','qso','prog','set'):
        ph.click(f'nav [data-v={v}]'); ph.screenshot(path=f'@TMP@/p-{v}.png'); o=ph.evaluate("document.documentElement.scrollWidth-innerWidth");
        if o>0: print('OVERFLOW',v,o)
    ph.evaluate("db.level.rx.koch=20;db.level.tx.koch=20;tab='rx';render()"); ph.click('[data-act=lesson][data-kind=all]'); ph.wait_for_timeout(600); ph.evaluate("lesson.i=20;nextGroup()"); ph.wait_for_timeout(900); ph.click('[data-act=hint]'); ph.screenshot(path='@TMP@/p-lesson.png'); ph.evaluate('closeStage()')
    ph.click('nav [data-v=tx]'); ph.click('[data-act=lesson][data-kind=all]'); ph.wait_for_timeout(300); ph.screenshot(path='@TMP@/p-send.png')
    before=ph.evaluate("keyer.pattern.length"); bx=ph.locator('.pad').first.bounding_box(); ph.touchscreen.tap(bx['x']+40,bx['y']+40); ph.wait_for_timeout(60); print('touch paddle',before,'->',ph.evaluate("keyer.pattern")); ph.evaluate("document.querySelector('.pad')._keep=1"); ph.wait_for_timeout(600); print('paddle survives redraw',ph.evaluate("document.querySelector('.pad')._keep")); ph.evaluate('closeStage()')
    ph.click('nav [data-v=qso]'); ph.click('[data-act=qstart]'); ph.wait_for_timeout(300); ph.screenshot(path='@TMP@/p-qso.png')
    # opened as a plain file
    f=b.new_page(); f.on('pageerror',lambda e:errs.append('file: '+str(e))); f.goto('file://@APP@/index.html'); f.evaluate("db.set.cw=33;save()"); f.reload(); print('file:// keeps data',f.evaluate("db.set.cw"))
    print('page errors',errs); b.close()
srv.kill()
from PIL import Image
ims=[Image.open(f'@TMP@/p-{v}.png').convert('RGB') for v in ('rx','lesson','send','qso','prog','set')]; s=Image.new('RGB',(sum(i.width for i in ims)+50,ims[0].height)); x=0
for i in ims: s.paste(i,(x,0)); x+=i.width+10
s.save('@TMP@/phone.png')
