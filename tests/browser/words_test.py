from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(393,852),'small':(320,568),'legion':(1280,752),'land':(852,393)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        g.evaluate("db.level.rx.koch=12;Object.assign(db.set,{cw:40,eff:40,missWait:0});render()")
        ans="g=>lesson.phase==='answer'"
        if n=='iphone':
            sec=lambda:g.evaluate("[...view.querySelectorAll('h2')].find(h=>h.textContent==='Words and exchanges').nextElementSibling.querySelector('.step').innerText").replace('\n',' ')
            for k in ('abbr','common','exch'): g.click(f'[data-act=wordkind][data-v={k}]'); print(k,'->',sec())
            g.evaluate("db.level.rx.koch=0;render()"); print('level 1:',sec(),'| disabled',g.evaluate("view.querySelector('[data-kind=words]').disabled")); g.evaluate("db.level.rx.koch=12;render()")
            g.evaluate("[...view.querySelectorAll('h2')].find(h=>h.textContent==='Words and exchanges').scrollIntoView()"); g.screenshot(path='@TMP@/W-page.png')
        # typed exchange, with spaces
        g.evaluate("db.set.wordKind='exch';db.set.wordLearned=false;startLesson('rx','words');lesson.items[0]='UR 559 559 OR BOB NR 12345';lesson.parts[0]=Core.wordTokens(lesson.items[0]);lesson.groups[0]=lesson.parts[0].flat();lesson.pool=Core.ALL.slice()"); g.wait_for_function("lesson.phase==='answer'",timeout=20000)
        for c in 'UR 559 558 OR BOB NR 1234': g.keyboard.press('Space' if c==' ' else c)
        g.screenshot(path=f'@TMP@/W-{n}-typing.png'); print(n,'typed:',g.evaluate("lesson.typed.join('')"),'| score not early',g.evaluate("lesson.phase")); g.keyboard.press('5'); g.wait_for_timeout(150)
        print('  review:',g.inner_text('.copy').replace('\n',' ')[:200],'| wrong count',g.evaluate("lesson.total-lesson.right"),'| overflow',g.evaluate("[document.documentElement.scrollWidth-innerWidth,stage.scrollHeight-stage.clientHeight]")); g.screenshot(path=f'@TMP@/W-{n}-review.png')
        g.evaluate("closeStage()"); before=g.evaluate("JSON.stringify(db.stats.rx)")
        # head copy
        g.evaluate("db.set.wordHead=true;db.set.wordKind='abbr';startLesson('rx','words')"); g.wait_for_function("lesson.phase==='answer'",timeout=20000); g.screenshot(path=f'@TMP@/W-{n}-head1.png'); g.keyboard.press('Q'); 
        g.click('[data-act=headshow]'); g.wait_for_timeout(100); print('  head:',g.inner_text('.copy').replace('\n',' '),'| overflow',g.evaluate("stage.scrollHeight-stage.clientHeight")); g.screenshot(path=f'@TMP@/W-{n}-head2.png')
        g.click('[data-act=headno]'); g.wait_for_function("lesson.i===1&&lesson.phase==='answer'",timeout=20000); g.keyboard.press('Enter'); g.keyboard.press('Enter'); g.wait_for_function("lesson.i===2",timeout=9000); g.keyboard.press('Enter'); print('  shown before it finished:',g.evaluate("lesson.phase")); g.keyboard.press('Space')
        print('  marks',g.evaluate("lesson.marks.join()"),'missed',g.evaluate("JSON.stringify(lesson.missed)"))
        g.evaluate("while(lesson.phase!=='end'){lesson.phase='review';headMark(true)}"); print('  end:',g.inner_text('.copy').replace('\n',' '),'| buttons',g.evaluate("[...stageIn.querySelectorAll('button')].map(b=>b.textContent).join('/')"),'| char results untouched',before==g.evaluate("JSON.stringify(db.stats.rx)"),'| best',g.evaluate("JSON.stringify(db.best.rx)"))
        g.evaluate("closeStage()")
    print('errors',errs); b.close()
