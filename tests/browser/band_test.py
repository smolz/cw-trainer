from playwright.sync_api import sync_playwright
LV="""async(ms)=>{const c=Audio_.ctx,a=c.createAnalyser();a.fftSize=2048;Audio_.out.connect(a);const d=new Float32Array(2048);let s=0,n=0,pk=0;const t=performance.now();while(performance.now()-t<ms){await new Promise(r=>setTimeout(r,30));a.getFloatTimeDomainData(d);for(const v of d){s+=v*v;n++;pk=Math.max(pk,Math.abs(v))}}Audio_.out.disconnect(a);return 'rms '+Math.sqrt(s/n).toFixed(3)+' peak '+pk.toFixed(2)}"""
SP="""async(ms)=>{const c=Audio_.ctx,a=c.createAnalyser();a.fftSize=8192;a.smoothingTimeConstant=0;Audio_.out.connect(a);const m=new Float32Array(a.frequencyBinCount).fill(-200),d=new Float32Array(a.frequencyBinCount);const t=performance.now();while(performance.now()-t<ms){await new Promise(r=>setTimeout(r,40));a.getFloatFrequencyData(d);d.forEach((v,i)=>m[i]=Math.max(m[i],v))}Audio_.out.disconnect(a);const w=c.sampleRate/8192;const o=[];for(let i=10;i<250;i++)if(m[i]>-45&&m[i]>=m[i-1]&&m[i]>m[i+1]&&m[i]>m[i-4]+6&&m[i]>m[i+4]+6)o.push(Math.round(i*w)+'Hz '+Math.round(m[i])+'dB');return o.join(', ')}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    g=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    st=lambda:g.evaluate("[!!Audio_.hiss,!!Audio_.crash,Audio_.near.length,Audio_.rough()].join()")
    g.evaluate("db.level.rx.koch=12;Object.assign(db.set,{vol:100,qrm:3,qsb:2,qrn:100});startLesson('rx','all')"); g.wait_for_timeout(300); print('lesson, toggle off (hiss,crash,near,rough):',st()); g.evaluate("closeStage()")
    g.evaluate("db.set.bandRx=true;startLesson('rx','all')"); g.wait_for_timeout(300); print('lesson, toggle on:',st()); g.evaluate("closeStage()"); g.wait_for_timeout(100); print('closed:',st())
    g.evaluate("startLesson('tx','all')"); g.wait_for_timeout(200); print('send lesson:',st()); g.evaluate("closeStage()")
    q="qsoSetup={type:'pota',youRun:true};ACT.qstart()"
    for n,x in (('QRN 25',"{qrn:25,qrm:0,qsb:0,noise:0}"),('QRN 100',"{qrn:100,qrm:0,qsb:0,noise:0}"),('hiss 100',"{qrn:0,noise:100}"),('QRM heavy',"{qrn:0,noise:0,qrm:3}"),('everything, vol 100',"{qrn:100,noise:100,qrm:3}")):
        g.evaluate(f"Object.assign(db.set,{x});"+q); g.wait_for_timeout(2500); print(n,g.evaluate(LV,6000),'| tone peak',g.evaluate("Audio_.vol().toFixed(2)")); g.evaluate("closeStage()")
    for m in (1,2,3):
        g.evaluate("m=>{Object.assign(db.set,{qrn:0,noise:0,qrm:m,qsb:0})}",m); g.evaluate(q); g.wait_for_timeout(500); print('QRM',m,'planned',g.evaluate("Audio_.near.map(x=>Math.round(x.hz)+'Hz '+x.g.gain.value.toFixed(2)+' '+Math.round(x.wpm)+'wpm').join(', ')"),'| heard',g.evaluate(SP,9000)); g.evaluate("closeStage()")
    print('QRM never within 100 Hz, 300 tries each:',g.evaluate("""()=>{let lo=1e9,mn=1e9;Audio_.on();for(const t of [300,600,1000]){db.set.tone=t;for(const m of [1,2,3])for(let i=0;i<300;i++){Audio_.others(0);Audio_.others(m);for(const x of Audio_.near){lo=Math.min(lo,Math.abs(x.hz-t));mn=Math.min(mn,x.hz)}}}Audio_.others(0);db.set.tone=600;return [Math.round(lo),Math.round(mn)]}"""))
    for m in (1,2):
        g.evaluate("m=>{Object.assign(db.set,{qrm:0,qsb:m})}",m); g.evaluate(q); print('QSB',m,'range dB',g.evaluate("(()=>{let a=9,b=-99;for(let t=0;t<400;t+=.1){const v=20*Math.log10(Audio_.fade(t));a=Math.min(a,v);b=Math.max(b,v)}return [a.toFixed(1),b.toFixed(1)]})()"))
        g.evaluate("void Audio_.play(Core.tokenize('TTTTT TTTTT TTTTT TTTTT TTTTT TTTTT'))"); print('   heard over 16 s:',[g.evaluate(LV,1000).split()[3] for _ in range(16)]); g.evaluate("Audio_.stop();closeStage()")
    g.evaluate("Object.assign(db.set,{vol:60,qrm:2,qsb:1,qrn:30,noise:25});tab='qso';render()"); print('QSO page:',g.inner_text('.bandd summary')); g.click('.bandd summary'); g.wait_for_timeout(100); g.click('[data-act=band][data-k=qrm][data-v="3"]'); print('after tap:',g.inner_text('.bandd summary'),'| still open',g.evaluate("$('.bandd').open"),'| synced',g.evaluate("!!db.ts['set.qrm']"))
    g.locator('.bandd').scroll_into_view_if_needed(); g.evaluate("$('.bandd').scrollIntoView()"); g.screenshot(path='@TMP@/B-qso.png')
    for w,h in ((320,568),(393,852),(1280,752)): g.set_viewport_size({'width':w,'height':h}); print(w,'overflow',g.evaluate("[document.documentElement.scrollWidth-innerWidth,...[...document.querySelectorAll('.bandp .seg')].map(e=>e.scrollWidth-e.clientWidth)]"))
    g.set_viewport_size({'width':393,'height':852}); g.evaluate("tab='set';render();$('#band').scrollIntoView()"); g.screenshot(path='@TMP@/B-set.png')
    print('errors',errs); b.close()
