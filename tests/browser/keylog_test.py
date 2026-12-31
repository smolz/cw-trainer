from playwright.sync_api import sync_playwright
SEQ="""async (steps)=>{const pad=s=>document.querySelector(`.pad[data-side=${s}]`);
 const ev=(t,s,id)=>{const p=pad(s),r=p.getBoundingClientRect();p.dispatchEvent(new PointerEvent(t,{bubbles:true,cancelable:true,pointerId:id,pointerType:'touch',clientX:r.x+r.width/2,clientY:r.y+r.height/2}))};
 const key=(t,s,rep)=>document.dispatchEvent(new KeyboardEvent(t,{bubbles:true,cancelable:true,code:s==='L'?'ControlLeft':'ControlRight',key:'Control',location:s==='L'?1:2,repeat:!!rep}));
 const t0=performance.now();for(const [t,a,s,how] of steps){while(performance.now()-t0<t)await new Promise(r=>setTimeout(r,2));
   if(how==='key')key(a==='p'?'keydown':'keyup',s);else if(how==='dup')key('keydown',s,false);else ev(a==='p'?'pointerdown':'pointerup',s,s==='L'?11:12)}
 await new Promise(r=>setTimeout(r,900));return window.GOT.splice(0)}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    g=b.new_context(viewport={'width':1280,'height':752},has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    cases={'touch re-contact':[[0,'p','R'],[400,'p','L'],[430,'r','L'],[480,'r','R'],[500,'p','R'],[515,'r','R']],
           'adapter, unflagged repeat of dah':[[0,'p','R','key'],[400,'p','L','key'],[430,'r','L','key'],[450,'p','R','dup'],[500,'r','R','key']],
           'adapter G clean':[[0,'p','R','key'],[400,'p','L','key'],[430,'r','L','key'],[460,'r','R','key']]}
    for mode in ('iambicA','iambicB'):
        for n,st in cases.items():
            g.evaluate(f"db.set.key='{mode}';db.set.sendWpm=18;db.set.swap=false;window.GOT=[];if(!lesson)startLesson('tx','all');keySink.char=(c,pp)=>{{GOT.push(pp)}}")
            print(mode,n,'->',g.evaluate(SEQ,st))
        g.evaluate("closeStage()")
    # timing readout in a lesson after a wrong letter
    g=b.new_context(viewport={'width':1280,'height':752},has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    g.evaluate("db.set.key='iambicA';startLesson('tx','all');if(lesson.phase==='intro')nextGroup();lesson.groups[0]=['G'];drawLesson()"); g.evaluate(SEQ.replace("return window.GOT.splice(0)","return 1").replace("window.GOT","[]"),[[0,'p','L'],[40,'r','L'],[200,'p','R'],[260,'r','R']])
    print('review shows:',g.evaluate("lesson.phase+' | '+(document.querySelector('.timing')?.textContent||'no timing')")); g.screenshot(path='@TMP@/K.png'); g.evaluate("closeStage()")
    g.evaluate("tab='tx';render()"); g.click('[data-act=padtest]'); g.evaluate(SEQ.replace("return window.GOT.splice(0)","return 1"),[[0,'p','R','key'],[60,'r','R','key'],[300,'p','L','key'],[330,'r','L','key']])
    print('paddle test shows:',g.evaluate("document.querySelector('.timing')?.textContent"))
    print('errors',errs); b.close()
