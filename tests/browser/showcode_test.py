import os
from playwright.sync_api import sync_playwright
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.3 Mobile/15E148 Safari/604.1'
KEY="""async (steps)=>{const key=(t,s)=>document.dispatchEvent(new KeyboardEvent(t,{bubbles:true,cancelable:true,code:s==='L'?'ControlLeft':'ControlRight',key:'Control',location:s==='L'?1:2}));
 const t0=performance.now();for(const [t,a,s] of steps){while(performance.now()-t0<t)await new Promise(r=>setTimeout(r,2));key(a==='p'?'keydown':'keyup',s)}}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    for ua in (None,UA):
        g=b.new_context(viewport={'width':393,'height':852},has_touch=True,is_mobile=True,color_scheme='dark',**({'user_agent':ua} if ua else {})).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        tag='iPhone' if ua else 'other'; nc="stageIn.querySelectorAll('.codes > div, .col .cc').length"
        g.evaluate("db.level.rx.koch=6;db.set.cw=15;db.set.eff=15;db.set.rxOne=false;render()")
        for mode in ('off','after','during'):
            g.evaluate(f"db.set.rxShow='{mode}';startLesson('rx','all');lesson.i=12;nextGroup()")
            seen=[]; 
            for _ in range(60):
                st=g.evaluate(f"[lesson.phase,{nc},lesson.groups[lesson.i].length]"); seen.append(st[1])
                if st[0]=='answer': break
                g.wait_for_timeout(50)
            during=sorted(set(seen)); g.evaluate("type('E');type('E');type('E');type('E');type('E');ACT.submit()"); g.wait_for_timeout(200)
            print(tag,mode,'| shown while playing',during,'of',st[2],'| after answering',g.evaluate(nc),'| hint counted',g.evaluate("lesson.hinted.size"),'| timed',g.evaluate("lesson.dir==='rx'&&S().rxShow!=='during'"))
            if mode=='during' and not ua: g.screenshot(path='@TMP@/SC-rx.png')
            g.evaluate("closeStage()")
        if ua: continue
        g.evaluate("db.set.key='iambicA';db.set.sendWpm=15;startLesson('tx','all');if(lesson.phase==='intro')nextGroup();lesson.groups[0]=['G'];drawLesson()")
        g.evaluate(KEY,[[0,'p','R'],[60,'r','R']]); g.wait_for_timeout(30); print('send: live while keying',g.evaluate("stageIn.querySelector('.livecode').textContent.length>=0 && stageIn.querySelectorAll('.livecode i').length"))
        g.evaluate(KEY,[[300,'p','L'],[340,'r','L']]); g.wait_for_timeout(900)
        print('send review:',g.evaluate("lesson.phase"),'| right code shown',g.evaluate(nc),'| yours shown',g.evaluate("stageIn.querySelectorAll('.chars.mid .col .cc').length"),g.evaluate("lesson.pats.join(' ')"))
        g.screenshot(path='@TMP@/SC-tx.png'); g.evaluate("closeStage()")
    print('errors',errs); b.close()
