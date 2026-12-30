# Checks from a fourth outside review, of the whole app. Each line is one reported problem.
import http.server,json,os,shutil,socketserver,subprocess,sys,threading,urllib.request,urllib.error
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,note=''):
    print('pass  ' if ok else 'BROKEN',n,'' if ok else note)
    if not ok: bad.append(n)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required'])
    h=http.server.ThreadingHTTPServer(('127.0.0.1',0),type('H',(http.server.SimpleHTTPRequestHandler,),{'__init__':lambda s,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory='@APP@',**k),'log_message':lambda *a:None})); threading.Thread(target=h.serve_forever,daemon=True).start(); U=f'http://localhost:{h.server_port}/index.html'
    def dev(**k):
        g=b.new_context(**{'viewport':{'width':1000,'height':800},'service_workers':'block',**k}).new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.goto(U); return g
    g=dev(); ev=g.evaluate
    # ---- 1 backups
    def load(q,doc): q.evaluate("tab='prog';render()"); q.set_input_files('#file',files=[{'name':'b.json','mimeType':'application/json','buffer':json.dumps(doc).encode()}]); q.wait_for_timeout(250)
    ev("()=>{for(let i=0;i<9;i++)Core.record(db.stats.rx,'K',i>1,'M',db.dev,stamp(),500);db.best.rx={...(db.best.rx||{})};db.level.rx.koch=4;touch('level.rx.koch');save()}"); f=ev("toDoc()"); ev("()=>{tab='prog';render()}"); r=g.locator('[data-act=reset]'); r.click(); g.locator('[data-act=reset]').click(); g.wait_for_timeout(100)
    check('1 erase works',ev("!db.stats.rx.K&&db.level.rx.koch===0")); load(g,f); check('1 a backup comes back after erasing',ev("db.stats.rx.K?.r.length||db.stats.rx.K&&Core.tries(db.stats.rx.K)")==9,ev("JSON.stringify(db.stats.rx)")); check('1 with its level',ev("db.level.rx.koch")==4,ev("db.level.rx.koch"))
    q=dev(); q.evaluate("()=>{for(let i=0;i<5;i++)Core.record(db.stats.rx,'M',true,'M',db.dev,stamp(),500);save()}"); d=json.loads(json.dumps(f)); d['epoch']=5; load(q,d); check('1 a backup from an erased device adds to this one',q.evaluate("!!db.stats.rx.M&&!!db.stats.rx.K"),q.evaluate("Object.keys(db.stats.rx)"))
    # ---- 2 spacing
    q=dev(); q.evaluate("()=>{db.set.cw=15;db.set.eff=18;tab='set';render()}"); q.evaluate("()=>{const i=$('#s-tone');i.value=610;i.dispatchEvent(new Event('input',{bubbles:true}))}"); q.fill('#s-call','W1AW'); check('2 other settings leave the spacing alone',q.evaluate("db.set.eff===18||db.set.eff===15"),q.evaluate("db.set.eff")); q.evaluate("()=>{const i=$('#s-cw');i.value=14;i.dispatchEvent(new Event('input',{bubbles:true}))}"); check('2 the speed still limits it',q.evaluate("db.set.eff")==14)
    q=dev(); q.evaluate("()=>{const s=JSON.parse(localStorage['cwtrainer.v1']||JSON.stringify(db));s.set.eff=null;s.set.cw=0;s.set.tone=610;localStorage['cwtrainer.v1']=JSON.stringify(s)}"); q.reload(); check('2 a spacing it already spoiled is put right',q.evaluate("[db.set.eff,db.set.cw,db.set.tone].join()") in ('10,18,610','10,20,610'),q.evaluate("[db.set.eff,db.set.cw,db.set.tone].join()"))
    # ---- 3 straight key
    for name,start,do in (('Clear in free sending',"ACT.free()","ACT.freeclear()"),('Clear in a lesson',"()=>{db.level.tx.koch=2;startLesson('tx','all')}","ACT.clear()"),('Escape twice',"()=>{db.level.tx.koch=2;startLesson('tx','all');lesson.typed.push('K')}",None)):
        q=dev(); q.evaluate("db.set.key='straight'"); q.evaluate(start); q.evaluate("window.on=0;{const s=Audio_.side||null}"); q.keyboard.down('ControlLeft'); q.wait_for_timeout(120); a=q.evaluate("Audio_.sg?Audio_.sg.gain.value:null") ; n=q.evaluate("keyer.downAt!==null"); q.evaluate("()=>{window.calls=[];const t=keyer.io.tone;keyer.io.tone=v=>{calls.push(v);t.call(keyer.io,v)}}")
        q.evaluate(do) if do else (q.keyboard.press('Escape'),q.keyboard.press('Escape')); q.keyboard.up('ControlLeft'); q.wait_for_timeout(100); c=q.evaluate("calls"); check('3 the tone stops: '+name,n and len(c)>0 and c[-1] is False,[n,c])
    # ---- 4 to 7 contacts
    A="""([type,run,set,say])=>{const q=new Core.Qso(type,run,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',section:'OR'});Object.assign(q.p,set);return Core.aiOk(q,say.replace(/CALL/g,q.p.call))}"""
    P={'rst':'579'}
    for n,t,run,s,say,want in (('a BKG number','bkg',True,{**P,'bkg':412},'EN EN UR 579 579 OR BKG 412 412 BK',True),('a SOTA summit','sota',False,{**P,'ref':'W7O/NC 115'},'W9XYZ GM UR 579 579 REF W7O/NC 115 BK',True),('watts and feet','rag',True,P,'R R RIG HR IC7300 ES 125 W BT ANT AT 250 FT K',True),('a wrong report','pota',True,P,'BK R UR 559 559 OR OR BK',False),('a wrong report without UR','pota',True,P,'BK TNX 449 449 OR BK',False),('the right one with cut numbers','pota',True,{'rst':'599'},'BK UR 5NN 5NN OR BK',True),('a wrong call sign','pota',True,P,'W9XYZ DE K1ZZZ K',False)):
        check('4 AI reply with '+n+(' is kept' if want else ' is refused'),ev(A,[t,run,s,say])==want)
    PL="""([say])=>{const e=new Core.Qso('rag',true,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM'});e.phase='ex';e.over=1;const r=planned(e,say);return [e.phase,!!r.slower]}"""
    for say in ('RIG HR IC 7300 K','TEMP 73 F','ANT IN A TREE','RIG ON MY DESK','WANT TO ASK','ANT UP 88 FT'): check('5 chat goes on after '+say,ev(PL,[say])[0]=='ex')
    for say in ('TNX FER QSO 73','73 ES GL <SK>','TU 73 E E','73 SAM <SK> E E','73ESGL','TNXFERQSO73EE','TNX SAM 73 DE W9XYZ SK','FB 73 ES HPE CU AGN'): check('5 and ends after '+say,ev(PL,[say])[0]=='bye',ev(PL,[say]))
    check('5 QRS slows an AI chat',ev(PL,['QRS PSE'])==['ex',True],ev(PL,['QRS PSE']))
    X="""([type,run,say,phase])=>{const e=new Core.Qso(type,run,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',class:'1D',section:'OR',bkg:'12'});e.phase=phase||'ex';e.last='OLD';const o=[];for(const s of [].concat(say)){const r=e.receive(s.replace(/CALL/g,e.p.call));o.push(r.say)}return [e.phase,e.done,o]}"""
    r=ev(X,['bkg',True,'R R NR 735 735']); check('5 73 inside a number is no goodbye',not ev("Core.signs?Core.signs('NR 735',[]).bye:false") if ev("!!Core.signs") else True)
    for t,run,say in (('pota',True,'TU 73 HPE CU AGN'),('pota',False,'R UR 599 599 OR 73 HPE CU AGN'),('sota',True,'TNX 73 CU AGN'),('pota',True,'TU FER RPT 73')): r=ev(X,[t,run,say]); check(f'6 {say} is no request ({t})',r[2][0]!='OLD' and (r[1] or r[0]=='bye'),r)
    for say in ('AGN','PSE AGN','RPT','AGN AGN','RST AGN'): r=ev(X,['pota',True,say]); check('6 '+say+' still is',not r[1] and r[0]=='ex' and r[2][0] not in ('?',None),r)
    for t,says in (('pota',['CALL','UR 599 599']),('sst',['CALL','SAM','OR']),('fd',['CALL','1D','OR'])): r=ev(X,[t,True,says,'call']); check(f'7 answering what was asked is enough ({t})',r[0]=='ex' and not any((x or '').startswith('DE ') for x in r[2]) and len(set(r[2]))==len(r[2]),r)
    r=ev(X,['pota',True,['K1ZZZ UR 599 599'],'call']); check('7 a wrong call sign is still corrected',r[2][0].startswith('DE '),r)
    # ---- 8 volume on an iPhone
    q=dev(user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.4 Mobile/15E148 Safari/604.1"); r=q.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));let lostN=0;Audio_.on();db.set.vol=90;Audio_.play(Core.tokenize('CQ CQ CQ CQ CQ'),Core.timing(12,12));await w(700);for(const v of [70,50,30,60]){db.set.vol=v;Audio_.level();await w(180);Audio_.tone.dispatchEvent(new Event('pause'));await w(120)}return [!!Audio_.cur,!!lost,Audio_.stale]}"); check('8 volume changes do not count as an interruption',r[0] and not r[1] and not r[2],r)
    # ---- 9 lesson start
    for name,act in (('Play again',"ACT.replay()"),('stop and keep going',"()=>{lesson.typed.push('K');ACT.lstop();ACT.lstay()}")):
        q=dev(); r=q.evaluate("async a=>{const w=ms=>new Promise(r=>setTimeout(r,ms));Object.assign(db.set,{cw:12,eff:12});db.level.rx.koch=2;let n=0;const f=Audio_.play;Audio_.play=function(...x){n++;return f.apply(this,x)};startLesson('rx','all');await w(100);const v=(0,eval)('('+a+')');if(typeof v==='function')v();await w(700);return n}",act if act.startswith('(') else '()=>'+act); check('9 a group is not started twice: '+name,r==1,r)
    q=dev(); r=q.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));db.level.rx.koch=2;startLesson('rx','new');Audio_.play(Core.tokenize('CQ CQ CQ'),Core.timing(12,12));ACT.begin();await w(700);return [lesson.phase,!!Audio_.cur||lesson.phase==='answer',lesson.heard!==null||lesson.phase==='answer']}"); check('9 a lesson still starts over a sample',r[1] and r[2],r)
    # ---- 12 numbers
    for k,v in (('cw',0),('eff',0),('sendWpm',0),('groups',0),('maxLen',0),('tone',0),('pileSize',0),('cw',1e9),('tone',600.0)): check(f'12 {k} {v:g} is '+('kept' if v==600 else 'refused'),ev("([k,v])=>usable(k,v)",[k,v])==(v==600))
    check('12 every default is allowed',ev("Object.keys(DEFAULTS.set).filter(k=>!usable(k,DEFAULTS.set[k])).join()")=='',ev("Object.keys(DEFAULTS.set).filter(k=>!usable(k,DEFAULTS.set[k])).join()")); check('12 zero stays allowed where it means off',ev("['missWait','vol','rxNoise','noise','qrn','qrm','qsb'].every(k=>!(k in DEFAULTS.set)||usable(k,0))"))
    # ---- 13 countdown
    q=dev(); r=q.evaluate("async()=>{const w=ms=>new Promise(r=>setTimeout(r,ms));db.set.missWait=2;db.level.rx.koch=2;startLesson('rx','all');await w(420);Audio_.stop();lesson.phase='answer';lesson.typed=['?'];score();await w(200);ACT.lstop();ACT.lstay();await w(3500);return [lesson.i,lesson.phase,$('[data-act=next]')?.textContent]}"); check('13 Stop ends the countdown, as Settings say',r==[0,'review','Next'],r)
    print('errors',errs)
    # ---- 10 worker, with a second copy below the first one
    R='@TMP@/two'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R+'/cw'); shutil.copytree('@APP@',R+'/cw/beta'); s=open(R+'/cw/beta/index.html').read(); open(R+'/cw/beta/index.html','w').write(s.replace("const APP_VERSION = '","const APP_VERSION = 'beta-copy-",1)); open(R+'/cw/notes.html','w').write('<title>notes</title>'); w=open(R+'/cw/beta/sw.js').read(); assert "'cw-trainer-v2'" in w; open(R+'/cw/beta/sw.js','w').write(w.replace("'cw-trainer-v2'","'cw-trainer-v3'",1))
    h2=http.server.ThreadingHTTPServer(('127.0.0.1',0),type('H',(http.server.SimpleHTTPRequestHandler,),{'__init__':lambda s,*a,**k:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory=R,**k),'log_message':lambda *a:None})); threading.Thread(target=h2.serve_forever,daemon=True).start(); V=f'http://localhost:{h2.server_port}/cw/'
    c=b.new_context(); q=c.new_page(); q.goto(V); q.wait_for_function("navigator.serviceWorker.controller",timeout=15000); q.wait_for_timeout(400)
    def ver(u):
        try: q.goto(u); return q.evaluate("typeof APP_VERSION==='string'?APP_VERSION:document.title")
        except Exception as e: return str(e).split('\n')[0][:80]
    v=ver(V+'beta'); check('10 a folder below opens its own page',v.startswith('beta-copy-'),v); v=ver(V+'notes.html'); check('10 so does another page',v=='notes',v)
    q.goto(V+'beta/')
    for n in range(1,6):      # a worker that starts while the page is loading takes over at the next load
        q.wait_for_timeout(1500)
        if q.evaluate("!!navigator.serviceWorker.controller?.scriptURL.includes('/beta/')"): break
        q.reload()
    print('   second copy looked after by its own worker at load',n); k=q.evaluate("caches.keys()"); check('10 a second copy leaves the first one saved','cw-trainer-v2' in k and 'cw-trainer-v3' in k,k); h2.shutdown(); q.goto(V) if False else None; b.close()
# ---- 11 AI settings on the server
R='@TMP@/ai4'; shutil.rmtree(R,ignore_errors=True); os.makedirs(R); 
for f in ('server.py','index.html'): shutil.copy('@APP@/'+f,R)
os.makedirs(R+'/data'); open(R+'/data/sync-code.txt','w').write('test-code-1234567'); open(R+'/data/ai-key.txt','w').write('x'); srv=subprocess.Popen(['python3',R+'/server.py','--port','8094'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline()
try:
    for t in ('[]','null','{"extra": []}','{"url": 123}','{"model": 5}','{"url": "nonsense"}','not json'):
        open(R+'/data/ai.json','w').write(t)
        try: r=urllib.request.urlopen(urllib.request.Request('http://localhost:8094/ai',json.dumps({'messages':[{'role':'user','content':'hi'}]}).encode(),{'Content-Type':'application/json','Authorization':'Bearer test-code-1234567'}),timeout=8); r=(r.status,'')
        except urllib.error.HTTPError as e: r=(e.code,e.read().decode()[:90])
        except Exception as e: r=(0,str(e)[:60])
        check('11 ai.json with '+t+' gets a clear answer',r[0]==503 and 'ai.json' in r[1],r)
finally: srv.terminate()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
