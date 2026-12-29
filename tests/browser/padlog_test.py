import subprocess,time,json,os,shutil,tempfile
from playwright.sync_api import sync_playwright
d=tempfile.mkdtemp(); app=d+'/app'; shutil.copytree('@APP@',app); os.makedirs(app+'/data',exist_ok=True); open(app+'/data/sync-code.txt','w').write('testcode-1234567890')
srv=subprocess.Popen(['python3',app+'/server.py','--port','8111'],cwd=app,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE); time.sleep(1.5)
SEQ="""async (steps)=>{const key=(t,s)=>document.dispatchEvent(new KeyboardEvent(t,{bubbles:true,cancelable:true,code:s==='L'?'ControlLeft':'ControlRight',key:'Control',location:s==='L'?1:2}));
 const t0=performance.now();for(const [t,a,s] of steps){while(performance.now()-t0<t)await new Promise(r=>setTimeout(r,2));key(a==='p'?'keydown':'keyup',s)}await new Promise(r=>setTimeout(r,1200));}"""
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); errs=[]; g=b.new_context(viewport={'width':1280,'height':752}).new_page(); g.on('pageerror',lambda e:errs.append(str(e)))
    g.goto('http://localhost:8111/'); g.evaluate("db.set.syncCode='testcode-1234567890';save()")
    g.evaluate("startLesson('tx','all');if(lesson.phase==='intro')nextGroup()"); g.evaluate(SEQ,[[0,'p','R'],[60,'r','R'],[300,'p','L'],[330,'r','L']]); g.evaluate("closeStage()")
    print('switch off, lines:',os.path.exists(app+'/data/paddle-log.jsonl'))
    g.evaluate("tab='help';render()"); 
    box=g.locator('[data-set=padLog]')
    if not box.count(): g.evaluate("helpAt='trouble';render()")
    g.evaluate("db.set.padLog=true;save()")
    g.evaluate("startLesson('tx','all');if(lesson.phase==='intro')nextGroup()"); g.evaluate(SEQ,[[0,'p','R'],[60,'r','R'],[300,'p','L'],[330,'r','L']]); g.evaluate("closeStage()")
    g.evaluate("tab='tx';render()"); g.click('[data-act=padtest]'); g.evaluate(SEQ,[[0,'p','L'],[40,'r','L']]); g.evaluate("closeStage()")
    time.sleep(.5); L=[json.loads(x) for x in open(app+'/data/paddle-log.jsonl')]
    print('switch on, lines:',len(L)); print(' ',L[0]); print('  key stays local:', 'padLog' not in __import__('re').findall(r"const SHARED = \[[^\]]*\]",open('@APP@/index.html').read())[0])
    g.evaluate("db.set.syncCode='wrong'"); g.evaluate("startLesson('tx','all');if(lesson.phase==='intro')nextGroup()"); g.evaluate(SEQ,[[0,'p','L'],[40,'r','L']]); time.sleep(.5)
    print('wrong code adds nothing:',len(open(app+'/data/paddle-log.jsonl').readlines())==len(L),'| not served:',g.evaluate("fetch('/data/paddle-log.jsonl').then(r=>r.status)"))
    print('errors',errs); b.close()
srv.terminate(); shutil.rmtree(d)
