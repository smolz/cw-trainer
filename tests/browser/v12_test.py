# Version 1.2: the weak list message and the Escape key
import re,shutil,sys,os
from playwright.sync_api import sync_playwright
bad=[]; SHOTS='@TMP@/shots'; os.makedirs(SHOTS,exist_ok=True)
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def dev(**k):
        g=b.new_context(**{'viewport':{'width':1100,'height':760},**k}).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); return g
    g=dev()
    # ---- weak list: KMRSUA learned; R is missed often, U is slow
    seed="""()=>{closeStage();db.stats.rx={};db.stats.tx={};db.level.rx.koch=2;db.set.rxOne=true;db.set.groups=10;db.set.cw=40;db.set.eff=40;
      const add=(c,n,ok,ms)=>{for(let i=0;i<n;i++)Core.record(db.stats.rx,c,ok(i),'K',db.dev,stamp(),ms)};
      for(const c of 'KMSA')add(c,12,()=>true,500);add('R',10,i=>i>1,500);add('U',10,()=>true,3000);return Core.weak(db.stats.rx,Core.learned('koch',2))}"""
    end="L=>{const el=document.querySelector('.offw');return el?el.textContent:''}"
    def finish(fn): g.evaluate("f=>{Audio_.stop();(0,eval)('('+f+')')();lesson.total=1;finish()}",fn); return g.evaluate(end)
    w=g.evaluate(seed); check('R and U start weak',sorted(w)==['R','U'],w)
    g.evaluate("startLesson('rx','all')"); m=finish("()=>{for(let i=0;i<20;i++)Core.record(db.stats.rx,'R',true,'R',db.dev,stamp(),500);lesson.did={R:{timed:true}}}"); check('one leaves',m=='R is off your weak list.',m)
    g.evaluate(seed); g.evaluate("startLesson('rx','weak')"); m=finish("()=>{for(let i=0;i<20;i++)for(const c of 'RU')Core.record(db.stats.rx,c,true,c,db.dev,stamp(),500);lesson.did={R:{timed:true},U:{timed:true}}}"); check('both leave and the list is empty',m=='R and U are off your weak list, and the list is empty.',m); g.screenshot(path=SHOTS+'/weak.png')
    g.evaluate("closeStage()"); g.evaluate(seed); g.evaluate("startLesson('rx','all')"); m=finish("()=>{Core.record(db.stats.rx,'R',false,'K',db.dev,stamp(),500)}"); check('nothing said when it stays weak',m=='',m)
    g.evaluate(seed); g.evaluate("startLesson('rx','all')"); m=finish("()=>{for(const c of 'KMSA')for(let i=0;i<20;i++)Core.record(db.stats.rx,c,true,c,db.dev,stamp(),2500)}"); check('nothing said for one that was not practised',m=='',m)
    g.evaluate(seed); g.evaluate("db.set.wordKind='common';db.set.wordLearned=true;db.set.wordHead=true;startLesson('rx','words')"); check('head copy starts',g.evaluate("!!lesson")); m=finish("()=>{}") if g.evaluate("!!lesson") else ''; check('head copy says nothing',m=='',m)
    # a whole lesson answered through the keyboard
    g.evaluate(seed); g.evaluate("db.set.missWait=0;startLesson('rx','weak')")
    for _ in range(80):
        if g.evaluate("lesson.phase==='end'"): break
        g.wait_for_function("['answer','end'].includes(lesson.phase)",timeout=9000)
        if g.evaluate("lesson.phase==='end'"): break
        g.keyboard.press(g.evaluate("lesson.groups[lesson.i][0]").lower()); g.wait_for_function("i=>lesson.phase==='end'||lesson.i!==i",arg=g.evaluate("lesson.i-(lesson.phase==='answer'?0:1)"),timeout=9000)
    print('   whole lesson:',g.evaluate("[lesson.right,lesson.total]"),g.evaluate(end)); check('a real lesson reaches its score',g.evaluate("lesson.phase==='end'&&lesson.right===lesson.total")); g.evaluate("closeStage()")
    # ---- Escape
    esc=lambda:g.keyboard.press('Escape'); hid=lambda:g.evaluate("stage.hidden")
    g.evaluate(seed); g.evaluate("startLesson('rx','new')"); esc(); check('Escape closes the first screen',hid())
    g.evaluate("startLesson('rx','all');"); g.wait_for_function("lesson.phase==='answer'"); g.keyboard.press('ArrowDown'); g.evaluate("lesson.i||lesson.typed.push('K')"); esc(); check('Escape asks during a lesson',g.evaluate("lesson.ending===true") and g.locator('[role=alertdialog]').count()==1 and not hid())
    esc(); check('Escape again keeps going',g.evaluate("lesson.ending===false") and not hid()); g.wait_for_timeout(300); esc(); g.keyboard.press('ArrowLeft'); check('arrow reaches Quit',g.evaluate("document.activeElement.dataset.act")=='quit'); g.keyboard.press('ArrowRight'); check('and back',g.evaluate("document.activeElement.dataset.act")=='lstay'); g.keyboard.press('ArrowLeft'); g.keyboard.press('Enter'); check('Enter quits',hid())
    g.evaluate("startLesson('rx','all');lesson.total=1;finish()"); esc(); check('Escape closes the score',hid())
    g.evaluate("db.level.tx.koch=2;startLesson('tx','all');lesson.typed.push('K')"); esc(); check('asks in a sending lesson',g.evaluate("lesson.ending===true")); esc(); check('sending goes on',g.evaluate("lesson.ending===false")); g.evaluate("closeStage()")
    g.evaluate("ACT.free()"); esc(); check('closes free sending',hid()); g.evaluate("ACT.padtest()"); esc(); check('closes the paddle test',hid() and g.evaluate("!test"))
    g.evaluate("Object.assign(db.set,{call:'W9XYZ',state:'OR',name:'SAM',qsoCw:40,qsoWpm:40});qsoSetup={type:'pota',youRun:true};tab='qso';render();ACT.qstart()"); g.fill('#qtype','CQ POTA'); esc(); check('in a text box it only leaves the box',not hid() and g.evaluate("document.activeElement.id!=='qtype'&&!qso.ending"))
    g.fill('#qtype','CQ POTA DE W9XYZ K'); g.keyboard.press('Enter'); g.wait_for_timeout(200); g.evaluate("document.activeElement.blur()"); esc(); check('asks in a QSO',g.evaluate("qso.ending===true")); esc(); check('QSO goes on',g.evaluate("qso&&qso.ending===false")); esc(); g.keyboard.press('ArrowLeft'); g.keyboard.press('Enter'); check('and ends',hid())
    esc(); check('nothing happens on the main pages',hid() and g.evaluate("tab==='qso'"))
    # ---- new default settings, for new copies only
    import functools,http.server,threading      # over HTTP: with its made-up station, a page opened as a file can change storage on a reload
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='@APP@')); threading.Thread(target=h.serve_forever,daemon=True).start()
    def dev():
        q=b.new_context(service_workers='block').new_page(); q.on('pageerror',lambda e:errs.append(str(e))); q.goto(f'http://localhost:{h.server_port}/index.html'); return q
    GET="[db.set.cw,db.set.eff,db.set.tone,db.set.key,db.set.sendWpm,db.set.sendEff].join()"
    q=dev(); q.evaluate("localStorage['cwtrainer.v1']=JSON.stringify({set:{}})"); q.reload(); q.wait_for_function("!leaving"); check('a new copy starts with them',q.evaluate(GET)=='18,10,540,iambicA,18,10',q.evaluate(GET))
    q=dev(); q.evaluate("()=>{Object.assign(db.set,{cw:20,tone:600,sendWpm:15});save()}"); q.reload(); q.wait_for_function("!leaving"); check('a device in use keeps its own',q.evaluate(GET)=='20,10,600,iambicA,15,10',q.evaluate(GET))
    print('errors',errs); b.close()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
