# 1.4.1: fixes from a review of 1.4.0
import os,shutil,subprocess
from playwright.sync_api import sync_playwright
bad=[]
def check(n,ok,x=''): print('pass  ' if ok else 'BROKEN',n,'' if ok else x); ok or bad.append(n)
R='@TMP@/v141'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R,ignore=shutil.ignore_patterns('.git','tests','docs')); os.makedirs(R+'/data',exist_ok=True)
srv=subprocess.Popen(['python3',R+'/server.py','--port','8097'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline(); U='http://localhost:8097/'
# speech as on an iPhone: nothing is said, and nothing is reported, unless it was first used in a tap
FAKE="""window.says=[];let tapped=false;addEventListener('click',()=>{window.inTap=true;setTimeout(()=>window.inTap=false)},true);
window.SpeechSynthesisUtterance=class{constructor(t){this.text=t;this.volume=1}};Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{speak(u){if(window.inTap)tapped=true;if(!tapped){(window.lost_||=[]).push(u.text);return}says.push([performance.now(),u.volume,u.text]);setTimeout(()=>u.onend?.(),60)},cancel(){},getVoices:()=>[]}});"""
try:
  with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
    def dev(): g=b.new_context(viewport={'width':1100,'height':830},service_workers='block').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); g.add_init_script(FAKE); g.goto(U); g.evaluate("Object.assign(db.set,{vol:0,cw:40,eff:40,groups:6,missWait:0,textRandom:false,call:'W9XYZ',name:'SAM',state:'OR'})"); return g
    HANDS="()=>{Object.assign(db.set,{textHead:true,headAuto:1,headAfter:1,headSpeak:true,customText:'CQ POTA DE W9XYZ\\nTNX',textLines:true});ownOpen=true;tab='rx';render()}"
    # ---- 1: the device's voice
    g=dev(); g.evaluate("Rec.load('emma').then(()=>1)"); check('the recorded voice is there',g.evaluate("Rec.state.emma")=='ready'); g.evaluate(HANDS); g.click('#ownstart'); g.wait_for_function("says.some(x=>x[1]>0)||window.lost_",timeout=20000)
    r=g.evaluate("[says,window.lost_]"); check('a line that was never recorded is said by the device',not r[1] and [x[2] for x in r[0] if x[1]>0]==['Calling any station POTA, this is W9XYZ'],r); g.wait_for_function("lesson.phase==='end'",timeout=20000); check('and a recorded line by the recorded voice',len([x for x in g.evaluate("says") if x[1]>0])==1,g.evaluate("says"))
    g=dev(); g.evaluate("Rec.load('emma').then(()=>1)"); g.evaluate(HANDS); g.evaluate("()=>{db.set.customText='TNX\\nTU';render()}"); g.click('#ownstart'); g.wait_for_function("lesson.phase==='end'",timeout=30000); check('all recorded: the device voice is not used at all',g.evaluate("says.length")==0,g.evaluate("says"))
    g=dev(); held=[]; g.route('**/voice-emma.bin',lambda r:held.append(r)); g.evaluate(HANDS); g.click('#ownstart'); g.wait_for_function("lesson.phase==='review'",timeout=20000); t=g.evaluate("performance.now()"); g.wait_for_function("says.some(x=>x[1]>0)",timeout=20000); d=g.evaluate("says.find(x=>x[1]>0)[0]")-t; check('no wait for a voice that is still downloading',d<1000,d); [x.abort() for x in held]
    # ---- 2: letters, not prosigns
    g=dev(); g.evaluate("()=>{db.set.customText='AR SK <AR> KN <KN>';db.set.textLines=false;startText('rx')}"); check('AR and SK as words are letters, and KN can be typed',g.evaluate("JSON.stringify(lesson.groups)")=='[["A","R"],["S","K"],["AR"],["K","N"],["K","N"]]',g.evaluate("JSON.stringify(lesson.groups)"))
    for i in range(5): g.wait_for_function(f"lesson.i==={i}&&lesson.phase==='answer'",timeout=20000); g.evaluate("()=>{for(const c of lesson.groups[lesson.i])type(c)}")
    g.wait_for_function("lesson.phase==='end'",timeout=9000); check('all of it right',g.evaluate("[lesson.right,lesson.total].join()")=='9,9'); g.evaluate("()=>{db.set.wordLearned=false;db.set.wordKind='abbr';db.set.groups=60;startLesson('rx','words')}"); check('the abbreviations still have their prosigns',g.evaluate("lesson.groups.some(x=>x.length===1&&Core.PROSIGNS.includes(x[0]))"))
    g.evaluate("()=>{closeStage();db.set.customText='CQ';db.set.textLines=true;db.set.textRandom=true;ownOpen=true;render()}"); check('1 phrase',g.inner_text('#owncount')=='1 phrase'); g.evaluate("()=>{db.set.textLines=false;drawOwn()}"); check('1 word',g.inner_text('#owncount')=='1 word'); g.evaluate("()=>{db.set.customText='CQ DE';drawOwn()}"); check('2 words',g.inner_text('#owncount')=='2 words')
    # ---- 3: practice time
    g=dev(); r=g.evaluate("""()=>{const real=performance.now.bind(performance);let t=real()+1e6;performance.now=()=>t;startLesson('rx','new');Practice.last=Practice.act=t;const was=(db.practice[dayOf()]?.[db.dev]||[0])[0];
      for(let i=1;i<=120;i++){t+=500;if(i%25===1){Audio_.play([['E']],Core.timing(40,40));Audio_.stop()}t+=500;Practice.tick()}const n=db.practice[dayOf()][db.dev][0]-was;performance.now=real;Practice.last=Practice.act=real();closeStage();return n}"""); check('short sounds between two ticks keep the time running',118<=r<=121,r)
    # ---- 4: play again in hands-free review
    g=dev(); g.evaluate("()=>{Object.assign(db.set,{callHead:true,headAuto:1,headAfter:3.5,headSpeak:false,groups:3});startLesson('rx','calls')}"); g.wait_for_function("lesson.phase==='review'",timeout=20000); g.evaluate("ACT.replay()"); g.wait_for_function("!!Audio_.cur"); g.wait_for_function("!Audio_.cur",timeout=9000); t=g.evaluate("performance.now()"); g.wait_for_function("lesson.phase!=='review'",timeout=9000); d=g.evaluate("performance.now()")-t; check('Play again keeps Time to check',3300<d<4100,d)
    g.wait_for_function("lesson.i===1&&lesson.phase==='review'",timeout=20000); g.evaluate("ACT.replay()"); g.wait_for_function("!!Audio_.cur"); g.evaluate("()=>{soundLost()}"); g.wait_for_timeout(5000); check('cut off: it waits',g.evaluate("lesson.i===1&&lesson.phase==='review'&&!Audio_.cur")); g.keyboard.press('a'); g.wait_for_function("!!Audio_.cur",timeout=5000); check('and plays again once the sound is back',g.evaluate("lesson.i")==1); g.wait_for_function("lesson.i===2",timeout=15000); check('then goes on',True)
    # ---- 5: the rhythm
    g=dev(); g.evaluate("()=>{qsoSetup={type:'pota',youRun:true};ACT.qstart();qso.elms=[1,2,3];qso.sep='ch'}"); g.evaluate("ACT.mwpm({v:'1'})"); check('My speed in a QSO: the rhythm starts again',g.evaluate("qso.elms.length")==0); g.evaluate("()=>{qso.elms=[1];db.set.sendWpm=40;ACT.mwpm({v:'1'})}"); check('no change at the limit: it is kept',g.evaluate("qso.elms.length")==1)
    g.evaluate("()=>{qso.lastSay='CQ';qso.busy=false;qso.sep='ch';qso.buf='AB';ACT.qagn()}"); check('AGN: the pause after it is not a gap',g.evaluate("qso.sep")=='new'); g.evaluate("()=>{closeStage();ACT.padtest();test.elms=[1,2];ACT.testwpm({v:'-1'})}"); check('the paddle test too',g.evaluate("test.elms.length")==0); g.evaluate("()=>{closeStage();startLesson('tx','new')}"); g.evaluate("()=>{lesson.sep='ch';ACT.clear()}"); check('Clear: the pause after it is not a gap',g.evaluate("lesson.sep")=='new')
    check('no page had an error',not errs,errs); print(len(bad),'broken:',bad); b.close()
finally: srv.terminate()
