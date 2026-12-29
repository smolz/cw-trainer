import json,shutil,subprocess,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from playwright.sync_api import sync_playwright
class P(BaseHTTPRequestHandler):
    mode='ok'; seen=[]
    def log_message(s,*a): pass
    def do_POST(s):
        b=json.loads(s.rfile.read(int(s.headers['Content-Length']))); P.seen.append((s.headers['Authorization'],b))
        if P.mode in(429,503,403): s.send_response(P.mode); s.end_headers(); s.wfile.write(b'{"error":"secret SEKRET"}'); return
        s.send_response(200); s.end_headers()
        if P.mode=='filter': s.wfile.write(b'{"choices":[{"finish_reason":"content_filter: PROHIBITED_CONTENT","index":0}]}'); return
        s.wfile.write(json.dumps({'choices':[{'message':{'content':P.mode if P.mode!='ok' else 'QSL'}}]}).encode())
threading.Thread(target=HTTPServer(('127.0.0.1',9922),P).serve_forever,daemon=True).start()
shutil.rmtree('@TMP@/cwrun',ignore_errors=True); shutil.copytree('@APP@','@TMP@/cwrun'); __import__('os').makedirs('@TMP@/cwrun/data',exist_ok=True); open('@TMP@/cwrun/data/sync-code.txt','w').write('test-code-1234567')
srv=subprocess.Popen(['python3','@TMP@/cwrun/server.py'],stdout=subprocess.PIPE,stderr=open('@TMP@/srv.log','w'),text=True); srv.stdout.readline(); code='test-code-1234567'
D='@TMP@/cwrun/data/'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_page(viewport={'width':390,'height':844}); errs=[]; g.on('pageerror',lambda e:errs.append(str(e))); g.goto('http://localhost:8075/')
    g.evaluate("c=>{db.set={...db.set,cw:40,eff:40,ai:true,syncCode:c,aiUrl:'http://localhost:11434/v1'};save()}",code); g.reload(); print('old default cleared:',repr(g.evaluate("db.set.aiUrl")))
    g.click('nav [data-v=set]'); t=lambda:(g.click('[data-act=aitest]'),g.wait_for_function("!$('#aistat').textContent.startsWith('Trying')"),g.inner_text('#aistat'))[2]
    print('no key  :',t()); open(D+'ai-key.txt','w').write('SEKRET\n'); open(D+'ai.json','w').write('{"url":"http://127.0.0.1:9922/v1","model":"m"}')
    print('working :',t(),'| key sent upstream:',P.seen[-1][0]=='Bearer SEKRET')
    for m in (429,503,403,'filter'): P.mode=m; print(m,':',t())
    g.evaluate("db.set.syncCode='x'"); print('bad code:',t()); g.evaluate("c=>{db.set.syncCode=c}",code)
    def qso(kind,run,steps):
        g.evaluate("([k,r])=>{closeStage();tab='qso';qsoSetup={type:k,youRun:r};render();ACT.qstart()}",[kind,run])
        for mode,send in steps:
            if send is None: continue
            g.wait_for_function("qso.status==='Your turn'||qso.status.startsWith('Call CQ')||qso.status.startsWith('QSO fin')",timeout=60000); P.mode=mode; g.fill('#qtype',send.replace('{c}',g.evaluate("qso.e.p.call"))); g.keyboard.press('Enter'); g.wait_for_timeout(900)
        g.wait_for_function("qso.status==='Your turn'||qso.status.startsWith('QSO fin')",timeout=60000)
        print('---',kind,run,'|',g.evaluate("qso.status"),'| note:',g.evaluate("qso.aiNote"),'| swaps',g.evaluate("qso.swaps||0")); print('   '+'\n   '.join(g.evaluate("qso.air.map(x=>x.who+': '+x.t)")))
    P.mode='CQ CQ TEST'; qso('pota',False,[('W9XYZ UR 339 339 TX <BK>','W9XYZ'),(429,'R UR 5NN 5NN OR BK'),('ok','73 E E')])
    print('5NN sent upstream as 599:',any('599 599' in m['content'] and m['role']=='user' for m in P.seen[-1][1]['messages']),'| relayed prompt has no log leak:', 'SEKRET' not in json.dumps(P.seen[-1][1]))
    P.mode='CQ CQ DE'; qso('rag',False,[('R FB','W9XYZ'),('NICE QTH HW LONG U BEEN HAM?','R UR 579 NAME SAM QTH SALEM'),('I LIKE POTA. WHAT ANT?','47 YRS'),('FB HW WX?','EFHW'),('73 E E','TNX 73 SK')])
    g.evaluate("closeStage();tab='set';render()"); g.locator('text=AI practice partner').scroll_into_view_if_needed(); g.evaluate("scrollBy(0,500)"); g.screenshot(path='@TMP@/aiset.png'); print('errors',errs); b.close()
srv.kill(); print('key in server log:','SEKRET' in open('@TMP@/srv.log').read())
