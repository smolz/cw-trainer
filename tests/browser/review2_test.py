# Checks from a second outside review: sync and pairing, pileups, sound, and updates. Each line is one reported problem.
import json,os,re,shutil,subprocess,sys,time,urllib.request
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print(('pass ' if ok else 'BROKEN'),n,note)
    if not ok: bad.append(n)
R='@TMP@/rv2'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R); os.makedirs(R+'/data'); CODE='test-code-1234567'; open(R+'/data/sync-code.txt','w').write(CODE); U='http://localhost:8097/'
def serve():
    s=subprocess.Popen(['python3',R+'/server.py','--port','8097'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); s.stdout.readline(); return s
srv=serve()
IP="Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.4 Mobile/15E148 Safari/604.1"
doc=lambda: json.load(open(R+'/data/progress.json'))
HIDE="h=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>h});document.dispatchEvent(new Event('visibilitychange'))}"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def dev(url=U,**k):
        g=b.new_context(**{'viewport':{'width':393,'height':852},'service_workers':'block',**k}).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(url); return g
    def tab(g,t): g.evaluate("t=>{tab=t;render()}",t)
    box=lambda g:g.inner_text('#syncbox').replace('\n',' ')
    # ---- sync and pairing
    A=dev(); A.evaluate("c=>{db.set.syncCode=c;for(const [k,v] of [['theme','night'],['call','W1AW'],['cw',25]]){db.set[k]=v;touch('set.'+k)}save();return sync()}",CODE)
    tab(A,'set'); A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); pin=A.inner_text('.pin')
    B=dev(); tab(B,'set'); B.wait_for_selector('#pairpin'); B.fill('#pairpin',pin); B.click('#pairform button'); B.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); B.wait_for_timeout(300)
    check('1.1 settings and theme appear right after pairing',B.evaluate("document.documentElement.dataset.theme==='night'&&$('#s-cw').value==='25'"))
    C=dev(); tab(C,'set'); C.wait_for_selector('#pairpin'); C.evaluate("$('.byhand').open=true"); C.fill('#s-syncCode','half-a-c'); C.wait_for_timeout(3800); x=C.evaluate("syncMsg"); check('1.2 half a code is not tried',"did not accept" not in x,x)
    C.fill('#s-syncCode',CODE); C.wait_for_timeout(3800); t=box(C); synced=C.evaluate("/Synced/.test(syncMsg)"); check('1.2 the panel agrees with the state',synced==('This device syncs' in t)); C.click('#syncbox .byhand button:not(.eye)') if not synced else None; C.wait_for_timeout(800); check('1.2 the button connects','This device syncs' in box(C))
    F=dev('file://@APP@/index.html'); tab(F,'set'); F.wait_for_selector('[data-act=pairagain]'); check('1.3 one server address box',F.evaluate("document.querySelectorAll('#s-syncUrl').length")==1)
    C.evaluate("c=>{db.set.syncCode=c;save();render()}",CODE); A.wait_for_function("!$('.pin')",timeout=9000); A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); C.click('[data-act=pairadd]'); C.wait_for_selector('.pin'); A.wait_for_function("!$('.pin')",timeout=9000); m=A.evaluate("pair.msg"); check('1.4 a replaced number is not blamed on wrong tries','wrong' not in m,m)
    srv.terminate(); srv.wait(); srv=serve(); C.wait_for_function("!$('.pin')",timeout=9000); m=C.evaluate("pair.msg"); check('1.4 nor after a server restart','wrong' not in m,m)
    D=dev(); tab(D,'set'); D.wait_for_selector('#pairpin'); r=D.evaluate("""async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),f=window.fetch;let n=0;window.fetch=(u,o)=>/pair/.test(u)&&n++===0?w(600).then(()=>{throw new TypeError('x')}):f(u,o);pairStatus();await w(50);await pairStatus();const a=pair.state;await w(900);window.fetch=f;return [a,pair.state]}"""); check('1.5 a slow old answer does not replace a newer one',r==['join','join'],r)
    j=doc(); j['doc']['latest']['set.theme']=['solarized',9999999999999]; j['v']+=1; json.dump(j,open(R+'/data/progress.json','w')); A.evaluate("sync()"); A.wait_for_timeout(500); check('1.6 a setting from a newer version stays on the server',doc()['doc']['latest'].get('set.theme')==['solarized',9999999999999],doc()['doc']['latest'].get('set.theme'))
    r=A.evaluate("""()=>{const t=Date.now()-60000;db.log=[{id:'old',t:t-90000,e:t-80000,k:'pota',c:'A',f:{},n:1,of:1},{id:'new',t:t-1000,e:t+1000,k:'pota',c:'B',f:{},n:1,of:1}];const d=JSON.parse(JSON.stringify(toDoc()));d.latest['set.logFrom']=[t,Date.now()+1e6];fromDoc(d);const o=db.log.map(e=>e.id).join();db.log=[];return o}"""); check('1.7 a contact finished after a log clear is kept',r=='new',r)
    G=dev(user_agent=IP); G.evaluate("startLesson('rx','all');location.hash='#pair=123456'"); G.wait_for_timeout(300); G.evaluate("closeStage()"); G.wait_for_timeout(500); check('1.8 a scan during a lesson is kept for afterwards',G.evaluate("tab==='set'&&$('#pairpin')?.value==='123 456'"))
    H=dev(user_agent=IP); tab(H,'set'); H.wait_for_selector('#pairpin'); H.evaluate("()=>{const f=window.fetch;window.fetch=(u,o)=>/pair/.test(u)?new Promise(r=>setTimeout(()=>r(f(u,o)),700)):f(u,o)}"); H.fill('#pairpin','111 222'); H.click('#pairform button'); H.wait_for_timeout(250); t=box(H); check('1.8 no Safari advice for a typed number','Safari' not in t,t[:60])
    # ---- pileups
    Q=dev(); Q.evaluate("Object.assign(db.set,{call:'W9XYZ',state:'OR',qsoCw:30,qsoWpm:30,sendWpm:25,sendEff:25,pileSize:3})")
    core=lambda s:Q.evaluate("(()=>{const me={call:'W9XYZ',state:'OR'},q=new Core.Pileup(me,3);q.receive('CQ TEST W9XYZ');"+s+"})()")
    for t in ('CALL R','W9XYZ R','R','CALL TU'): check(f'2.2 "{t}" ends the contact',core("q.receive(q.callers[0].call+' 5NN OR');return !!q.receive('"+t+"'.replace('CALL',q.cur.call)).worked"))
    r=core("q.callers[0].call='W5NNA';q.callers[1].call='W7XY';q.callers[2].call='K1AB';return q.receive('W5NN?').say.map(x=>x.t).join()"); check('2.3 W5NN? brings back only W5NNA','W7XY' not in r and 'W5NNA' in r,r)
    r=core("q.callers[0].call='K7ABC';q.callers[1].call='W7XY';q.callers[2].call='K1AB';return [q.receive('K7 5NN OR').say.map(x=>x.t).join(),q.receive('K7?').say.map(x=>x.t).join()]"); check('2.3 part of a call with a report still works',all('K7ABC' in x and 'K1AB' not in x for x in r),r)
    Q.evaluate("qsoSetup={type:'pile',youRun:true};tab='qso';render();ACT.qstart();ACT.qshow()"); yt="qso&&qso.status==='Your turn'"
    def send(t): Q.fill('#qtype',t); Q.keyboard.press('Enter'); Q.wait_for_timeout(150)
    send('CQ TEST W9XYZ'); Q.wait_for_function(yt,timeout=30000); c1=Q.evaluate("qso.e.callers[0].call"); send(c1+' 559 OR'); Q.wait_for_function("Audio_.cur",timeout=5000); r=Q.evaluate("async()=>{let hi=-1,w=0;while(Audio_.cur){hi=Math.max(hi,Audio_.at(qso.sound));w=Math.max(w,qso.words);await new Promise(r=>setTimeout(r,30))}return [hi,w]}"); check('2.5 letters are followed when one station sends',r[0]>=3 and r[1]>=2,r)
    Q.wait_for_function(yt); send('TU'); Q.wait_for_function(yt,timeout=30000); c2=Q.evaluate("qso.e.callers[0].call"); send(c2+'5NN'); Q.wait_for_function(yt,timeout=30000); send('TU'); r=Q.evaluate("db.log.slice(-2).map(e=>e.s)"); check('2.4 each contact logs the report sent to it',r==['559','5NN'],r)
    Q.wait_for_function(yt,timeout=30000); c3=Q.evaluate("qso.e.callers[0].call"); send(c3+' 5NN OR'); Q.wait_for_timeout(200); Q.evaluate("paddle('L',true);paddle('L',false)"); Q.wait_for_timeout(300); n=Q.evaluate("qso.air.length"); Q.wait_for_timeout(9000); r=Q.evaluate("qso.air.filter(x=>x.who==='them').at(-1).t"); check('2.1 a bumped paddle does not lose the reply',r.startswith('R UR'),r); Q.evaluate("closeStage()")
    # ---- sound
    Q.evaluate("Object.assign(db.set,{qrm:3,qrn:60,noise:40});qsoSetup={type:'pota',youRun:true};ACT.qstart()"); Q.wait_for_timeout(500); Q.evaluate("soundLost()"); check('3.1 nothing keeps running when the sound is lost',Q.evaluate("!Audio_.near.length&&!Audio_.hiss&&!Audio_.crash")); Q.evaluate("closeStage();Object.assign(db.set,{qrm:0,qrn:0,noise:0})")
    I=dev(user_agent=IP); I.evaluate("Object.assign(db.set,{call:'W9XYZ',state:'OR',qsoCw:15,qsoWpm:15});window.live=new Set();const c=URL.createObjectURL,r=URL.revokeObjectURL;URL.createObjectURL=b=>{const u=c.call(URL,b);live.add(u);return u};URL.revokeObjectURL=u=>{live.delete(u);r.call(URL,u)}")
    I.evaluate("Audio_.on();window.n0=live.size;HTMLMediaElement.prototype.play0=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){return this===Audio_.tone?Promise.reject(Object.assign(Error('no'),{name:'NotAllowedError'})):this.play0()};qsoSetup={type:'pota',youRun:false};ACT.qstart();ACT.qshow()"); I.wait_for_timeout(1500)
    r=I.evaluate("async()=>{let hi=-1;const t=Date.now();while(Date.now()-t<3000){hi=Math.max(hi,qso.words||0);await new Promise(r=>setTimeout(r,30))}return [hi,!!document.querySelector('#air .now'),live.size-n0]}"); check('3.2 letters are followed after the media player fails',r[0]>=1 and r[1],r); check('3.2 no leftover sound files',r[2]<=0,r[2]); I.evaluate("HTMLMediaElement.prototype.play=HTMLMediaElement.prototype.play0;closeStage()")
    I.evaluate("ACT.qstart()"); I.wait_for_timeout(1200); a=I.evaluate("!!Audio_.cur&&!Audio_.tone.paused"); I.evaluate(HIDE,True); I.wait_for_timeout(200); check('3.4 leaving the app stops the sound on an iPhone',a and I.evaluate("!Audio_.cur&&Audio_.tone.paused"),a); I.evaluate(HIDE,False); I.wait_for_timeout(200); I.click('#stagein .air'); I.wait_for_timeout(900); check('3.4 and it starts again after a tap',I.evaluate("!!Audio_.cur"))
    r=I.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));Audio_.stop();db.set.vol=100;Audio_.play(Core.tokenize('CQ CQ CQ CQ'),Core.timing(12,12));await w(900);const s1=Audio_.tone.src,h1=Audio_.cur,p1=h1.now();const i=document.createElement('input');i.type='range';i.dataset.set='vol';i.value=20;stageIn.append(i);i.dispatchEvent(new Event('input',{bubbles:true}));i.dispatchEvent(new Event('change',{bubbles:true}));await w(700);const o=[s1!==Audio_.tone.src,Audio_.cur===h1&&h1.now()-p1>.5&&h1.now()-p1<1,!!Audio_.cur,!Audio_.tone.paused];Audio_.stop();return o}"); check('3.6 the volume slider works during a transmission on an iPhone',all(r),r); I.evaluate("closeStage()")
    r=Q.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms)),f=window.fetch;Audio_.recs={};db.set.noiseKind='rec';db.set.noise=40;let n=0;window.fetch=(u,o)=>/m4a/.test(u)&&!n++?Promise.reject(new TypeError('offline')):f(u,o);void sampleStart();await w(600);sampleStop();const D=Date.now;Date.now=()=>D()+60000;await w(300);void sampleStart();await w(1800);const ok=!!Audio_.hiss?.rec;sampleStop();Date.now=D;window.fetch=f;db.set.noiseKind='gen';db.set.noise=0;return ok}"); check('3.3 the recorded noise is tried again after a failure',r)
    Q.evaluate("Object.assign(db.set,{bandRx:true,qrm:2,rxNoise:40});startLesson('rx','new')"); Q.wait_for_timeout(300); st="[lesson.phase,!!Audio_.hiss,Audio_.near.length]"; r=Q.evaluate(st); check('3.5 the noise can be set on the first screen of a lesson',r==['intro',True,2],r); Q.evaluate("ACT.begin?ACT.begin():nextGroup()"); Q.wait_for_timeout(300); r=Q.evaluate(st); check('3.5 noise during the lesson',r[1] and r[2]==2,r); Q.evaluate("lesson.total=1;finish()"); Q.wait_for_timeout(300); r=Q.evaluate(st); check('3.5 quiet on the last screen',r==['end',False,0],r); Q.evaluate("closeStage()")
    # ---- updates (the first version gets an old file time: the server compares whole seconds, so two versions within one second look the same)
    def put(v): s=open('@APP@/index.html',encoding='utf-8').read(); open(R+'/index.html','w',encoding='utf-8').write(re.sub(r"const APP_VERSION = '[^']+'",f"const APP_VERSION = '{v}'",s,count=1))
    put('9.0.0'); os.utime(R+'/index.html',(1.7e9,1.7e9)); V=dev(service_workers='allow'); V.wait_for_function("navigator.serviceWorker.controller",timeout=15000); V.wait_for_timeout(600); put('9.0.1'); open(R+'/manifest.webmanifest','a').write('\n\n'); V.reload(); V.wait_for_selector('#update',timeout=12000)
    V.wait_for_timeout(500); r=V.evaluate("async()=>(await (await caches.match('manifest.webmanifest')).text()).endsWith('\\n\\n')"); check('4.5 a new version refreshes the other files too',r); V.click('[data-act=later]'); V.wait_for_timeout(9000); check('4.1 Later is remembered',not V.locator('#update').count())
    sw=open('@APP@/sw.js').read(); check('4.2 updates skip the browser cache',"no-cache" in sw or "'reload'" in sw)
    r=V.evaluate("async h=>{const D=Date.now;const set=x=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>x});document.dispatchEvent(new Event('visibilitychange'))};let n=0;const f=window.fetch;window.fetch=(u,o)=>{if(u==='./'){n++;return Promise.reject(new TypeError('offline'))}return f(u,o)};Date.now=()=>D()+2*3600e3;set(true);set(false);await new Promise(r=>setTimeout(r,200));const a=n;Date.now=()=>D()+2*3600e3+300e3;set(true);set(false);await new Promise(r=>setTimeout(r,200));Date.now=D;window.fetch=f;return [a,n]}"); check('4.3 a failed look for updates is tried again',r[0]==1 and r[1]==2,r)
    print('errors',errs); b.close()
finally: srv.terminate()
# ---- a server that redirects /index.html to /
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
import threading
class HH(SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='@APP@',**k)
    def do_GET(s):
        if s.path.startswith('/index.html'): s.send_response(301); s.send_header('Location','/'); s.send_header('Content-Length','0'); s.end_headers(); return
        super().do_GET()
    def log_message(s,*a): pass
h=ThreadingHTTPServer(('127.0.0.1',8096),HH); threading.Thread(target=h.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); g=b.new_page(); g.goto('http://localhost:8096/'); g.wait_for_function("navigator.serviceWorker.controller",timeout=15000); g.wait_for_timeout(500)
    try: g.goto('http://localhost:8096/index.html',timeout=8000); ok=g.evaluate("typeof APP_VERSION==='string'"); e=''
    except Exception as x: ok=False; e=str(x).split('\n')[0][:90]
    check('4.4 opens offline-ready behind a redirecting server',ok,e); b.close()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
