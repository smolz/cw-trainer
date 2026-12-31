from playwright.sync_api import sync_playwright
SEQ="""async (steps)=>{const pad=s=>document.querySelector(`.pad[data-side=${s}]`);const ev=(t,s,id)=>{const p=pad(s),r=p.getBoundingClientRect();(t==='pointerdown'?p:document.elementFromPoint(r.x+5,r.y+5)||p).dispatchEvent(new PointerEvent(t,{bubbles:true,cancelable:true,pointerId:id,pointerType:'touch',clientX:r.x+r.width/2,clientY:r.y+r.height/2}))};
 const t0=performance.now();for(const [t,a,s] of steps){while(performance.now()-t0<t)await new Promise(r=>setTimeout(r,2));ev(a==='p'?'pointerdown':'pointerup',s,s==='L'?11:12)}
 await new Promise(r=>setTimeout(r,900));return window.GOT.splice(0)}"""
G=[[0,'p','R'],[400,'p','L'],[430,'r','L'],[720,'r','R']]
P=[[0,'p','L'],[60,'p','R'],[150,'r','L'],[560,'p','L'],[590,'r','L'],[800,'r','R']]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    g=b.new_context(viewport={'width':1280,'height':752},has_touch=True,is_mobile=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
    for mode in ('iambicA','iambicB'):
        g.evaluate(f"db.set.key='{mode}';db.set.sendWpm=18;db.set.swap=false;window.GOT=[];startLesson('tx','all');const s=keySink.char;keySink.char=(c,pp)=>{{GOT.push(pp)}}")
        print(mode,'G ->',g.evaluate(SEQ,G),'| P ->',g.evaluate(SEQ,P)); g.evaluate("closeStage()")
    g.evaluate("db.set.key='iambicA';tab='tx';render()"); g.click('[data-act=padtest]'); g.wait_for_timeout(200)
    print('test screen modes:',g.evaluate("[...document.querySelectorAll('[data-act=testmode]')].map(b=>b.textContent+(b.getAttribute('aria-pressed')==='true'?'*':'')).join(' | ')"))
    g.click('[data-act=testmode][data-v=iambicB]'); print('picked:',g.evaluate("S().key+' '+keyer.cfg.type")); g.screenshot(path='@TMP@/T.png')
    g.evaluate("closeStage();tab='set';render()"); print('settings options:',g.evaluate("[...document.querySelectorAll('#s-key option')].map(o=>o.textContent+(o.selected?'*':'')).join(' | ')"))
    g.evaluate("tab='tx';render()"); print('send page line:',g.evaluate("[...view.querySelectorAll('p.muted')].map(p=>p.textContent).find(t=>t.includes('wpm'))"))
    g.evaluate("db.set.key='single';save();const d=JSON.parse(localStorage['cwtrainer.v1']);d.set.key='single';localStorage['cwtrainer.v1']=JSON.stringify(d)"); assert g.evaluate("JSON.parse(localStorage['cwtrainer.v1']).set.key")=='single'; g.reload(); k=g.evaluate("S().key"); print('a device set to the old one at a time mode now has:',k); assert k=='iambicA'; g.evaluate("tab='set';render()"); assert g.evaluate("!view.innerText.includes('ne at a time')&&![...document.querySelectorAll('#s-key option')].some(o=>o.value==='single')")
    print('errors',errs); b.close(); assert not errs
