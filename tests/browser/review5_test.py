# Checks from a fifth outside review, of 1.2.0. Each line is one reported problem.
import http.server,json,os,shutil,subprocess,sys,threading,urllib.request,urllib.error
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
    X="""([type,run,says,phase])=>{const e=new Core.Qso(type,run,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',class:'1D',section:'OR',bkg:'12'});e.phase=phase||'ex';e.last='OLD';const o=[];for(const s of says)o.push(e.receive(s.replace(/CALL/g,e.p.call)).say);return [e.phase,e.done,o]}"""
    r=ev(X,['bkg',True,['TU 73 W9XYZ','EN EN']]); check('1 EN EN answers PROPER R?',r==['ex',True,['PROPER R?','73 E E']],r); r=ev(X,['pota',True,['EN EN']]); check('1 but only in the Brass Knuckle Gang',not r[1],r)
    for run,say in ((True,'TNX RPT 73'),(True,'TU RPT 73'),(True,'TNX UR RPT 73'),(True,'FB RPT 73'),(True,'TNX FER GUD RPT 73'),(True,'TNX FER NICE RPT 73'),(False,'R UR 599 599 OR TNX RPT'),(True,'TU FER RPT 73')): r=ev(X,['pota',run,[say]]); check('2 thanks: '+say,r[2][0]!='OLD' and (r[1] or r[0]=='bye'),r)
    for say in ('RPT','PSE RPT','RPT PSE','RPT RST','RST RPT?','TU PSE RPT','UR RST RPT','AGN','RPT RPT'): r=ev(X,['pota',True,[say]]); check('2 a request: '+say,not r[1] and r[0]=='ex' and r[2][0] not in ('?',None),r)
    # ---- 3 every row of buttons, on phones, at every text size
    for w in (320,360,375,390,412,430):
        for size in (100,115,130):
            q=dev(viewport={'width':w,'height':800}) if size==100 else q; q.evaluate("z=>{db.set.textSize=z;applyLook()}",size); out=[]
            for tab in ('rx','tx','qso','prog','set'):
                q.evaluate("t=>{tab=t;render();document.querySelectorAll('#view details').forEach(d=>d.open=true)}",tab); out+=q.evaluate("t=>[...document.querySelectorAll('#view .seg')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).map(e=>t+': '+e.getAttribute('aria-label')+' '+e.scrollWidth+'>'+e.clientWidth)",tab)
                if q.evaluate("document.documentElement.scrollWidth>innerWidth"): out.append(tab+' page too wide')
            check(f'3 no button is cut off at {w}, text {size}%',not out,out)
    for w in (320,375,430):
        for size in (100,130):
            out=[]
            for name,go in (('receive lesson',"startLesson('rx','all')"),('send lesson',"startLesson('tx','all')"),('contact',"qsoSetup={type:'pota',youRun:true};tab='qso';render();ACT.qstart()")):
                q=dev(viewport={'width':w,'height':800}); q.evaluate("([z,go])=>{Object.assign(db.set,{textSize:z,call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',section:'OR'});applyLook();db.level.rx.koch=db.level.tx.koch=2;eval(go);document.querySelectorAll('details').forEach(d=>d.open=true)}",[size,go]); q.wait_for_timeout(300)
                out+=q.evaluate("n=>[...document.querySelectorAll('.seg')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+1).map(e=>n+': '+e.getAttribute('aria-label')).concat(document.documentElement.scrollWidth>innerWidth?[n+' page too wide']:[])",name); q.context.close()
            check(f'3 nor in lessons and contacts at {w}, text {size}%',not out,out)
    # ---- 4 leaving the app between groups
    HIDE="h=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>h});document.dispatchEvent(new Event('visibilitychange'))}"
    IP={'user_agent':"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.4 Mobile/15E148 Safari/604.1"}
    COUNT="()=>{window.plays=0;const f=Audio_.play;Audio_.play=function(...a){plays++;if(document.hidden)window.unseen=(window.unseen||0)+1;return f.apply(this,a)}}"
    for name,k in (('computer',{}),('iPhone',IP)):
        for when in ('after an answer','before the group starts','at the first group'):
            q=dev(**k); q.evaluate("Object.assign(db.set,{cw:20,eff:20,rxOne:true})"); q.evaluate(COUNT); q.evaluate("()=>{db.level.rx.koch=2;startLesson('rx','all')}")
            if when!='at the first group':
                q.wait_for_function("lesson.phase==='answer'",timeout=9000); q.evaluate("type(lesson.groups[lesson.i][0])")
                if when=='before the group starts': q.wait_for_function("lesson.phase==='playing'",timeout=9000)
            n=q.evaluate("plays"); q.evaluate(HIDE,True); q.wait_for_timeout(2500); u=q.evaluate("[window.unseen||0,lesson.phase]"); q.evaluate(HIDE,False); q.wait_for_timeout(200)
            if q.evaluate("!!lost"): q.mouse.click(500,300)
            q.wait_for_timeout(2600); r=q.evaluate("[plays,lesson.phase]"); check(f'4 {name}, left {when}: the group is heard on return',u[0]==0 and u[1]!='answer' and r==[n+1,'answer'],[n,u,r])
    q=dev(**IP); q.evaluate("Object.assign(db.set,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',section:'OR',qsoCw:30,qsoWpm:30})"); q.evaluate(COUNT); q.evaluate("()=>{qsoSetup={type:'pota',youRun:true};tab='qso';render();ACT.qstart();qso.buf='CQ POTA DE W9XYZ K';over()}"); q.evaluate(HIDE,True); q.wait_for_timeout(2200); u=q.evaluate("[window.unseen||0,qso.air.length]"); q.evaluate(HIDE,False); q.wait_for_timeout(200); q.mouse.click(500,300); q.wait_for_timeout(3500); r=q.evaluate("[plays,qso.air.at(-1).who]"); check('4 a reply in a contact waits too',u==[0,1] and r==[1,'them'],[u,r])
    # ---- 6 and 7 backups
    def load(q,doc): q.evaluate("tab='prog';render()"); q.set_input_files('#file',files=[{'name':'b.json','mimeType':'application/json','buffer':json.dumps(doc).encode()}]); q.wait_for_timeout(250); return q.inner_text('#view')
    q=dev(); q.evaluate("()=>{const t=Date.now()-9e5;db.log=[1,2,3].map(i=>({id:'c'+i,t:t+i*1e3,e:t+i*1e3+500,k:'pota',c:'W'+i+'AB',f:{},n:1,of:1}));save()}"); f=q.evaluate("toDoc()"); q.evaluate("()=>{ACT.logclear();ACT.logclear()}"); a=q.evaluate("db.log.length"); load(q,f); check('6 a backup brings a cleared log back',a==0 and q.evaluate("db.log.length")==3,[a,q.evaluate("db.log.length")]); q.evaluate("fromDoc(JSON.parse(JSON.stringify(toDoc())))"); check('6 and it stays after a sync',q.evaluate("db.log.length")==3); q.evaluate("()=>{ACT.logclear();ACT.logclear()}"); check('6 clearing again works',q.evaluate("db.log.length")==0)
    base={'epoch':0,'stats':{'rx':{'M':{'r':[[2,1]],'c':{'x':[1,1]},'x':{}}},'tx':{}},'best':{'rx':{},'tx':{}},'latest':{}}
    for name,ch,took in (('a broken setting',{'latest':{'set.eff':None,'set.cw':[21,9999999999999]}},True),('best as text',{'best':{'rx':'oops','tx':{}}},False),('results as text',{'stats':{'rx':'x','tx':{}}},False),('a broken character',{'stats':{'rx':{'M':5,'K':{'r':'no','c':{},'x':{}},'R':{'r':[[1,1]],'c':{'d':5},'x':{}},'S':{'r':[[1,1]],'c':{'d':[1,1]},'x':{'d':None}}},'tx':{}}},None),('a broken contact',{'log':[5,None,{'id':'a'},{'id':'b','t':'x'}]},None)):
        q=dev(); before=q.evaluate("JSON.stringify([db.stats,db.best,db.log,db.epoch])"); t=load(q,{**base,**ch}); now=q.evaluate("JSON.stringify([db.stats,db.best,db.log,db.epoch])"); said='Nothing was changed' in t; same=before==now
        ok=q.evaluate("()=>{for(const t of ['rx','tx','qso','prog','set']){tab=t;render()}return Object.values(db.best).every(x=>typeof x==='object'&&x)&&!JSON.stringify(db.best).includes('null')}"); check(f'7 {name}: the message is true',said==same and ok and (took is None or took==(not said)),[said,same,ok])
    q=dev(); load(q,{**base,'latest':{'set.eff':None,'set.cw':[21,9999999999999]}}); check('7 the good parts of such a file are used',q.evaluate("db.set.cw===21&&!!db.stats.rx.M"))
    # ---- 8 numbers
    for k,v in (('pileSize',8),('qsoCw',500),('qsoWpm',500),('vol',500),('noise',1e4),('qrn',1e4),('missWait',1e6)): check(f'8 {k} {v:g} is refused',not ev("([k,v])=>usable(k,v)",[k,v]))
    check('8 real choices are allowed',ev("[2,3,4,6].every(v=>usable('pileSize',v))&&[0,5,40].every(v=>usable('qsoCw',v)&&usable('qsoWpm',v))&&Object.keys(DEFAULTS.set).every(k=>usable(k,DEFAULTS.set[k]))"))
    # ---- 9 the end of a chat
    PL="""([say])=>{const e=new Core.Qso('rag',true,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM'});e.phase='ex';e.over=1;planned(e,say.replace(/CALL/g,e.p.call));return e.phase}"""
    for say in ('TNX FER QSO <SK> K','TNX FER QSO <SK> DE W9XYZ K','TNX FER QSO <SK> CALL DE W9XYZ K','TNX SAM <SK> CALL DE W9XYZ','CUL E E'): check('9 ends: '+say,ev(PL,[say])=='bye')
    for say in ('WX IS 73 DEGREES','I AM 73 YRS OLD','AM 73 YEARS OLD K','TEMP 73 DEG F','ANT 73 FT','ASK ME K'): check('9 goes on: '+say,ev(PL,[say])=='ex')
    print('errors',errs); b.close()
