# 1.4 step 3: partners off your pitch, CWT and park to park, and what was sent in the practice log
import json
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,x=''): print('pass  ' if ok else 'BROKEN',n,'' if ok else x); ok or bad.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def dev(w=1100,h=830,js="",**k): g=b.new_context(viewport={'width':w,'height':h},**k).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto('file://@APP@/index.html'); g.evaluate("()=>{Object.assign(db.set,{vol:0,call:'W9XYZ',name:'SAM',state:'OR',qsoCw:40,qsoWpm:40,cw:40,eff:40});"+js+";tab='qso';render();window.tones=[];const old=Audio_.play;Audio_.play=function(w,t,o){tones.push(o?.tone);return old.call(this,w,t,o)}}"); return g
    txt=lambda g,s='#stage':g.inner_text(s)
    def work(g,t,run):      # a whole contact from the hints
        g.evaluate("([t,r])=>{qsoSetup={type:t,youRun:r};tones.length=0;ACT.qstart()}",[t,run])
        for _ in range(9):
            g.wait_for_function("qso.closed||(!qso.busy&&!Audio_.cur&&/^(Your turn|Call CQ|No )/.test(qso.status))",timeout=90000)
            if g.evaluate("!!qso.closed"): return
            g.evaluate("()=>{qso.buf=qso.e.suggest(qso.air.filter(x=>x.who==='them').pop()?.t);over()}"); g.wait_for_timeout(50)
    fill=lambda g,wrong='':g.evaluate("w=>{for(const f of qso.e.fields){const i=document.querySelector(`[data-log=${f}]`);i.value=f===w?'ZZ':String(qso.e.p[f]).replace('US ','US-').toLowerCase()}ACT.qcheck()}",wrong)
    # ---- off your pitch
    g=dev(); work(g,'pota',False); t=g.evaluate("[S().tone,qso.off,tones]"); check('one pitch for the whole contact, 20 to 60 Hz off',20<=abs(t[1])<=60 and len(t[2])>2 and set(t[2])=={t[0]+t[1]},t); g.evaluate("()=>{tones.length=0;qso.e.done=false;ACT.qagn()}"); check('AGN too',g.evaluate("tones")==[t[0]+t[1]],g.evaluate("tones"))
    o=g.evaluate("()=>{const a=[];for(let i=0;i<200;i++){ACT.qstart();a.push(qso.off)}return a}"); check('above and below',min(o)>=-60 and max(o)<=60 and min(map(abs,o))>=20 and 60<sum(x>0 for x in o)<140,[min(o),max(o)])
    g.evaluate("()=>{closeStage();bandOpen=true;render()}"); check('on to begin with, and it is explained',g.is_checked('#s-qsoOffset') and '20 to 60 Hz' in txt(g,'.bandp')); g.uncheck('#s-qsoOffset'); check('off is saved and shared',g.evaluate("S().qsoOffset===false&&!!db.ts['set.qsoOffset']")); work(g,'pota',True); check('off: your own pitch',set(g.evaluate("tones"))=={g.evaluate("S().tone")},g.evaluate("tones")); g.evaluate("()=>{db.set.qsoOffset=true;qsoSetup={type:'pile',youRun:true};ACT.qstart()}"); check('a pileup has its own pitches',g.evaluate("qso.off")==0)
    # ---- the two new kinds
    for t,name,fs in (('cwt','CWT',['call','name','cwt']),('p2p','POTA park to park',['call','rst','park','state'])):
        for run in (False,True):
            g=dev(js="db.set.park='US-0777';db.set.cwtNum='1092'"); work(g,t,run); sent=g.evaluate("qso.air.filter(x=>x.who==='me').map(x=>x.t).join(' ')"); check(f'{name}, {"you run" if run else "you answer"}: a whole contact with your details',('SAM 1092' if t=='cwt' else 'US 0777 OR') in sent and not g.evaluate("qso.air.some(x=>x.who==='them'&&/\\?/.test(x.t))"),sent)
            check('  the right boxes',g.evaluate("[...document.querySelectorAll('[data-log]')].map(x=>x.dataset.log)")==fs); fill(g); check('  all right',all(x['ok'] for x in g.evaluate("qso.result")) and 'Saved in your practice log' in txt(g),g.evaluate("qso.result")); check('  named at the top',txt(g).startswith(name+':'),txt(g)[:40])
    g.evaluate("()=>{closeStage();db.set.park='';db.set.cwtNum='';qsoSetup={type:'p2p',youRun:false};tab='qso';render()}"); check('no park: it says what the hints use','US 0001' in txt(g,'#view')); g.evaluate("()=>{qsoSetup.type='cwt';render()}"); check('no number: your state','you send your state' in txt(g,'#view')); g.evaluate("()=>{qsoSetup.type='pota';render()}"); check('others: no such line','hints use' not in txt(g,'#view') and 'send your state' not in txt(g,'#view'))
    # ---- the log
    g=dev(); work(g,'pota',False); fill(g,'state'); e=g.evaluate("db.log[0]"); st=g.evaluate("qso.e.p.state"); air=g.evaluate("qso.air"); check('saved with what was sent',len(e['air'])==len(air) and e['air'][0][0]==0 and e['tr']['state']==st and e['n']==2,e); g.evaluate("()=>{closeStage();render()}")
    d=g.locator('.plog details'); check('closed to begin with',d.count()==1 and not g.is_visible('.talk')); d.locator('summary').click(); t=txt(g,'.talk'); check('each answer, and the right one',f'State: ZZ (was {st})' in t and f'Call: {e["c"]} ✓' in t and t.count('✓')==2,t); check('and the whole contact',t.count('Them')==sum(x['who']=='them' for x in air) and t.count('You')==sum(x['who']=='me' for x in air) and 'CQ POTA DE' in t,t)
    g.wait_for_timeout(60); g.evaluate("render()"); check('a sync does not close it',g.is_visible('.talk')); d.locator('summary').click(); g.wait_for_timeout(60); g.evaluate("render()"); check('closed stays closed',not g.is_visible('.talk'))
    g.evaluate("()=>{const e=db.log[0];db.log=[];for(let i=0;i<70;i++)db.log.push({...e,id:'x'+i,t:e.t-1e6*(70-i),e:e.t});db.log.push({id:'old',t:e.t-9e9,e:e.t,k:'pota',c:'K1OLD',f:{},n:3,of:3});db.log=Core.mergeLog(db.log);save();render()}"); check('10 rows at first',g.locator('.plog>*').count()==10); g.click('[data-act=logmore]'); check('then 50',g.locator('.plog>details').count()==50 and 'The last 50 of 71' in txt(g,'#view'),g.locator('.plog>details').count()); g.click('[data-act=logmore]'); check('and back',g.locator('.plog>*').count()==10)
    check('a row from an older version has nothing to open',g.evaluate("()=>{db.log=[{id:'old',t:1e12,e:1e12,k:'pota',c:'K1OLD',f:{},n:3,of:3}];render();return document.querySelectorAll('.plog>div').length+','+document.querySelectorAll('.plog details').length}")=='1,0')
    check('nothing in it runs as code',g.evaluate("()=>{db.log=[{id:'<img src=x onerror=window.pwn=1>',t:1e12,e:1e12,k:'pota',c:'<b>x',f:{rst:'<img src=x onerror=window.pwn=1>'},n:3,of:3,tr:{call:'<i>',rst:'<i>'},air:[[0,'<BK> <img src=x onerror=window.pwn=1>']]}];render();return document.querySelectorAll('.plog img,.plog i').length}")==0 and not g.evaluate("window.pwn"))
    r=g.evaluate("()=>{const d=JSON.parse(JSON.stringify(toDoc()));d.log=[{id:'a',t:1,e:1,air:'bad'},{id:'b',t:2,e:2,tr:{call:{}}},{id:'c',t:3,e:3,air:[[1,'CQ']]}];return [goodDoc(d),d.log.map(e=>!!e.air||!!e.tr)]}"); check('damaged parts are dropped, the contact is kept',r==[True,[False,False,True]],r)
    g=dev(js="db.set.pileSize=2"); g.evaluate("()=>{qsoSetup={type:'pile',youRun:true};ACT.qstart();qso.slow=0}")
    for _ in range(12):
        g.wait_for_function("qso.closed||(!qso.busy&&!Audio_.cur&&!/reply|sending/i.test(qso.status))",timeout=30000)
        if g.evaluate("(db.log||[]).length")>=2: break
        g.evaluate("()=>{qso.buf=qso.e.suggest();over()}"); g.wait_for_timeout(50)
    L=g.evaluate("db.log"); check('pileup: each station has its own part',len(L)==2 and 'CQ TEST' in L[0]['air'][0][1] and not any('CQ TEST' in x[1] for x in L[1]['air']) and L[1]['tr']['call']==L[1]['c'],L)
    # a ragchew, and the score from the first check
    g=dev(); work(g,'rag',False); fill(g,'name'); g.evaluate("()=>{db.log[0].f.name=qso.e.p.name;closeStage();render();document.querySelector('.plog summary').click()}"); g.wait_for_timeout(50); t=txt(g,'.talk'); check('QTH is right without the state, and no extra answer shows',t.count('✓')==4 and 'State' not in t and 'from your first check' in t,t); g.screenshot(path='@TMP@/v14c-log.png',full_page=True)
    # ---- phones
    g=dev(375,667,has_touch=True,is_mobile=True); work(g,'p2p',False); fill(g); g.screenshot(path='@TMP@/v14c-p2p.png'); g.evaluate("()=>{closeStage();render();document.querySelector('.plog summary').click()}"); g.wait_for_timeout(50); check('phone: everything fits',g.evaluate("document.documentElement.scrollWidth<=innerWidth")); g.evaluate("scrollTo(0,0)"); g.screenshot(path='@TMP@/v14c-home.png',full_page=True)
    check('no page had an error',not errs,errs); print(len(bad),'broken:',bad); b.close()
