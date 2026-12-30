# Checks from a sixth outside review, of 1.2.1. Each line is one reported problem.
import http.server,json,sys,threading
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
        g=b.new_context(**{'viewport':{'width':1000,'height':800},'service_workers':'block',**k}).new_page(); g.on('pageerror',lambda e:errs.append((e.stack or str(e))[:300])); g.goto(U); return g
    HIDE="h=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>h});document.dispatchEvent(new Event('visibilitychange'))}"
    IP={'user_agent':"Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.4 Mobile/15E148 Safari/604.1"}
    ME="Object.assign(db.set,{call:'W9XYZ',state:'OR',name:'SAM',qth:'SALEM',section:'OR',class:'1D',qsoCw:40,qsoWpm:40})"
    # ---- 1 Space at the start of a later word
    def word():
        g=dev(); g.evaluate("()=>{db.level.rx.koch=21;Object.assign(db.set,{cw:40,eff:40});startLesson('rx','all');const L=lesson;L.items=['UR 5NN OR'];L.parts=[[['U','R'],['5','N','N'],['O','R']]];L.groups=[['U','R','5','N','N','O','R']];Audio_.stop();L.phase='answer';L.typed=[];L.i=0;drawLesson()}"); g.keyboard.type('UR'); return g
    T="lesson.typed.join('')"
    g=word(); g.keyboard.type(' 5NN OR'); check('1 one Space between words is only a space',g.evaluate("lesson.marks[0]")is True,g.evaluate(T))
    g=word(); g.keyboard.press('Space'); a=g.evaluate(T); g.keyboard.press('Space'); check('1 a second Space there is a missed character',[a,g.evaluate(T)]==['UR','UR_'],[a,g.evaluate(T)]); g.keyboard.type('NN'); c=g.evaluate(T); g.keyboard.type(' OR'); check('1 and the rest can be typed',c=='UR_NN' and g.evaluate("lesson.res.res.filter(x=>!x.ok).length")==1,c)
    g=word(); g.click('[data-act=type][data-v="_"]'); check('1 the Missed one button always counts',g.evaluate(T)=='UR_',g.evaluate(T))
    g=word(); g.keyboard.down('Space'); g.keyboard.down('Space'); g.keyboard.down('Space'); g.keyboard.up('Space'); check('1 holding Space down is one Space',g.evaluate(T)=='UR',g.evaluate(T))
    g=word(); g.keyboard.type('5'); g.keyboard.press('Space'); check('1 Space inside a word still means missed',g.evaluate(T)=='UR5_',g.evaluate(T))
    # ---- 2 QSO timers. Each page is set up first, then all are waited for together
    def turn(phase='ex',**k):
        g=dev(**k); g.evaluate(ME); g.evaluate("ph=>{qsoSetup={type:'pota',youRun:true};tab='qso';render();ACT.qstart();window.sent=[];const f=Audio_.play;Audio_.play=function(...a){sent.push(document.hidden?'hidden':qso?.ending?'dialog':'here');return f.apply(this,a)};qso.air.push({who:'me',t:'CQ'},{who:'them',t:'K7ABC'});qso.lastSay='K7ABC';qso.e.phase=ph;qso.e.last='K7ABC';yourTurn()}",phase); return g
    G={}
    for n,ph in (('your turn','ex'),('the closing','bye')):
        for how in ('another tab','End tapped'):
            g=turn(ph); g.evaluate(HIDE,True) if how=='another tab' else g.click('[data-act=qend]'); G[n,how]=g
    ok=turn('ex'); G['here']=ok
    part={}
    for how in ('another tab','End tapped'):
        g=turn('ex'); g.evaluate("()=>{qso.buf='R R UR';armOver()}"); g.evaluate(HIDE,True) if how=='another tab' else g.click('[data-act=qend]'); part[how]=g
    ok.wait_for_timeout(17500)
    check('2 (while you are here, they do nudge after 15 seconds)',ok.evaluate("sent.length")==1,ok.evaluate("sent"))
    for (n,how),g in ((k,v) for k,v in G.items() if k!='here'): r=g.evaluate("[sent,qso.nudges,qso.e.done]"); check(f'2 {how} during {n}: nothing is sent',r==[[],0,False],r)
    for how,g in part.items(): r=g.evaluate("[qso.buf,qso.air.length]"); check(f'2 {how}: your half-sent text is not sent',r==['R R UR',2],r)
    for how,g in part.items():
        g.evaluate(HIDE,False) if how=='another tab' else g.click('[data-act=qstay]'); g.wait_for_timeout(2000); a=g.evaluate("qso.air.length"); g.wait_for_timeout(3500); check(f'2 {how}: it goes once you are back, after the usual pause',a==2 and g.evaluate("qso.air.length")>2,[a,g.evaluate("qso.air.length")])
    g=G['your turn','another tab']; g.evaluate(HIDE,False); g.wait_for_timeout(5000); a=g.evaluate("sent.length"); g.wait_for_timeout(12500); check('2 the 15 seconds start again when you are back',a==0 and g.evaluate("sent.length")==1,[a,g.evaluate("sent")])
    g=turn('ex'); g.evaluate("db.set.qsoCw=db.set.qsoWpm=15"); g.evaluate("()=>{partnerSends('UR 599 599 OR OR BK')}"); g.wait_for_timeout(700); g.click('[data-act=qend]'); check('2 the page says it is paused',g.inner_text('#qstat')=='Paused'); a=g.evaluate("[!!Audio_.cur,sent.length]"); g.wait_for_timeout(500); g.click('[data-act=qstay]'); g.wait_for_timeout(400); r=g.evaluate("[!!Audio_.cur,sent.length,qso.air.length,qso.status]"); check('2 End stops their sending, and Keep going plays it again',a==[False,1] and r==[True,2,3,'They are sending'],[a,r])
    g.wait_for_function("!Audio_.cur",timeout=20000); g.wait_for_timeout(200); check('2 then it is your turn',g.evaluate("qso.status")=='Your turn' and not g.evaluate("qso.sending"),g.evaluate("qso.status"))
    g=turn('ex'); g.evaluate("()=>{qso.buf='AGN K';over()}"); g.click('[data-act=qend]'); g.wait_for_timeout(1800); a=g.evaluate("sent.length"); g.click('[data-act=qstay]'); g.wait_for_timeout(1200); check('2 a reply waits behind "End this QSO?"',a==0 and g.evaluate("sent.length")==1,[a,g.evaluate("sent")])
    # ---- 3 Clear while sending
    g=dev(); g.evaluate("()=>{db.level.tx.koch=5;startLesson('tx','all');lesson.groups[0]=['K','M'];lesson.phase='answer';drawLesson();const s=n=>{for(let i=0;i<n;i++)keyLog.push({old:1})};s(3);keySink?.char?.('E','.')}") if False else g.evaluate("()=>{db.level.tx.koch=5;startLesson('tx','all');lesson.groups[0]=['K','M'];lesson.phase='answer';drawLesson();keyLog.push('old1','old2');txSink.char('E','.');keyLog.push('old3');txSink.element('-')}")
    g.click('[data-act=clear]'); r=g.evaluate("[lesson.live,lesson.typed.length,lesson.times.length,lesson.mark===keyLog.length,document.querySelector('.livecode').textContent.trim(),document.querySelector('.livecode').children.length]"); check('3 Clear empties the dits, dahs and timing',r==['',0,0,True,'',0],r)
    g.evaluate("()=>{keyLog.push('new1');txSink.char('T','-')}"); r=g.evaluate("lesson.times"); check('3 the timing is of what was sent after Clear',r==[['new1']],r)
    r=g.evaluate("()=>{keyLog.length=0;for(let i=0;i<199;i++)logKey('L',true);lesson.typed=[];lesson.pats=[];lesson.times=[];lesson.mark=keyLog.length;logKey('L',false);logKey('R',true,'mine');logKey('R',false);txSink.char('T','-');return [lesson.times[0]?.length,lesson.times[0]?.some(x=>x.note==='mine')]}"); check('3 the timing is there after a long session too',r==[3,True],r)
    # ---- 4 the countdown after a mistake, on an iPhone
    g=dev(**IP); g.evaluate("()=>{Object.assign(db.set,{cw:30,eff:30,missWait:2});db.level.rx.koch=2;startLesson('rx','all')}"); g.wait_for_function("lesson.phase==='answer'",timeout=15000); g.evaluate("()=>{const n=lesson.groups[0].length;for(let i=0;i<n;i++)type('_')}"); g.wait_for_timeout(300); a=g.evaluate("lesson.phase"); g.evaluate(HIDE,True); g.wait_for_timeout(800); g.evaluate(HIDE,False); g.wait_for_timeout(4500); r=g.evaluate("[lesson.phase,lesson.i,!!lost]"); check('4 the answer stays until the sound is back',a=='review' and r==['review',0,True],[a,r]); T4="document.querySelector('.copy,#stage').parentElement.innerText.includes('Tap the screen')"; a=g.evaluate(T4); g.mouse.click(500,400); g.wait_for_timeout(700); check('4 and the screen says to tap, until you do',a and not g.evaluate(T4)); g.wait_for_timeout(3800); check('4 then the lesson goes on',g.evaluate("lesson.i")==1,g.evaluate("[lesson.phase,lesson.i,!!lost]"))
    # ---- 5 plain English
    ev=g.evaluate; PL="t=>Core.plain(t)"
    for t,want,no in (('WX SUNNY 73 F','73 degrees F','regards'),('RIG HR K3 ES 73 W','73 watts','regards'),('UR 599 599 OR BKG 73','BKG number 73','regards'),('PWR 73 W ANT DIPOLE','73 watts','regards'),('TU 73 DE K7ABC E E','Best regards',None),('73','Best regards',None),('TU 73','Best regards',None),
        ('UR 599 599 DE DE','I am in DE (Delaware)','this is'),('5NN DE','DE (Delaware)','his is'),('SAM DE','DE (Delaware)','his is'),('1D DE','DE (Delaware)','his is'),('QTH DOVER DE <BT> HW CPY?','DE (Delaware)','his is'),('<BK> R R TU DE 73 DE K7ABC E E','DE (Delaware)',None),('<BK> R R TU DE 73 DE K7ABC E E','this is K7ABC',None),('UR 599 DE DE K7ABC','Delaware',None),('UR 599 DE DE K7ABC','this is K7ABC',None),
        ('CQ POTA DE K7ABC K','this is K7ABC','Delaware'),('CQ POTA DE','his is','Delaware'),('W9XYZ DE K7ABC UR 599','this is K7ABC','Delaware'),('W9XYZ DE','his is','Delaware'),('UR 599 599 AR AR','I am in AR (Arkansas)','nd of message'),('SAM AR','AR (Arkansas)','nd of message'),('W9XYZ DE K7ABC <AR>','End of message','Arkansas'),('W9XYZ DE K7ABC AR','End of message','Arkansas'),('UR 599 599 GA GA','GA (Georgia)','afternoon'),('UR 599 599 OR OR','I am in OR','Oregon')):
        r=ev(PL,t); check('5 '+t,want in r and not(no and no in r),r)
    r=ev("['UR 599 599 DE DE','WX SUNNY 73 F','SAM AR','UR 599 BKG 73','TU 73 DE K7ABC <AR>'].map(t=>Core.codesIn(t).map(c=>c[0]).filter(c=>['DE','73','AR'].includes(c)))"); check('5 the list of codes agrees',r[:4]==[[],[],[],[]] and sorted(r[4])==['73','AR','DE'],r)
    r=ev("Core.codesIn('BKG 73 W 5NN HW CPY?').map(c=>c[0])"); check('5 other codes are still found',all(x in r for x in ('BKG','W','5NN','HW?')),r)
    # every kind of contact, for operators and partners in states that are also codes
    r=ev("""()=>{const out=[];for(const type of Object.keys(Core.TYPES))for(const run of [true,false])for(const st of ['DE','AR','GA','OK','IN'])for(let n=0;n<40;n++){const e=new Core.Qso(type,run,{call:'W9XYZ',state:st,name:'SAM',qth:'DOVER',class:'1D',section:st,number:'1234',bkg:'73'});e.p.state=st;if(e.p.section)e.p.section=st;let t=e.start(),i=0;const said=[t];while(!e.done&&i++<14){const r=e.receive(e.suggest());if(r.say)said.push(r.say)}if(!e.done)out.push([type,run,st,'not finished']);const en=said.filter(Boolean).map(x=>Core.plain(x)).join(' ');if(st==='DE'&&/his is(?! [A-Z0-9\\/]*\\d)/.test(en)||st==='AR'&&/nd of message/.test(en))out.push([type,run,st,en])}return out.slice(0,6)}"""); check('5 whole contacts read right in DE, AR, GA, OK and IN',not r,r)
    # ---- 6 thanks for the report, also with FR
    X="""([say])=>{const e=new Core.Qso('pota',true,{call:'W9XYZ',state:'OR',name:'SAM'});e.phase='ex';e.last='OLD';return [e.receive(say).say,e.done]}"""
    for say in ('TNX FR RPT 73','TU FR RPT 73','TKS FR UR RPT 73','TNX FER RPT 73','TU FER RPT 73'): r=ev(X,[say]); check('6 thanks: '+say,r==['73 E E',True],r)
    for say in ('RPT','PSE RPT','AGN'): r=ev(X,[say]); check('6 a request: '+say,r[1] is False,r)
    # ---- 7 a contact without its end time
    LOG="""(e)=>{const d=JSON.parse(JSON.stringify(toDoc()));d.log=e;return [goodDoc(d),d.log]}"""
    r=ev(LOG,[{'id':'x','t':1700000000000,'k':'pota','c':'K7ABC','f':{},'s':'','n':0,'of':3,'me':'W1AW'},{'id':'y','t':9e15,'c':'K7ABD'},{'id':'z','t':1700000000000,'e':9e15,'c':'K7ABE'}]); check('7 it gets its start time, and an impossible date is dropped',r[0] and [e['id'] for e in r[1]]==['x','z'] and all(e.get('e')==1700000000000 for e in r[1]),r)
    r=ev("()=>{try{return Core.adif([{id:'x',t:1700000000000,k:'pota',c:'K7ABC',f:{},s:'',n:0,of:3,me:'W1AW'}],'1')}catch(e){return String(e)}}"); check('7 and one already in the log can be exported','K7ABC' in r and 'RangeError' not in r,r[:80])
    check('no page had an error',not errs,errs); b.close()
print(len(bad),'broken:',bad); sys.exit(bool(bad))
