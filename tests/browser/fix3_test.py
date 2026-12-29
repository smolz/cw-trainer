import json,shutil,subprocess,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from playwright.sync_api import sync_playwright
class P(BaseHTTPRequestHandler):
    reply='x'; n=0
    def log_message(s,*a): pass
    def do_POST(s): s.rfile.read(int(s.headers['Content-Length'])); P.n+=1; s.send_response(200); s.end_headers(); s.wfile.write(json.dumps({'choices':[{'message':{'content':P.reply}}]}).encode())
threading.Thread(target=HTTPServer(('127.0.0.1',9922),P).serve_forever,daemon=True).start()
shutil.rmtree('@TMP@/cwrun',ignore_errors=True); shutil.copytree('@APP@','@TMP@/cwrun'); __import__('os').makedirs('@TMP@/cwrun/data',exist_ok=True); open('@TMP@/cwrun/data/sync-code.txt','w').write('test-code-1234567')
srv=subprocess.Popen(['python3','@TMP@/cwrun/server.py'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline(); code='test-code-1234567'
open('@TMP@/cwrun/data/ai-key.txt','w').write('k'); open('@TMP@/cwrun/data/ai.json','w').write('{"url":"http://127.0.0.1:9922/v1","model":"m"}')
IPAD='Mozilla/5.0 (iPad; CPU OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); g=b.new_context(viewport={'width':1180,'height':820},has_touch=True,is_mobile=True,user_agent=IPAD).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e))); g.goto('http://localhost:8075/')
    g.evaluate("c=>{db.set={...db.set,cw:40,eff:40,ai:true,syncCode:c};save();tab='qso';qsoSetup={type:'bkg',youRun:false};render()}",code)
    P.reply='CQ BKG CQ'; g.click('[data-act=qstart]'); g.click('[data-act=qtip]'); g.click('[data-act=qshow]')
    H=lambda:g.inner_text('#qhint'); W=lambda:g.wait_for_function("qso.status==='Your turn'||qso.e.done",timeout=60000); last=lambda:g.evaluate("qso.air.filter(x=>x.who==='them').pop().t")
    def say(t,rep): P.reply=rep; k=P.n; g.fill('#qtype',t); g.keyboard.press('Enter'); g.wait_for_timeout(900); W(); print('   you:',t.ljust(26),'them:',last().ljust(34),'hint:',H(),'| AI used' if P.n>k else '| built-in')
    W(); print('hint at start:',H())
    say('Q K I K3 2 U QK','W9XYZ GA UR 579 BKG 818'); say('C KHIE 2 VU C','WRONG'); say('W9XYZ','W9XYZ GA UR '+g.evaluate("qso.e.p.rst")+' TN BKG 818 BK'); say('R R','x'); say('UR 599 599 OR','x'); say('EN EN UR 599 599 OR','BK EN EN TU 73'); say('73 E E','E E')
    # End asks first
    g.click('#stagein [data-act=qstart]'); W(); g.click('[data-act=qend]'); print('nothing sent yet: closes at once',g.evaluate("stage.hidden")); g.click('[data-act=qstart]'); W(); say('W9XYZ','W9XYZ UR '+g.evaluate("qso.e.p.rst")+' BK')
    e=g.locator('[data-act=qend]').bounding_box(); g.touchscreen.tap(e['x']+20,e['y']+20); g.wait_for_timeout(100); g.touchscreen.tap(e['x']+20,e['y']+20); g.wait_for_timeout(100); print('double tap on End leaves QSO open:',g.evaluate("!stage.hidden")); g.screenshot(path='@TMP@/end2.png'); k=g.locator('[data-act=qstay]').bounding_box(); print('End was at x',round(e['x']),'y',round(e['y']),'| Keep going at x',round(k['x']),'y',round(k['y']))
    g.click('[data-act=qstay]'); print('kept:',g.evaluate("!stage.hidden&&!qso.ending"))
    # background and back
    vis="h=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>h});document.dispatchEvent(new Event('visibilitychange'))}"
    g.evaluate("db.set.cw=20;db.set.eff=15"); P.reply='E E'; g.evaluate("db.set.ai=false"); g.evaluate("ACT.qstart()"); g.wait_for_timeout(700); g.evaluate("window.old=Audio_.ctx"); g.evaluate(vis,True); g.evaluate(vis,False); g.wait_for_timeout(100); print('back:',g.inner_text('#qstat'),'| old sound stopped',g.evaluate("Audio_.cur===null"))
    g.touchscreen.tap(60,790); g.wait_for_timeout(500); print('after a tap:',g.inner_text('#qstat'),'| new audio',g.evaluate("Audio_.ctx!==old&&Audio_.ctx.state"),'| playing',g.evaluate("!!Audio_.cur"),'| lines',g.evaluate("qso.air.length"))
    g.wait_for_function("qso.status==='Your turn'",timeout=60000); g.evaluate(vis,True); g.evaluate(vis,False); pd=g.locator('.pad').first.bounding_box(); g.touchscreen.tap(pd['x']+30,pd['y']+30); g.wait_for_timeout(300); print('first tap is a paddle:',g.inner_text('#qstat'),'| keyed',g.evaluate("keyer.pattern||qso.buf"),'| audio',g.evaluate("Audio_.ctx.state"))
    g.evaluate("closeStage()"); g.evaluate("startLesson('rx','all')"); g.wait_for_timeout(300); g.evaluate("lesson&&lesson.phase==='intro'&&nextGroup()"); g.wait_for_timeout(420); g.evaluate(vis,True); g.evaluate(vis,False); print('lesson:',g.inner_text('.copy [role=status]')); g.touchscreen.tap(60,300); g.wait_for_timeout(2500); print('lesson after a tap:',g.inner_text('.copy [role=status]'))
    print('errors',errs); b.close()
srv.kill()
