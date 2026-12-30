import time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    g=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    g.evaluate("db.level.rx.koch=3;db.set.rxOne=true;db.set.eff=20;render()")
    ans=lambda:g.wait_for_function("lesson.phase==='answer'",timeout=20000)
    wrong=lambda:(ans(),g.evaluate("type(lesson.groups[lesson.i][0]==='K'?'M':'K')"))
    def wait_i(i,limit=12):
        t=time.time(); g.wait_for_function(f"lesson.i==={i}",timeout=limit*1000); return round(time.time()-t,1)
    g.evaluate("startLesson('rx','all')")
    g.evaluate('db.set.missWait=5'); wrong(); g.wait_for_timeout(300); print('button',g.inner_text('[data-act=next]')); g.wait_for_timeout(2000); print('after 2 s',g.inner_text('[data-act=next]')); print('moved on after',2.3+wait_i(1),'s (default 5)')
    wrong(); g.wait_for_timeout(1500); g.click('[data-act=replay]'); g.wait_for_timeout(6000); print('Play again stops it: still on',g.evaluate("lesson.i"),g.inner_text('[data-act=next]'))
    g.click('[data-act=next]'); wrong(); g.wait_for_timeout(1000); g.click('[data-act=hint]'); g.wait_for_timeout(5500); print('Show code stops it: still on',g.evaluate("lesson.i"),g.inner_text('[data-act=next]'))
    g.click('[data-act=next]'); wrong(); g.wait_for_timeout(1000); g.click('[data-act=lstop]'); g.wait_for_timeout(6000); print('during Stop question: still on',g.evaluate("lesson.i")); g.click('[data-act=lstay]'); g.wait_for_timeout(3500); n=g.evaluate("[lesson.phase,$('[data-act=next]').textContent].join()"); print('Keep going leaves Next waiting:',n); assert n=='review,Next',n; i0=g.evaluate('lesson.i'); g.click('[data-act=next]'); g.wait_for_function('i=>lesson.i===i+1',arg=i0)
    ans(); g.evaluate("type(lesson.groups[lesson.i][0])"); print('right answer moved on after',wait_i(5),'s')
    g.evaluate("db.set.missWait=2"); wrong(); print('set to 2 s, moved on after',wait_i(6),'s')
    g.evaluate("db.set.missWait=0"); wrong(); g.wait_for_timeout(5000); print('0 waits:',g.evaluate("lesson.i"),g.inner_text('[data-act=next]')); g.click('[data-act=next]'); print('Next works', wait_i(7))
    g.evaluate("db.set.missWait=3"); wrong(); g.wait_for_timeout(500); g.click('[data-act=next]'); g.wait_for_timeout(4000); print('tapped Next during count: on',g.evaluate("lesson.i"),'(no double skip, expect 8)')
    g.evaluate("closeStage();db.set.missWait=3;startLesson('tx','all')"); g.wait_for_timeout(300); g.evaluate("for(const c of 'EEEEE')keySink?.char?keySink.char(c):0"); 
    g.evaluate("(()=>{const L=lesson;L.typed=['#'];score()})()"); g.wait_for_timeout(300); print('send mistake button',g.inner_text('[data-act=next]')); print('send moved on after',wait_i(1),'s')
    g.evaluate("closeStage();tab='set';render()"); print('setting shown:',g.inner_text('#o-missWait'))
    print('errors',errs); b.close()
