from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(390,760),'iphonesm':(375,667),'ipad13':(1600,1200),'legion':(1280,752),'small':(1024,600)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); g.evaluate("db.level.rx.koch=21;render()")
        L=lambda:g.evaluate("[...stageIn.querySelectorAll('[data-rs]')].map(x=>x.textContent).join(' / ')+'  saved '+db.set.cw+'/'+db.set.eff"); ov=lambda:g.evaluate("[stage.scrollHeight-stage.clientHeight,document.documentElement.scrollWidth-innerWidth]")
        def setv(k,v): g.evaluate("([k,v])=>{const i=stageIn.querySelector(`input[data-set=${k}]`);i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))}",[k,v])
        g.evaluate("startLesson('rx','new')"); g.wait_for_timeout(100); a=L(); io=ov(); g.evaluate("closeStage();startLesson('rx','all');lesson.i=20;lesson.groups[20]=['K','M','R','5','BT'];nextGroup()"); g.wait_for_timeout(500); g.evaluate("hint()"); print(n,'| intro',a,io,'| lesson',L(),ov()); g.screenshot(path=f'@TMP@/R-{n}.png')
        if n=='ipad13':
            D="(()=>{const h=Core.schedule([lesson.groups[lesson.i]],rxTiming());return [Math.round(h.events[1].d*1000),+h.total.toFixed(2)]})()"
            for k,v in (('eff',5),('cw',15),('cw',4),('eff',40),('cw',12),('eff',8),('cw',18)): setv(k,v); print('   ',k,'->',v,':',L(),'| dit ms, group s',g.evaluate(D))
            x=g.locator('#stagein input[data-set=cw]').bounding_box(); g.wait_for_function("lesson.phase==='answer'",timeout=60000); g.mouse.move(x['x']+x['width']*.4,x['y']+x['height']/2); g.mouse.down(); g.mouse.move(x['x']+x['width']*.2,x['y']+x['height']/2,steps=3); g.mouse.up(); print('    dragged:',L(),'| lesson still open',g.evaluate("lesson.phase"))
            g.click('[data-act=replay]'); g.wait_for_timeout(200); print('    Play again uses it:',g.evaluate("Math.abs(Audio_.cur.starts[1]-(Core.schedule([lesson.groups[20]],rxTiming()).starts[1]))<1e-9")); g.keyboard.press('k'); print('    typing still works:',g.evaluate("lesson.typed.join('')")); g.evaluate("closeStage();tab='set';render()"); print('    Settings shows',g.inner_text('#o-cw'),g.inner_text('#o-eff'),'| syncs','set.eff' in g.evaluate("Object.keys(toDoc().latest)"))
            g.evaluate("const i=$('#s-eff');i.value=30;i.dispatchEvent(new Event('input',{bubbles:true}))"); print('    Settings: spacing raised past letters ->',g.inner_text('#o-cw'),g.inner_text('#o-eff'))
    print('errors',errs); b.close()