# ---- 5 AI settings, and a provider that breaks off
import socketserver
class Cut(socketserver.StreamRequestHandler):
    def handle(s):
        n=0
        while True:
            l=s.rfile.readline()
            if l.lower().startswith(b'content-length'): n=int(l.split(b':')[1])
            if l in (b'\r\n',b''): break
        s.rfile.read(n); s.wfile.write(b'junk that is not http\r\n\r\n' if s.server.junk else b'HTTP/1.1 200 OK\r\nContent-Length: 5000\r\n\r\n{"cho')
cut=socketserver.ThreadingTCPServer(('127.0.0.1',0),Cut); cut.junk=False; threading.Thread(target=cut.serve_forever,daemon=True).start(); C=f'http://127.0.0.1:{cut.server_address[1]}/v1'
R='@TMP@/ai5'; shutil.rmtree(R,ignore_errors=True); os.makedirs(R+'/data')
for f in ('server.py','index.html'): shutil.copy('@APP@/'+f,R)
open(R+'/data/sync-code.txt','w').write('test-code-1234567'); open(R+'/data/ai-key.txt','w').write('x'); srv=subprocess.Popen(['python3',R+'/server.py','--port','8093'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline()
try:
    for t,want,junk in (({'url':C+' ','model':'m'},(502,504),False),({'url':C+'\n','model':'m'},(502,504),True),({'url':'http://exa mple.com/v1','model':'m'},(503,),False),({'url':C,'model':''},(503,),False),({'url':['http://x']},(503,),False)):
        cut.junk=junk; open(R+'/data/ai.json','w').write(json.dumps(t))
        try: r=urllib.request.urlopen(urllib.request.Request('http://localhost:8093/ai',json.dumps({'messages':[{'role':'user','content':'hi'}]}).encode(),{'Content-Type':'application/json','Authorization':'Bearer test-code-1234567'}),timeout=12); r=(r.status,'')
        except urllib.error.HTTPError as e: r=(e.code,e.read().decode()[:110])
        except Exception as e: r=(0,str(e)[:60])
        check('5 '+json.dumps(t).replace(C,'(address)')[:44]+(' answered with junk' if junk else '')+' gets a clear answer',r[0] in want and 'error' in r[1],r)
finally: srv.terminate()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
