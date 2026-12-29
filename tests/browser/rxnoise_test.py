import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for ua in (None,'Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.3 Mobile/15E148 Safari/604.1'):
        for n,(w,h) in ({'iphone':(393,852),'small':(320,568),'legion':(1280,752)} if not ua else {'iphone':(393,852)}).items():
            g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark',**({'user_agent':ua} if ua else {})).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
            g.evaluate("db.level.rx.koch=12;db.set.eff=20;db.set.cw=25;render()")
            hiss="Audio_.hiss?+Audio_.hiss.g.gain.value.toFixed(2):0"
            g.evaluate("startLesson('rx','calls')"); g.wait_for_timeout(600)
            tag='iPhone' if ua else n
            print(tag,'noise 0 -> hiss',g.evaluate(hiss),'| player',g.evaluate("Audio_.cur&&Audio_.cur.halt?'media':'context'"),'| overflow',g.evaluate("document.documentElement.scrollWidth-innerWidth"),'| keys past bottom',g.evaluate("Math.round([...document.querySelectorAll('.key')].pop().getBoundingClientRect().bottom)-innerHeight"))
            g.evaluate("(()=>{const i=stageIn.querySelector('input[data-set=rxNoise]');i.value=60;i.dispatchEvent(new Event('input',{bubbles:true}))})()"); g.wait_for_timeout(400)
            g.wait_for_function("lesson.phase==='answer'",timeout=20000); g.click('[data-act=replay]'); g.wait_for_timeout(200)
            print('   noise 60 -> hiss',g.evaluate(hiss),'| player',g.evaluate("Audio_.cur&&Audio_.cur.halt?'media':'context'"),'| synced',g.evaluate("!!db.ts['set.rxNoise']"))
            if n=='iphone' and not ua: g.screenshot(path='@TMP@/N-iphone.png')
            g.evaluate("closeStage()"); g.wait_for_timeout(300); print('   closed -> hiss',g.evaluate(hiss))
            g.evaluate("startLesson('tx','all')"); g.wait_for_timeout(300); print('   send lesson -> hiss',g.evaluate(hiss),'| noise slider shown',g.evaluate("!!stageIn.querySelector('[data-set=rxNoise]')")); g.evaluate("closeStage()")
    print('errors',errs); b.close()
