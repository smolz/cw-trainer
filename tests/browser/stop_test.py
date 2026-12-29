from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for n,(w,h) in {'iphone':(390,760),'ipad':(1106,830),'small':(1024,600),'narrow':(360,700)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); g.evaluate("db.set.cw=30;db.set.eff=30"); print('==',n)
        S=lambda sel:g.locator('#stagein '+sel); st=lambda:g.evaluate("[!stage.hidden,lesson&&lesson.i,lesson&&lesson.phase,!!Audio_.cur]")
        g.evaluate("startLesson('rx','new')"); S('[data-act=quit]').click(); print(' intro closes at once:',g.evaluate("stage.hidden"))
        g.evaluate("startLesson('rx','new');nextGroup()"); g.wait_for_timeout(100); S('[data-act=lstop]').click(); print(' nothing answered yet, closes at once:',g.evaluate("stage.hidden"))
        g.evaluate("startLesson('rx','new');nextGroup()"); g.wait_for_function("lesson.phase==='answer'"); g.keyboard.press(g.evaluate("lesson.groups[0][0].toLowerCase()")); g.wait_for_function("lesson.i===1&&lesson.phase==='playing'&&Audio_.cur",timeout=9000)
        q=S('[data-act=lstop]').bounding_box(); x,y=q['x']+q['width']/2,q['y']+q['height']/2; g.touchscreen.tap(x,y); g.wait_for_timeout(120); print(' asks:',S('[role=alertdialog] b').inner_text(),st(),'fits',g.evaluate("document.documentElement.scrollWidth<=innerWidth")); g.screenshot(path=f'@TMP@/s-{n}.png'); g.keyboard.press('k'); print('  typing ignored while asking:',g.evaluate("lesson.typed.length"))
        g.touchscreen.tap(x,y); g.wait_for_timeout(200); print('  second tap in the same place keeps going, group replays:',st()); g.wait_for_function("lesson.phase==='answer'"); g.keyboard.press(g.evaluate("lesson.groups[1][0].toLowerCase()"));
        S('[data-act=lstop]').click(); g.wait_for_timeout(1200); print('  asked during auto-advance, stays quiet:',st()); g.keyboard.press('Enter'); g.wait_for_timeout(150); print('  Enter keeps going:',st()); S('[data-act=lstop]').click(); S('[data-act=quit]').click(); print('  Stop it closes:',g.evaluate("stage.hidden"),'| tries kept',g.evaluate("Object.values(db.stats.rx).reduce((a,s)=>a+Core.tries(s),0)"))
        g.evaluate("startLesson('tx','new');nextGroup();lesson.i=3;nextGroup()"); S('[data-act=lstop]').click(); print(' send asks:',S('[role=alertdialog]').count()==1,end=' '); S('[data-act=lstay]').click(); print('and keeps going:',st())
    print('errors',errs); b.close()
