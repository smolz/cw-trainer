from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'small':(320,568),'legion':(1280,752)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        g.evaluate("db.level.tx.koch=3;tab='tx';render();startLesson('tx','all')"); g.wait_for_timeout(200)
        lab=lambda:g.evaluate("[...stageIn.querySelectorAll('[data-ss]')].map(o=>o.textContent).join(' / ')")
        cfg=lambda:g.evaluate("JSON.stringify([keyer.cfg.wpm,+keyer.cfg.charGapDits.toFixed(2),+keyer.cfg.wordGapDits.toFixed(2)])")
        print(n,'shown',lab(),'keyer',cfg(),'overflow',g.evaluate("document.documentElement.scrollWidth-innerWidth"), 'scroll',g.evaluate("stageIn.scrollHeight-stageIn.clientHeight"))
        if n=='iphone':
            S=lambda k,v:g.evaluate(f"(()=>{{const i=stageIn.querySelector('input[data-set={k}]');i.value={v};i.dispatchEvent(new Event('input',{{bubbles:true}}))}})()")
            S('sendWpm',20); print(' speed 20:',lab(),cfg()); S('sendEff',20); print(' spacing to 20 (normal):',lab(),cfg()); S('sendWpm',25); print(' speed 25 keeps normal:',lab()); S('sendEff',12); S('sendWpm',8); print(' speed below spacing:',lab(),cfg())
            print(' receive untouched',g.evaluate("[S().cw,S().eff]"),'synced keys',g.evaluate("['set.sendWpm','set.sendEff'].map(k=>!!db.ts[k]).join()"))
            g.evaluate("closeStage();tab='set';render()"); print(' settings',g.inner_text('#o-sendWpm'),g.inner_text('#o-sendEff'))
            g.evaluate("db.set.sendWpm=15;db.set.sendEff=10;tab='tx';render();startLesson('tx','all')")
        g.screenshot(path=f'@TMP@/S-{n}.png'); g.evaluate("closeStage()")
    print('errors',errs); b.close()
