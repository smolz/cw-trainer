from playwright.sync_api import sync_playwright
RMS="""async()=>{const a=Audio_.ctx.createAnalyser();a.fftSize=2048;Audio_.out.connect(a);let m=0;const d=new Float32Array(2048);for(let i=0;i<14;i++){await new Promise(r=>setTimeout(r,25));a.getFloatTimeDomainData(d);for(const x of d)m=Math.max(m,Math.abs(x))}Audio_.out.disconnect(a);return +m.toFixed(3)}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(390,760),'ipad':(1106,830),'andshort':(1280,660),'small':(1024,600)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); print('==',n)
        def drag(frac):
            x=g.locator('#stagein [data-set=vol]').bounding_box(); g.mouse.move(x['x']+x['width']*.5,x['y']+x['height']/2); g.mouse.down(); g.mouse.move(x['x']+x['width']*frac,x['y']+x['height']/2,steps=4); g.mouse.up(); return g.evaluate("db.set.vol")
        ov=lambda:g.evaluate("[stage.scrollHeight-stage.clientHeight,document.documentElement.scrollWidth-innerWidth]"); near=lambda:g.evaluate("(()=>{const v=$('#stagein [data-set=vol]').getBoundingClientRect(),q=$('#stagein [data-act=quit],#stagein [data-act=qend],#stagein [data-act=lstop]').getBoundingClientRect();return Math.round(v.top-q.bottom)})()")
        g.click('[data-act=lesson][data-kind=new]'); print(' intro',ov(),'gap below Stop',near()); g.click('[data-act=begin]'); g.wait_for_timeout(600)
        g.evaluate("lesson.groups[lesson.i]=['0','0','0','0','0'];Audio_.stop();lesson.phase='playing';void playGroup()"); g.wait_for_timeout(200); a=g.evaluate(RMS); v=drag(.15); c=g.evaluate(RMS); same=g.evaluate("!!Audio_.cur"); v2=drag(.95); d=g.evaluate(RMS)
        print(' receive: loud',a,'-> vol',v,c,'-> vol',v2,d,'| same sound still playing',same and g.evaluate("!!Audio_.cur"),'| lesson still open',g.evaluate("lesson.phase"),'| overflow',ov(),'gap',near()); g.screenshot(path=f'@TMP@/v-{n}-rx.png')
        g.keyboard.press('k'); print('  typing works after dragging:',g.evaluate("lesson.typed.join('')")); g.evaluate("closeStage()"); print('  Settings agrees:',g.evaluate("(tab='set',render(),$('#s-vol').value+' '+$('#o-vol').textContent)"))
        for name,js in (('send',"startLesson('tx','new');nextGroup()"),('free',"openFree()"),('test',"openTest()"),('qso',"tab='qso';render();ACT.qstart()")):
            g.evaluate(js); g.wait_for_timeout(250); print(' ',name,'value',g.evaluate("$('#stagein [data-set=vol]').value"),'-> drag',drag(.4),'overflow',ov(),'gap',near()); g.screenshot(path=f'@TMP@/v-{n}-{name}.png'); g.evaluate("closeStage()")
    print('errors',errs); b.close()
