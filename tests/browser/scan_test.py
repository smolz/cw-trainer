# Scanning the sync QR code inside the app, with a made-up camera picture; and the signal-to-noise readout against the real sound
import json,math,os,re,shutil,subprocess,sys,urllib.request
import cv2,numpy as np
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
R='@TMP@/scan'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R); os.makedirs(R+'/data'); CODE='test-code-1234567'; open(R+'/data/sync-code.txt','w').write(CODE); U='http://localhost:8098/'
srv=subprocess.Popen(['python3',R+'/server.py','--port','8098'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline()
def post(d,auth=False): return json.load(urllib.request.urlopen(urllib.request.Request(U+'pair',json.dumps(d).encode(),{'Content-Type':'application/json',**({'Authorization':'Bearer '+CODE} if auth else {})})))
def qr(b,text):      # drawn by the app itself, so this also checks that its own codes can be read
    g=b.new_page(); g.goto('file://@APP@/index.html'); m=g.evaluate("t=>Core.qr(t).map(r=>r.map(v=>v?1:0))",text); g.close(); n=len(m); a=np.full((n+8,n+8),255,np.uint8)
    for y in range(n):
        for x in range(n):
            if m[y][x]: a[y+4,x+4]=0
    return cv2.resize(a,(420,420),interpolation=cv2.INTER_NEAREST)
def film(path,img):      # a hand-held view: tilted, a little blurred, uneven light and grain
    h,w=720,1280; rng=np.random.default_rng(1); out=cv2.VideoWriter(path,cv2.VideoWriter_fourcc(*'MJPG'),10,(w,h))
    for i in range(20):
        f=np.full((h,w),110,np.uint8)
        if img is not None and i>3:
            d=6*math.sin(i); dst=np.float32([[430+d,150],[850+d,185],[830+d,580],[400+d,555]]); M=cv2.getPerspectiveTransform(np.float32([[0,0],[420,0],[420,420],[0,420]]),dst); q=cv2.warpPerspective(img,M,(w,h),borderValue=0); k=cv2.warpPerspective(np.full_like(img,255),M,(w,h)); f=np.where(k>0,q,f)
        f=cv2.GaussianBlur(f,(5,5),0).astype(np.float32)*np.linspace(.75,1,w)[None,:]+rng.normal(0,7,(h,w)); out.write(cv2.cvtColor(np.clip(f,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR))
    out.release()
def y4m(img,name):
    film('@TMP@/c.avi',img); c=cv2.VideoCapture('@TMP@/c.avi'); path='@TMP@/'+name+'.y4m'
    with open(path,'wb') as o:
        o.write(b'YUV4MPEG2 W1280 H720 F10:1 Ip A1:1 C420jpeg\n')
        while True:
            ok,f=c.read()
            if not ok: break
            o.write(b'FRAME\n'); o.write(cv2.cvtColor(f,cv2.COLOR_BGR2YUV_I420).tobytes())
    return path
errs=[]
def launch(p,path,deny=False):
    a=['--use-fake-device-for-media-stream','--autoplay-policy=no-user-gesture-required']+([f'--use-file-for-fake-video-capture={path}'] if path else [])
    return p.chromium.launch(channel='chrome',args=a)
def dev(b,url=U,cam=True,**k):
    c=b.new_context(viewport={'width':393,'height':852},service_workers='block',**k)
    if cam: c.grant_permissions(['camera'])
    g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(url); g.evaluate("tab='set';render()"); return g
box=lambda g:g.inner_text('#syncbox').replace('\n',' ')
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    pin=post({'do':'add'},True)['pin']; good=y4m(qr(b,f'{U}#pair={pin}'),'good'); other=y4m(qr(b,'https://cw.example.com/#pair=123456'),'other'); junk=y4m(qr(b,'https://example.com/menu'),'junk'); blank=y4m(None,'blank'); b.close()
    b=launch(p,good); g=dev(b); g.wait_for_selector('[data-act=scan]'); check('the reader is not loaded until it is needed',g.evaluate("!window.jsQR")); g.click('[data-act=scan]'); g.wait_for_selector('#cam'); g.wait_for_function("$('#cam')?.videoWidth>0||S().syncCode",timeout=15000)
    if g.locator('#cam').count(): g.screenshot(path='@TMP@/scan.png')
    try: g.wait_for_function("/Synced at/.test($('#syncbox').innerText)",timeout=15000); ok=True
    except Exception: ok=False
    check('scanning connects this device',ok and 'This device syncs' in box(g),box(g)[:160]); check('the camera is off afterwards',g.evaluate("cam===null&&!$('#cam')")); b.close()
    b=launch(p,other); g=dev(b); g.wait_for_selector('[data-act=scan]'); g.click('[data-act=scan]'); g.wait_for_selector('[data-act=scanother]',timeout=15000); check('a code for another server asks first',g.evaluate("!S().syncUrl&&!S().syncCode") and 'cw.example.com' in box(g),box(g)[:160]); g.click('[data-act=scanno]'); g.wait_for_selector('[data-act=scan]'); check('and can be turned down',g.evaluate("!S().syncUrl&&!link.pin")); b.close()
    b=launch(p,junk); g=dev(b); g.wait_for_selector('[data-act=scan]'); g.click('[data-act=scan]'); g.wait_for_function("/not a sync code/.test($('#camnote')?.textContent)",timeout=15000); check('another QR code is refused and scanning goes on',g.evaluate("!!cam&&!S().syncCode")); g.click('[data-act=scanstop]'); check('Cancel turns the camera off',g.evaluate("cam===null&&!$('#cam')")); b.close()
    b=launch(p,blank); g=dev(b); g.wait_for_selector('[data-act=scan]'); g.click('[data-act=scan]'); g.wait_for_function("$('#cam')?.videoWidth>0",timeout=15000); g.evaluate("window.tr=cam.stream.getTracks()[0];tab='rx';render()"); g.wait_for_timeout(500); check('leaving Settings turns the camera off',g.evaluate("cam===null&&tr.readyState==='ended'&&tab==='rx'"))
    g.evaluate("tab='set';render()"); g.wait_for_selector('[data-act=scan]'); g.click('[data-act=scan]'); g.wait_for_function("$('#cam')?.videoWidth>0",timeout=15000); g.evaluate("window.tr=cam.stream.getTracks()[0];Object.defineProperty(document,'hidden',{configurable:true,get:()=>true})"); g.wait_for_timeout(500); check('switching apps turns the camera off',g.evaluate("cam===null&&tr.readyState==='ended'")); b.close()
    b=launch(p,blank)
    for name,js,want in (('refused','Object.assign(Error(),{name:"NotAllowedError"})','may not use the camera'),('no camera','Object.assign(Error(),{name:"NotFoundError"})','No camera was found'),('busy','Object.assign(Error(),{name:"NotReadableError"})','could not be started')):
        g=dev(b); g.wait_for_selector('[data-act=scan]'); g.evaluate("()=>{navigator.mediaDevices.getUserMedia=()=>Promise.reject("+js+")}"); g.click('[data-act=scan]'); g.wait_for_selector('#pairpin'); g.wait_for_timeout(300); check('camera '+name+': says so and still takes the number',want in box(g),box(g)[:200])
    g=dev(b); g.route('**/qr-reader.js',lambda r:r.abort()); g.wait_for_selector('[data-act=scan]'); g.click('[data-act=scan]'); g.wait_for_selector('#pairpin'); g.wait_for_timeout(300); check('reader missing: says so',g.evaluate("cam===null") and 'could not be loaded' in box(g),box(g)[:200])
    f=dev(b,'file://@APP@/index.html',cam=False); f.wait_for_selector('[data-act=pairagain]'); check('no scan button in a file copy',f.locator('[data-act=scan]').count()==0); b.close()
    # ---- signal to noise: measured in the mixed sound through the same 400 Hz filter
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=dev(b,cam=False)
    M="""async([kind,n,tone])=>{Object.assign(db.set,{noiseKind:kind,noise:n,tone,vol:60,qrm:0,qrn:0,qsb:0});sample={};Audio_.on();Audio_.noise();const c=Audio_.ctx,w=ms=>new Promise(r=>setTimeout(r,ms));for(let i=0;i<40&&kind!=='gen'&&!Audio_.hiss?.rec;i++)await w(100);
      const f=c.createBiquadFilter(),s=c.createScriptProcessor(4096,1,1),z=c.createGain();f.type='bandpass';f.frequency.value=tone;f.Q.value=tone/400;z.gain.value=0;let p=0,k=0;s.onaudioprocess=e=>{for(const v of e.inputBuffer.getChannelData(0)){p+=v*v;k++}};
      (kind==='gen'?Audio_.end:(Audio_.end.connect(f),f)).connect(s);s.connect(z);z.connect(c.destination);await w(400);p=k=0;await w(7000);const noise=p/k;s.disconnect();const sig=Math.pow(Audio_.vol(),2)/2,rec=!!Audio_.hiss?.rec;sample=null;Audio_.noise();await w(300);return [10*Math.log10(sig/noise),Audio_.snr(n),rec]}"""
    for kind,n,tone in (('gen',25,600),('gen',50,600),('gen',100,600),('rec',25,600),('rec',50,600),('rec',50,800),('rec',100,450),('b20',25,600),('b20',50,540),('b20',100,900)):
        m,t,rec=g.evaluate(M,[kind,n,tone]); print(f'   {kind} {n}% {tone} Hz: heard {m:.1f} dB, shown {t} dB'); check(f'S/N {kind} {n}% {tone} Hz',abs(m-t)<2 and rec==(kind!='gen'),[m,t,rec])
    r=g.evaluate("""async()=>{const c=new OfflineAudioContext(1,48000,48000),b=await c.decodeAudioData(await (await fetch('band-20m.m4a')).arrayBuffer()),d=b.getChannelData(0),L=60*48000,o=6000;let xy=0,xx=0,yy=0;for(let i=0;i<4800;i++){const x=d[o+i-2400],y=d[o+L+i-2400];xy+=x*y;xx+=x*x;yy+=y*y}return [b.duration,xy/Math.sqrt(xx*yy)]}"""); check('the 20 m loop joins without a seam',r[0]>=60.25 and r[1]>.9,r)
    g.evaluate("db.set.noiseKind='gen';db.set.tone=600;tab='set';render()"); g.evaluate("()=>{const i=$('#s-qnoise');i.value=50;i.dispatchEvent(new Event('input',{bubbles:true}))}"); check('Settings follow the slider','about 9 dB above the noise' in g.inner_text('.bandp'),g.inner_text('.bandp')[:400])
    for w in (320,393,1280):
        g.set_viewport_size({'width':w,'height':800}); g.evaluate("()=>{db.set.rxNoise=100;db.level.rx.koch=3;startLesson('rx','all')}"); g.wait_for_timeout(200); t=g.inner_text('.ctls'); over=g.evaluate("[document.documentElement.scrollWidth-innerWidth,Math.max(...[...document.querySelectorAll('.ctls .nz span')].map(e=>{const a=e.getBoundingClientRect(),b=e.closest('label').getBoundingClientRect();return a.right-b.right}))]"); check(f'fits in a lesson at {w}','100%, S/N 0 dB' in t and over[0]<=0 and over[1]<=1,[t,over]); g.screenshot(path=f'@TMP@/sn{w}.png'); g.evaluate("closeStage()")
    # the slider must not move while its reading changes, or it slips from under a finger
    for w,h in ((320,568),(393,852),(820,1180),(1280,800),(1440,900),(844,390),(1024,768),(1100,620)):
        g.set_viewport_size({'width':w,'height':h})
        for name,start,key in (('lesson',"()=>{db.level.rx.koch=3;startLesson('rx','all')}",'rxNoise'),('QSO',"()=>{Object.assign(db.set,{call:'W9XYZ',state:'OR',name:'SAM'});qsoSetup={type:'pota',youRun:true};ACT.qstart()}",'noise')):
            g.evaluate(start); g.wait_for_timeout(100); pos=[]
            for v in (0,5,30,100): pos.append(g.evaluate("([k,v])=>{const i=stageIn.querySelector(`[data-set=${k}]`);i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}));const r=i.getBoundingClientRect();return [Math.round(r.x),Math.round(r.y),Math.round(r.width),i.closest('label').innerText.trim().replace(/\\s+/g,' ')]}",[key,v]))
            check(f'{name} slider stays put at {w}',len({tuple(x[:3]) for x in pos})==1 and pos[0][2]>=90 and 'S/N' in pos[2][3] and g.evaluate("document.documentElement.scrollWidth<=innerWidth"),pos)
            g.screenshot(path=f'@TMP@/{name}{w}.png')
            if name=='lesson': o=g.evaluate("[$('#stage').scrollHeight-$('#stage').clientHeight,innerHeight-document.querySelector('.keys').getBoundingClientRect().bottom]"); check(f'the keys still fit at {w}',o[0]<=2 and o[1]>=0,o)
            g.evaluate("closeStage()")
    print('errors',errs); b.close()
finally: srv.terminate()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
