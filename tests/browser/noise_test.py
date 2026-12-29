from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_context(viewport={'width':1106,'height':830},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    g.evaluate("db.set.cw=20;db.set.eff=12;db.set.vol=70;tab='qso';qsoSetup={type:'pota',youRun:false};render();ACT.qstart();ACT.qshow()"); seen=[]
    for _ in range(9): seen.append(g.evaluate("[$('.cnow h3').textContent,$('.cnow .plain').textContent]")); g.wait_for_timeout(1300)
    print('grows while sending:'); [print('   ',x) for x in seen]
    g.wait_for_function("qso.status==='Your turn'",timeout=60000); print('   done:',g.evaluate("[$('.cnow h3').textContent,$('.cnow .plain').textContent]"))
    M="""async()=>{const ctx=Audio_.ctx,a=ctx.createAnalyser();a.fftSize=32768;const o=[];const n=Audio_.hiss;if(!n)return 'silent';n.g.connect(a);let sum=0,c=0,pk=0;for(let i=0;i<12;i++){await new Promise(r=>setTimeout(r,250));const d=new Float32Array(a.fftSize);a.getFloatTimeDomainData(d);for(const x of d){sum+=x*x;c++;pk=Math.max(pk,Math.abs(x))}}const rms=Math.sqrt(sum/c),tone=.707;n.g.disconnect(a);return `signal is ${(20*Math.log10(tone/rms)).toFixed(1)} dB over noise, tone+noise peak ${((1+pk)*Audio_.vol()).toFixed(2)}`}"""
    for v in (0,25,50,75,100): g.evaluate("v=>{const i=$('#s-noise');i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))}",v); g.wait_for_timeout(300); print('noise',v,'->',g.evaluate(M))
    g.screenshot(path='@TMP@/n1.png'); g.evaluate("db.set.cw=40;db.set.eff=40;db.set.qsoCw=0;db.set.qsoWpm=0")
    for t in ('W9XYZ','R UR 599 599 OR','73 EE'): g.wait_for_function("qso.status==='Your turn'",timeout=60000); g.fill('#qtype',t); g.keyboard.press('Enter'); g.wait_for_timeout(300)
    g.wait_for_function("qso.closed",timeout=60000); g.wait_for_timeout(100); g.screenshot(path='@TMP@/n2.png'); a=g.evaluate("qso.e.p.call"); g.locator('#stagein [data-act=qstart]').click(); g.wait_for_timeout(300); print('next QSO: new station',g.evaluate("qso.e.p.call")!=a,'| same type',g.evaluate("qso.e.type"),'| noise still on',g.evaluate("!!Audio_.hiss"),'| slider',g.evaluate("$('#s-noise').value"))
    g.evaluate("closeStage()"); print('closed: noise off',g.evaluate("Audio_.hiss===null"),'| lessons unaffected',g.evaluate("Audio_.ratio()")); print('errors',errs); b.close()
