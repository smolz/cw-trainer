from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    yt="qso&&/^Your turn|finished/.test(qso.status)"
    for n,(w,h) in {'iphone':(393,852),'small':(320,568),'legion':(1280,752),'ipad':(1376,1032)}.items():
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,color_scheme='dark',accept_downloads=True).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html')
        g.evaluate("Object.assign(db.set,{qsoCw:40,qsoWpm:40,cw:40,eff:40});tab='qso';render()"); g.evaluate("document.querySelector('[data-act=qtype][data-v=pile]').click();document.querySelector('[data-act=pilesize][data-v=\"4\"]').click();document.querySelector('[data-act=pilesize]').scrollIntoView({block:'center'})")
        g.screenshot(path=f'@TMP@/Q-{n}-home.png'); print(n,'home overflow',g.evaluate("document.documentElement.scrollWidth-innerWidth"))
        g.evaluate("document.querySelector('[data-act=qstart]').click()"); send=lambda t:(g.fill('#qtype',t),g.keyboard.press('Enter'),g.wait_for_timeout(150),g.wait_for_function(yt,timeout=30000))
        send('CQ TEST DE W9XYZ'); print('  callers',g.evaluate("qso.e.callers.length"),'| heard',g.evaluate("qso.air.at(-1).t.split(' ').length"),'| status',g.evaluate("qso.status"))
        if n=='iphone':
            g.evaluate("qso.e.callers.length"); g.click('[data-act=qagn]'); g.wait_for_timeout(200); print('  AGN: playing',g.evaluate("qso.sending"),'| air',g.evaluate("qso.air.map(x=>x.who).join()")); g.wait_for_function(yt,timeout=20000)
            print('  phase after AGN',g.evaluate("qso.e.phase"))
        g.evaluate("ACT.qshow()"); 
        c=g.evaluate("qso.e.p.call"); send(f'{c} 5NN OR'); st=g.evaluate("[qso.e.cur.rst,qso.e.cur.state]"); g.fill('[data-log=rst]',st[0]); g.fill('[data-log=state]','ZZ'); send('TU')
        print('  result:',g.inner_text('#stagein .logf + p'),'| boxes cleared',g.evaluate("[...document.querySelectorAll('[data-log]')].map(i=>i.value).join('')===''"),'| header',g.inner_text('#stagein .row.between b')); g.evaluate("stage.scrollTo(0,0)"); g.screenshot(path=f'@TMP@/Q-{n}-pile.png'); print('  overflow x',g.evaluate("stage.scrollWidth-stage.clientWidth"))
        k=0
        while not g.evaluate("qso.e.done") and k<(30 if n=='iphone' else 4): send(g.evaluate("qso.e.suggest()")) ; k+=1
        g.wait_for_timeout(200); print('  finished:',g.evaluate("qso.status"),'|',g.inner_text('[data-act=qstart] + span') if g.evaluate('qso.e.done') else 'stopped early'); g.screenshot(path=f'@TMP@/Q-{n}-end.png'); g.evaluate("closeStage()"); print('  log entries',g.evaluate("db.log.length"),'first',g.evaluate("JSON.stringify(db.log[0])"))
        if n!='iphone': continue
        # an ordinary QSO: save, and ADIF
        g.evaluate("qsoSetup={type:'pota',youRun:false};render()"); g.click('[data-act=qstart]'); g.wait_for_function(yt,timeout=30000)
        send('W9XYZ'); send('<BK> R UR 559 559 OR <BK>'); 
        for _ in range(3):
            if not g.evaluate("qso.closed"): send('73 E E')
        g.click('[data-act=qcheck]'); print('no call:',g.evaluate("qso.saved")); g.fill('[data-log=call]',g.evaluate("qso.e.p.call")); g.click('[data-act=qcheck]'); print('with call:',g.evaluate("qso.saved"),g.evaluate("JSON.stringify(db.log.at(-1))")); g.click('[data-act=qcheck]'); print('checked again, entries',g.evaluate("db.log.length")); g.evaluate("closeStage()")
        g.evaluate("document.querySelector('.plog').scrollIntoView()"); g.screenshot(path='@TMP@/Q-log.png')
        with g.expect_download() as d: g.click('[data-act=adif]')
        t=open(d.value.path()).read(); print('ADIF',d.value.suggested_filename,t.count('<EOR>'),'records |',t.split('\n')[3][:150])
        # match my speed, with a simulated paddle
        g.evaluate("Object.assign(db.set,{sendWpm:25,sendEff:12});render()"); g.check('[data-set=qsoMatch]'); print('match on, before keying:',g.evaluate("JSON.stringify(theirs())")); g.click('[data-act=qstart]'); g.wait_for_function(yt,timeout=30000)
        g.evaluate("""async()=>{const words=Core.tokenize('DE W9XYZ W9XYZ'),tm=Core.timing(25,14),ev=Core.schedule(words,tm).events,t0=performance.now();for(const e of ev){const w=t0+e.t*1000-performance.now();if(w>0)await new Promise(r=>setTimeout(r,w));qsoSink.element(e.d>tm.dit*2?'-':'.')}qso.buf='DE W9XYZ W9XYZ';over()}"""); print('keyed at 25/14, they now send at',g.evaluate("JSON.stringify(theirs())")); g.evaluate("ACT.qcw({v:'-1'})"); print('speed button: match',g.evaluate("db.set.qsoMatch"),g.evaluate("JSON.stringify(theirs())")); g.evaluate("closeStage()")
        # clear, and sync does not bring it back
        old=g.evaluate("JSON.stringify(toDoc())"); g.click('[data-act=logclear]'); g.click('[data-act=logclear]'); print('cleared',g.evaluate("db.log.length")); g.evaluate("d=>fromDoc(Core.mergeDoc(toDoc(),JSON.parse(d)))",old); print('after merging an old copy',g.evaluate("db.log.length"))
        # interrupting a pile
        g.evaluate("qsoSetup.type='pile';render();ACT.qstart()"); g.fill('#qtype','CQ W9XYZ'); g.keyboard.press('Enter'); g.wait_for_timeout(1100); print('sending',g.evaluate("!!Audio_.cur")); g.evaluate("paddle('L',true);paddle('L',false)"); g.wait_for_timeout(100); print('keying stops them',g.evaluate("!Audio_.cur&&!qso.sending")); g.evaluate("closeStage()")
    print('errors',errs); b.close()
