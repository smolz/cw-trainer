from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'legion':(1280,752),'small':(320,568)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        g.evaluate("db.level.rx.koch=12;db.set.eff=20;db.set.cw=25;render()")
        sec=lambda:g.evaluate("[...view.querySelectorAll('h2')].find(h=>h.textContent==='Call signs').nextElementSibling.querySelector('.step .small').textContent")
        print(n,'default:',sec(),'| overflow',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
        if n=='iphone':
            g.click('[data-act=callg][data-v="North America"]'); print(' North America picked:',g.evaluate("S().callCountries.join()"),'| synced key',g.evaluate("!!db.ts['set.callCountries']"))
            g.click('[data-act=callc][data-v=uk]'); print(' plus UK:',g.evaluate("S().callCountries.join()"))
            g.check('[data-set=callLearned]'); print(' learned only:',sec())
            g.evaluate("db.level.rx.koch=3;render()"); print(' at level 4:',sec(),'| start disabled',g.evaluate("view.querySelector('[data-kind=calls]').disabled"))
            g.evaluate("db.level.rx.koch=12;render()"); g.uncheck('[data-set=callLearned]'); g.check('[data-set=callExtras]')
            g.evaluate("document.querySelector('[data-kind=calls]').scrollIntoView()"); g.screenshot(path='@TMP@/CS-page.png')
            g.click('[data-act=lesson][data-kind=calls]'); g.wait_for_function("lesson.phase==='answer'",timeout=20000)
            print(' lesson:',g.evaluate("lesson.name||'Call signs'"),'| calls',g.evaluate("lesson.groups.length"),'| first',g.evaluate("lesson.groups[0].join('')"),'| keypad has / and digits',g.evaluate("!!document.querySelector('.key[data-v=\"/\"]:not([disabled])')&&!!document.querySelector('.key[data-v=\"7\"]:not([disabled])')"))
            g.screenshot(path='@TMP@/CS-lesson.png')
            g.evaluate("lesson.groups[lesson.i].forEach(type)"); g.wait_for_function("lesson.i===1&&lesson.phase==='answer'",timeout=20000); print(' right answer moved on, right',g.evaluate("lesson.right+'/'+lesson.total"))
            g.evaluate("type('Q');type('Q');ACT.submit()"); g.wait_for_timeout(300); print(' wrong:',g.inner_text('.copy')[:60].replace('\n',' '))
            g.evaluate("lesson.i=lesson.groups.length-2;ACT.next()"); g.wait_for_function("lesson.phase==='answer'",timeout=20000); g.evaluate("lesson.groups[lesson.i].forEach(type)"); g.wait_for_function("lesson.phase==='end'",timeout=20000)
            print(' end:',g.inner_text('.copy')[:90].replace('\n',' '),'| best changed',g.evaluate("JSON.stringify(db.best.rx)"))
            g.click('[data-act=again]') if g.locator('[data-act=again]').count() else None; g.wait_for_timeout(300); print(' again works:',g.evaluate("lesson?.kind"),g.evaluate("lesson?.i"))
        g.evaluate("closeStage&&lesson&&closeStage()"); 
    print('errors',errs); b.close()
