from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    P="([...document.querySelectorAll('#stagein [data-act=padtest]')][0]||document.querySelector('#view [data-act=padtest]')).click()"
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('file://@APP@/index.html'); g.click('nav [data-v=tx]'); g.evaluate(P); m=lambda:g.inner_text('#stagein [role=status]')+' | '+g.inner_text('.lamps').replace('\n',' ')+' | '+g.inner_text('.copy > p.muted'); print(1,m())
    g.keyboard.down('ControlLeft'); g.wait_for_timeout(40); print(2,m()); g.keyboard.up('ControlLeft'); g.wait_for_timeout(500); print(3,m()); g.screenshot(path='@TMP@/pt1.png')
    g.keyboard.down('ControlRight'); g.wait_for_timeout(40); g.keyboard.up('ControlRight'); g.wait_for_timeout(700); print(4,m(),'decoded',repr(g.inner_text('.sent')))
    g.click('[data-act=testswap]'); g.evaluate(P); g.keyboard.down('ControlLeft'); g.wait_for_timeout(40); g.keyboard.up('ControlLeft'); g.wait_for_timeout(700); print('swapped: left now sends',repr(g.inner_text('.sent'))); g.click('[data-act=testswap]')
    g.evaluate(P); g.keyboard.press('z'); print(5,m())
    g.evaluate(P); g.evaluate("for(const [k,l] of [['keydown',1],['keyup',1],['keydown',2],['keyup',2]])document.dispatchEvent(new KeyboardEvent(k,{key:'Control',code:'',location:l,bubbles:true}))"); print('no code, side only:',m())
    g.evaluate(P); g.evaluate("document.dispatchEvent(new KeyboardEvent('keydown',{key:'Control',code:'',location:0,bubbles:true}))"); print('no side:',m())
    g.evaluate(P); g.wait_for_timeout(12300); print('silent:',g.inner_text('.copy')[-150:]); g.click('[data-act=quit]')
    g.evaluate("db.set.key='straight'"); g.evaluate(P); g.keyboard.down('ControlLeft'); g.wait_for_timeout(60); g.keyboard.up('ControlLeft'); print('straight:',m()); g.click('[data-act=quit]')
    for w,h in ((1024,600),(844,390)):
        g.set_viewport_size({'width':w,'height':h}); g.evaluate(P); print(w,h,'overflow',g.evaluate("stage.scrollHeight-stage.clientHeight")); g.click('[data-act=quit]')
    print('closed clean',g.evaluate("test===null&&keyer===null&&stage.hidden"),'errors',errs); b.close()
