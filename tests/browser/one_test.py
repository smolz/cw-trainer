from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'ipad':(1376,1032)}.items():
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark'); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        g.evaluate("db.level.rx.koch=5;db.level.tx.koch=5;render()"); LEN="[...new Set(lesson.groups.map(x=>x.length))].join()"
        run=lambda d,k:(g.evaluate(f"startLesson('{d}','{k}')"),g.evaluate(LEN+"+' x'+lesson.groups.length"),g.evaluate("closeStage()"))[1]
        print(n,'off',[run('rx',k) for k in('new','all')]); g.locator('.one').first.click(); print('  on',[run('rx',k) for k in('new','all')],'send unchanged',run('tx','all'),'| in sync doc',g.evaluate("JSON.stringify(toDoc().latest['set.rxOne'])"))
        g.screenshot(path=f'@TMP@/O-{n}.png'); g.reload(); g.wait_for_function("!leaving"); print('  kept after reload',g.is_checked('[data-set=rxOne]'))
        g.evaluate("custom.rx=new Set(['K']);render()"); g.click('[data-act=lesson][data-kind=custom]'); print('  one-letter drill',g.evaluate("[...new Set(lesson.groups.flat())].join()"),g.evaluate(LEN))
        g.wait_for_function("lesson.phase==='answer'",timeout=20000); g.click('[data-act=type][data-v=K]'); g.wait_for_timeout(200); print('  answered',g.evaluate("lesson.phase+' '+lesson.right")); g.evaluate("closeStage()")
        print('  tx page has checkbox',g.evaluate("tab='tx';render();!!document.querySelector('[data-set=rxOne]')"))
        g.evaluate("startLesson('rx','new')"); v=g.locator('#stagein [data-set=vol]'); v.evaluate("i=>{i.value=80;i.dispatchEvent(new Event('input',{bubbles:true}))}"); print('  volume label',g.inner_text('#stagein [data-vol]'))
    print('errors',errs); b.close()
