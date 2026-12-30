# Checks from a third outside review (1.2): scanning, S/N, Escape, weak list message, file copies and updates. Each line is one reported problem.
import json,os,shutil,subprocess,sys
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
R='@TMP@/rv3'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R); os.makedirs(R+'/data'); open(R+'/data/sync-code.txt','w').write('test-code-1234567'); U='http://localhost:8095/'
srv=subprocess.Popen(['python3',R+'/server.py','--port','8095'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline()
# A made-up camera: a drawing of any text as a QR code, handed over after `wait` ms. window.tracks lists every track given out.
CAM="""([text,wait])=>{window.tracks=[];const c=document.createElement('canvas');c.width=c.height=640;const x=c.getContext('2d'),draw=()=>{x.fillStyle='#fff';x.fillRect(0,0,640,640);x.fillStyle='#000';if(text){const m=Core.qr(text),k=Math.floor(560/m.length);m.forEach((r,j)=>r.forEach((v,i)=>v&&x.fillRect(40+i*k,40+j*k,k,k)))}};draw();setInterval(draw,80);
  navigator.mediaDevices.getUserMedia=()=>new Promise(r=>setTimeout(()=>{const s=c.captureStream(15);tracks.push(...s.getTracks());r(s)},wait))}"""
live="tracks.filter(t=>t.readyState==='live').length"
errs=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    def dev(url=U,**k):
        g=b.new_context(**{'viewport':{'width':900,'height':900},'service_workers':'block',**k}).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(url); return g
    def sync(g,text='',wait=0): g.evaluate(CAM,[text,wait]); g.evaluate("tab='set';render()"); g.wait_for_selector('[data-act=scan]')
    box=lambda g:g.inner_text('#syncbox').replace('\n',' ')
    g=dev(); g.route('**/qr-reader.js',lambda r:r.abort()); sync(g,'',900); g.click('[data-act=scan]'); g.wait_for_timeout(1700); check('1.1 no camera left on when the reader fails first',g.evaluate(live)==0 and g.evaluate("tracks.length")==1,g.evaluate(live))
    g=dev(); sync(g,'',900); g.click('[data-act=scan]'); g.click('[data-act=scanstop]'); g.wait_for_timeout(1500); check('1.1 nor after Cancel while it starts',g.evaluate(live)==0)
    g=dev(); sync(g); g.click('[data-act=scan]'); g.wait_for_function("tracks.length&&$('#cam')?.videoWidth>0"); g.evaluate("ACT.padtest()"); g.wait_for_timeout(500); check('1.2 the paddle test turns the camera off',g.evaluate(live)==0 and g.evaluate("cam===null")); g.evaluate("closeStage()"); g.wait_for_timeout(400); check('1.2 and Settings are fine afterwards',g.locator('[data-act=scan]').count()==1,box(g)[:120])
    g=dev(); g.route('**/qr-reader.js',lambda r:r.fulfill(status=200,content_type='text/html',body='<html>Sign in to Wi-Fi</html>')); n=len(errs); sync(g); g.click('[data-act=scan]'); g.wait_for_timeout(1500); check('1.3 a wrong file for the reader is noticed',g.evaluate(live)==0 and g.evaluate("cam===null") and 'could not be loaded' in box(g),[g.evaluate(live),box(g)[:120]]); del errs[n:]
    def pin(g): return g.evaluate("async()=>(await (await fetch('pair',{method:'POST',headers:{Authorization:'Bearer test-code-1234567'},body:JSON.stringify({do:'add'})})).json()).pin")
    g=dev(); reqs=[]; k=pin(g); g.on('request',lambda r:reqs.append(json.loads(r.post_data or '{}').get('do')) if r.url.endswith('/pair') else None); sync(g,f'{U}#pair={k}'); reqs.clear(); g.click('[data-act=scan]'); g.wait_for_function("S().syncCode",timeout=15000); check('1.4 one request for a scan',reqs==['join'],reqs)
    g=dev(); k=pin(g); sync(g); g.evaluate("()=>{const f=window.fetch;window.fetch=(u,o)=>/join/.test(o?.body)?new Promise(r=>setTimeout(()=>r(f(u,o)),1200)):f(u,o)}"); g.fill('#pairpin',k); g.click('#pairform button'); g.wait_for_timeout(150); off=g.evaluate("[...$('#syncbox').querySelectorAll('[data-act=scan],[data-act=usecode]')].every(b=>b.disabled)"); g.evaluate("()=>{db.set.syncCode='chosen-meanwhile';save()}"); g.wait_for_timeout(1700); check('1.5 a late answer does not replace a newer code',g.evaluate("S().syncCode")=='chosen-meanwhile' and off,[g.evaluate("S().syncCode"),off])
    g=dev(); g.route('**/pair',lambda r:r.fulfill(status=404,body='')if 'join' in (r.request.post_data or '') else r.continue_()); sync(g); g.fill('#pairpin','123456'); g.click('#pairform button'); g.wait_for_timeout(400); check('1.5 an older server opens the code box',g.locator('#pairpin').count()==0 and g.locator('.byhand[open]').count()==1 and 'cannot add devices' in box(g),box(g)[:160])
    # ---- S/N
    g=dev(); g.route('**/band-noise.m4a',lambda r:r.abort()); g.evaluate("Object.assign(db.set,{tone:300,noiseKind:'rec',noise:100});tab='set';render()"); a=g.evaluate("Audio_.snr(100)"); g.evaluate("void sampleStart()"); g.wait_for_timeout(900); r=g.evaluate("[Audio_.snr(100),!!Audio_.hiss,Audio_.hiss?.rec,document.querySelector('[data-snr]').textContent]"); check('2 S/N follows the noise that really plays',a==7 and r[0]==0 and r[1] and 'as strong as' in r[3],[a,r]); g.evaluate("sampleStop()")
    # ---- Escape
    LV="()=>{db.level.rx.koch=2;db.set.rxOne=true;db.set.groups=10;db.set.cw=40;db.set.eff=%d;startLesson('rx','all')}"
    g.unroute('**/band-noise.m4a'); g.evaluate("Object.assign(db.set,{tone:600,noiseKind:'gen',rxNoise:40})"); g.evaluate(LV%40); g.wait_for_function("lesson.phase==='answer'"); g.evaluate("lesson.typed.push('Q');soundLost()"); g.keyboard.press('Escape'); g.wait_for_timeout(300); check('3.1 Escape does not bring the sound back',g.evaluate("lesson.ending===true&&!!lost&&!Audio_.hiss"),g.evaluate("[lesson.ending,!!lost,!!Audio_.hiss]")); g.keyboard.press('Escape'); g.mouse.click(450,300); g.wait_for_timeout(400); check('3.1 a tap still does',g.evaluate("!lost&&!!Audio_.hiss")); g.evaluate("closeStage();db.set.rxNoise=0")
    for last in (True,False):
        g.evaluate(LV%14); print('   pause',g.evaluate('groupPause()')); g.evaluate("l=>{lesson.i=l?9:3}",last); g.evaluate("()=>{lesson.marks=Array(lesson.i).fill(true);Audio_.stop();lesson.phase='answer';type(lesson.groups[lesson.i][0])}"); i=g.evaluate("[lesson.i,lesson.phase]"); g.keyboard.press('Escape'); g.wait_for_timeout(2600); r=g.evaluate("[lesson.phase,lesson.i,!!lesson.ending]"); check('3.2 the question holds the lesson, '+('last group' if last else 'middle'),i[1]=='review' and r==['review',i[0],True],[i,r]); g.keyboard.press('Escape'); g.wait_for_timeout(2800); r=g.evaluate("[lesson.phase,lesson.i,!!lesson.ending]"); check('3.2 and it goes on afterwards',(r[0]=='end' if last else r[1]==i[0]+1) and not r[2],r); g.evaluate("closeStage()")
    check('3.3 the built-in escape() is left alone',g.evaluate("escape('a b')")=='a%20b')
    # ---- weak list message: U is weak only because it is slow
    SEED="""()=>{closeStage();db.stats.rx={};db.level.rx.koch=2;db.set.rxOne=false;db.set.eff=40;for(const [c,ms] of [['K',800],['M',800],['R',800],['S',800],['A',800],['U',1400]])for(let i=0;i<10;i++)Core.record(db.stats.rx,c,true,c,db.dev,stamp(),ms);const w=Core.weak(db.stats.rx,Core.learned('koch',2));startLesson('rx','all');Audio_.stop();return w}"""
    def ans(want,typed,ms=None):      # one group, answered the way a person would, with the time set by hand
        g.evaluate("([w,t,ms])=>{const L=lesson;Audio_.stop();L.groups[L.i]=[...w];L.phase='answer';L.typed=[...t];L.hinted=new Set();if(ms!==null){L.heard={end:0};L.tap=ms/1000;db.set.rxShow='off'}else{L.heard=null;L.tap=null}score();L.i=Math.min(L.i+1,L.groups.length-1);L.phase='wait'}",[want,typed,ms])
    end=lambda:g.evaluate("()=>{finish();return document.querySelector('.offw')?.textContent||''}")
    w=g.evaluate(SEED); 
    for c in 'KMS':
        for _ in range(8): ans(c,c,1100)
    ans('KU','KM'); m=end(); check('4 a slow one that was missed is not announced',w==['U'] and m=='',[w,m])
    g.evaluate(SEED)
    for c in 'KMS':
        for _ in range(8): ans(c,c,1100)
    ans('KU','KU'); m=end(); check('4 nor one answered but never timed',m=='',m)
    g.evaluate(SEED)
    for _ in range(9): ans('U','U',700)
    m=end(); check('4 one that got faster is',m=='U is off your weak list, and the list is empty.',m)
    g.evaluate(SEED.replace("['U',1400]","['U',800]").replace("const w=","for(let i=0;i<3;i++)Core.record(db.stats.rx,'U',false,'K',db.dev,stamp());const w="))
    for _ in range(18): ans('KU','KU')
    m=end(); check('4 and one that is no longer missed is, without times',m.startswith('U is off'),m); g.evaluate("closeStage()")
    g.evaluate(SEED); g.evaluate("()=>{const s=db.stats.rx.U;s.m=s.m.map(e=>[e[0],500]);s.c.other=[5,5]}"); m=end(); check('4 another device does not trigger it',m=='',m); g.evaluate("closeStage()")
    # ---- file copy
    c=b.new_context(); c.add_init_script("if(!localStorage['cwtrainer.v1'])localStorage['cwtrainer.v1']=JSON.stringify({set:{call:'W9XYZ'}})")
    # window.name counts the loads, and gets an x for each time the page to be reloaded touches the address
    c.add_init_script("{const n=(parseInt(window.name)||0)+1;window.name=n+window.name.replace(/[0-9]/g,'');if(n===2){const g=Storage.prototype.getItem,r=history.replaceState;Storage.prototype.getItem=function(k){return k==='cwtrainer.v1'?null:g.call(this,k)};history.replaceState=function(...a){window.name+='x';return r.apply(this,a)}}}"); f=c.new_page(); f.goto('file://@APP@/index.html#pair=123456',wait_until='commit')
    for _ in range(300):
        try:
            if f.evaluate("document.readyState==='complete'&&!leaving&&parseInt(window.name)>2&&!history.state?.cwTry"): break
        except Exception: pass
        f.wait_for_timeout(10)
    f.wait_for_timeout(300); r=f.evaluate("[window.name,tab,link.pin||link.later]"); check('5 the page to be reloaded leaves the address alone, and the link works',r==['3x','set','123456'],r); c.close()
    # ---- updating from a version whose worker does not know the reader
    old=R+'/old'; w11=open(R+'/sw.js').read().replace(", 'qr-reader.js'",''); assert 'qr-reader' not in w11; open(R+'/sw.js','w').write(w11); g=dev(service_workers='allow'); g.wait_for_function("navigator.serviceWorker.controller",timeout=15000); ok=False; print('   saved at first:',g.evaluate("async()=>(await (await caches.open('cw-trainer-v2')).keys()).map(r=>r.url.split('/').pop()).join()"))
    for _ in range(25):
        if g.evaluate("async()=>!!(await (await caches.open('cw-trainer-v2')).match('qr-reader.js'))"): ok=True; break
        g.wait_for_timeout(200)
    check('6 the reader is saved even under an older worker',ok)
    print('errors',errs); b.close()
finally: srv.terminate()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
