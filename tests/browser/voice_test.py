# The recorded voices: every file holds every clip, they play at the right loudness, nothing waits after them, and the device's own voice steps in
import http.server,json,os,re,struct,threading
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
errs=[]; served=[]; GONE=set()
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory='@APP@',**k)
    def do_GET(s):
        f=s.path.split('?')[0].strip('/'); served.append(f)
        if f in GONE: return s.send_error(404)
        super().do_GET()
    def log_message(s,*a): pass
IP={'user_agent':"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.4 Mobile/15E148 Safari/604.1"}
SPK="()=>{window.says=[];const s={speaking:false,pending:false,paused:false,getVoices:()=>[{name:'Daniel',lang:'en-GB',voiceURI:'v.dan'}],speak(u){says.push([u.text,u.volume]);setTimeout(()=>u.onend&&u.onend(),400)},cancel(){}};Object.defineProperty(window,'speechSynthesis',{configurable:true,value:s});window.SpeechSynthesisUtterance=function(t){this.text=t}}"
SET="Object.assign(db.set,{cw:35,eff:35,groups:6,wordHead:true,headAuto:1,headSpeak:true,wordLearned:false,wordKind:'abbr'})"
WATCH="()=>{window.log=[];const now=()=>Math.round(performance.now());const p=Audio_.play;Audio_.play=function(...a){log.push(['morse',now()]);const r=p.apply(this,a);r.then(()=>log.push(['morse end',now()]));return r};const s=Audio_.say;Audio_.say=function(x,r){log.push(['voice',now(),+(x.length/r).toFixed(2)]);const q=s.call(this,x,r);q.then(ok=>log.push(['voice end',now(),ok]));return q}}"
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=h.serve_forever,daemon=True).start(); U=f'http://localhost:{h.server_port}/index.html'
    def dev(url=U,**k):
        g=b.new_context(**{'viewport':{'width':1000,'height':800},'service_workers':'block',**k}).new_page(); g.on('pageerror',lambda e:errs.append((e.stack or str(e))[:200])); g.goto(url); g.evaluate(SPK); return g
    g=dev(); all_=g.evaluate("Core.allClips()"); names=g.evaluate("Object.keys(CLIP_VOICES)")
    for v in names:
        d=open(f'@APP@/voice-{v}.bin','rb').read(); n=struct.unpack('<I',d[:4])[0]; idx=json.loads(d[4:4+n]); end=max(o+l for o,l in idx.values()); check(f'{v}: every clip is there, and the file is whole',set(idx)==set(all_) and end==len(d)-4-n,[len(set(all_)-set(idx)),end,len(d)-4-n]); check(f'{v}: under 2 MB',len(d)<2e6,len(d))
    r=g.evaluate("()=>{const s=new Set(Core.allClips()),no=[];for(let i=0;i<4000;i++)for(const e of Core.makeWords('exch',5))for(const x of Core.spoken(e))if(!s.has(x))no.push([e,x]);return no.slice(0,5)}"); check('any exchange can be said with the clips',not r,r)
    for raw,want in (('UR 5NN 5NN OR OR','your signal report is|599|Oregon'),('NAME AL AL','my name is|Al'),('RIG K3 ES ANT EFHW','my radio is|K|3|and my antenna is|end fed half wave'),('WX SNOW 73 F','the weather is|snow|seventy|3|degrees'),('PWR 100 W ANT LOOP','power|one hundred|watts|antenna|loop'),('CQ POTA DE K7ABC K','calling any station, parks on the air, this is|K|7|A|B|C|over'),('5NN DE','599|Delaware'),('BOB GA','Bob|Georgia'),('REF W7O/NC 007','summit reference|W|7|O|/|N|C|0|0|7')): r='|'.join(g.evaluate("t=>Core.spoken(t)",raw)); check('said: '+raw,r==want,r)
    check('nothing is downloaded until it is wanted',not any('voice-' in x for x in served),[x for x in served if 'voice-' in x])
    # ---- loudness and sound
    r=g.evaluate("""async()=>{const rms=x=>{const n=441,e=[];for(let i=0;i+n<x.length;i+=n){let s=0;for(let k=0;k<n;k++)s+=x[i+k]*x[i+k];e.push(Math.sqrt(s/n))}const t=Math.max(...e)*.1,q=e.filter(v=>v>t);return 20*Math.log10(Math.sqrt(q.reduce((a,v)=>a+v*v,0)/q.length))};const out={};for(const id of Object.keys(CLIP_VOICES)){const l=[];let top=0;for(const w of ['thanks','this frequency is busy','599','Oregon','A','good morning','the']){const x=await Rec.clip(id,w);l.push(+rms(x).toFixed(1));for(const v of x)top=Math.max(top,Math.abs(v))}out[id]=[Math.min(...l),Math.max(...l),+top.toFixed(2)]}return out}"""); check('all clips are about equally loud, and none is cut off',all(v[1]-v[0]<4 and -20<v[0]<-14 and v[2]<=1 for v in r.values()),r)
    # ---- a lesson, on both kinds of device
    for name,k in (('an iPad',IP),('a computer',{})):
        g=dev(**k); g.evaluate(SET); g.evaluate("tab='rx';render()"); g.wait_for_function("()=>Rec.state.emma==='ready'",timeout=9000); check(f'{name}: Emma is the default, and the page says it is ready','works offline' in g.inner_text('#voicebox') and g.input_value('#s-headVoice')=='rec:emma',g.inner_text('#voicebox')[-120:])
        g.evaluate(WATCH); g.click('[data-act=lesson][data-kind=words]'); g.wait_for_function("()=>log.filter(x=>x[0]==='morse').length>=3",timeout=30000); L=g.evaluate("log"); ends=[x for x in L if x[0]=='voice end']; nxt=[next(y[1] for y in L if y[0]=='morse' and y[1]>x[1])-x[1] for x in ends[:2]]
        check(f'{name}: each answer is spoken to the end, and the next Morse is not kept waiting',len(ends)>=2 and all(x[2] for x in ends[:2]) and all(1000<q<2800 for q in nxt),[nxt,L]); check(f'{name}: the device\'s own voice is not used, and Start does not wait',not g.evaluate("says") and L[0][0]=='morse',g.evaluate("says")); t=[x for x in L if x[0] in('voice','voice end')]; check(f'{name}: it takes as long as it should',abs((t[1][1]-t[0][1])/1000-t[0][2])<.6,t[:2])
    g=dev(**IP); g.evaluate(SET); g.evaluate("db.set.wordKind='exch';db.set.vol=60;tab='rx';render()"); g.wait_for_function("()=>Rec.state.emma==='ready'"); g.evaluate(WATCH); g.evaluate("()=>{startLesson('rx','words');lesson.items[0]='UR 5NN OR';lesson.parts[0]=[['U','R'],['5','N','N'],['O','R']];lesson.groups[0]=lesson.parts[0].flat();window.gains=[];const f=Audio_.playData;Audio_.playData=function(x,r,o){gains.push(o.gain());return f.call(this,x,r,o)}}"); g.wait_for_function("()=>log.some(x=>x[0]==='voice end')",timeout=20000); v=next(x for x in g.evaluate("log") if x[0]=='voice'); check('an exchange is joined into one sentence',2<v[2]<6,v); r=g.evaluate("gains"); check('the volume slider moves both, with the voice brought up to the Morse',abs(r[0]-.353)<.01 and r[1]>.95,r)
    g=dev(**IP); g.evaluate(SET); g.evaluate("tab='rx';render()"); g.wait_for_function("()=>Rec.state.emma==='ready'"); g.evaluate(WATCH); g.click('[data-act=lesson][data-kind=words]'); g.wait_for_function("()=>log.some(x=>x[0]==='voice')",timeout=20000); g.click('[data-act=headpause]'); g.wait_for_timeout(300); a=g.evaluate("[!!Audio_.cur,log.at(-1)[2]]"); g.wait_for_timeout(2500); i=g.evaluate("lesson.i"); g.click('[data-act=headpause]'); g.wait_for_function("()=>lesson.i===1",timeout=9000); check('Pause cuts the voice off, and Resume goes on',a==[False,False] and i==0,[a,i])
    g.wait_for_function("()=>log.filter(x=>x[0]==='voice').length>1",timeout=20000); g.click('[data-act=headno]'); g.wait_for_timeout(150); check('Missed it cuts the voice off',g.evaluate("!Audio_.cur&&lesson.marks[1]===false"))
    # ---- choosing, hearing, and when it cannot be had
    g=dev(**IP); g.evaluate(SET); g.evaluate("tab='rx';render()"); g.evaluate(WATCH); o=g.evaluate("[...document.querySelectorAll('#s-headVoice option')].map(x=>x.textContent)"); check('the list has the recorded voices first, then the device',o[:4]==['Emma, British','Lewis, British','Heart, American','Michael, American'] and 'Daniel' in o,o)
    if 'voice-lewis.bin' in os.listdir('@APP@'): g.select_option('#s-headVoice','rec:lewis'); g.wait_for_function("()=>Rec.state.lewis==='ready'&&log.some(x=>x[0]==='voice')",timeout=9000); check('choosing Lewis downloads and plays him',True)
    g.click('[data-act=sayit]'); g.wait_for_timeout(500); check('Hear it plays the chosen voice',g.evaluate("log.filter(x=>x[0]==='voice').length")>=1 and not g.evaluate("says")); g.select_option('#s-headVoice','accent:en-GB'); g.wait_for_timeout(200); g.click('[data-act=sayit]'); check('an accent uses the device\'s own',len(g.evaluate("says"))>0); check('and says what that means on an iPad','about 3 seconds' in g.inner_text('#voicebox'),g.inner_text('#voicebox')[-200:])
    GONE.add('voice-emma.bin'); g=dev(**IP); g.evaluate(SET); g.evaluate("tab='rx';render()"); g.wait_for_function("()=>Rec.state.emma==='failed'",timeout=9000); g.wait_for_timeout(100); m=g.inner_text('#voicebox'); g.click('[data-act=lesson][data-kind=words]'); g.wait_for_function("()=>says.length>=2",timeout=20000); r=g.evaluate("says"); check('no download: it says so, and the device\'s own voice is used','could not be downloaded' in m and r[0][1]==0 and r[1][1]==1,[m[-160:],r]); GONE.clear()
    # ---- offline, with the real service worker
    c=b.new_context(service_workers='allow'); g=c.new_page(); g.goto(U); g.wait_for_function("()=>navigator.serviceWorker.controller",timeout=9000); g.evaluate(SET); g.evaluate("save();tab='rx';render()"); g.wait_for_function("()=>Rec.state.emma==='ready'",timeout=9000); g.wait_for_timeout(800); GONE.add('voice-emma.bin'); c.set_offline(True); g.reload(); g.evaluate("tab='rx';render()"); g.wait_for_timeout(1500); r=g.evaluate("Rec.state.emma"); check('once downloaded it works offline',r=='ready',r); GONE.clear(); c.close()
    f=dev(url='file://@APP@/index.html'); f.evaluate(SET); f.evaluate("tab='rx';render()"); check('a copy opened as a file offers only the device\'s voices',f.locator('#s-headVoice optgroup[label="Recorded voices"]').count()==0 and f.input_value('#s-headVoice')=='')
    check('no page had an error',not errs,errs); b.close()
print(len(bad),'broken:',bad); raise SystemExit(bool(bad))
