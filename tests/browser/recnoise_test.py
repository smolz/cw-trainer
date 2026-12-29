import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8131','-d','@APP@'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
LVL="""async()=>{const a=Audio_.ctx.createAnalyser();a.fftSize=8192;Audio_.out.connect(a);const d=new Float32Array(a.fftSize);let s=0,n=0;for(let k=0;k<20;k++){await new Promise(r=>setTimeout(r,50));a.getFloatTimeDomainData(d);for(const v of d){s+=v*v;n++}}a.disconnect();return Math.sqrt(s/n).toFixed(3)}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for url in ('http://localhost:8131/index.html','file://@APP@/index.html'):
        c=b.new_context(viewport={'width':393,'height':852}); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e)))
        g.goto(url); g.wait_for_timeout(800)
        g.evaluate("db.level.rx.koch=6;db.set.rxNoise=60;startLesson('rx','all')"); g.wait_for_timeout(600)
        gen=g.evaluate(LVL); kind1=g.evaluate("Audio_.hiss&&(Audio_.hiss.rec?'recorded':'generated')")
        g.evaluate("closeStage();tab='set';render()"); g.click('[data-act=noisekind][data-v=rec]'); g.evaluate("startLesson('rx','all')"); g.wait_for_timeout(1500)
        rec=g.evaluate(LVL); kind2=g.evaluate("Audio_.hiss&&(Audio_.hiss.rec?'recorded':'generated')")
        print(url[:22],'| generated level',gen,kind1,'| after choosing Recorded:',kind2,'level',rec,'| failed',g.evaluate("Audio_.recs.rec.wait>0"),'| synced',g.evaluate("!!db.ts['set.noiseKind']"))
        g.evaluate("closeStage()"); g.wait_for_timeout(300); print('   lesson closed, noise stops:',g.evaluate("!Audio_.hiss"))
        g.evaluate("tab='set';render()"); print('   note on file:', 'from a file' in g.inner_text('main'))
        if url.startswith('http'):
            g.wait_for_timeout(1500); print('   offline copy has it:',g.evaluate("caches.open('cw-trainer-v2').then(c=>c.match('band-noise.m4a')).then(r=>!!r)"),'| old cache gone',g.evaluate("caches.keys().then(k=>k.join())"))
        c.close()
    print('errors',errs); b.close()
srv.terminate()
