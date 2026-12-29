import subprocess,shutil,json,urllib.request,urllib.error,os,time
from playwright.sync_api import sync_playwright
import cv2,numpy as np
R='@TMP@/cwpair'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R); shutil.rmtree(R+'/data',ignore_errors=True)
def start():
    s=subprocess.Popen(['python3',R+'/server.py','--port','8099'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); print('server says:',s.stdout.readline().strip()[:150].replace(open(R+'/data/sync-code.txt').read().strip() if os.path.exists(R+'/data/sync-code.txt') else '~~','[code]')); return s
def post(b,h={}):
    q=urllib.request.Request('http://localhost:8099/pair',data=json.dumps(b).encode() if not isinstance(b,bytes) else b,headers={'Content-Type':'application/json',**h})
    try: 
        with urllib.request.urlopen(q) as r: return r.status,json.load(r)
    except urllib.error.HTTPError as e: return e.code,json.loads(e.read())
srv=start(); U='http://localhost:8099/'
try:
    print('before setup: empty bearer on /sync ->',end=' ')
    try: urllib.request.urlopen(urllib.request.Request(U+'sync',headers={'Authorization':'Bearer '}))
    except urllib.error.HTTPError as e: print(e.code)
    print('setup from another website:',post({'do':'setup'},{'Origin':'https://evil.example'})); print('setup with no origin:',post({'do':'setup'})[0]); print('join before setup:',post({'do':'join','pin':'000000'})[0],'| add without a code:',post({'do':'add'})[0],'| rubbish:',post(b'[1]')[0],post(b'x')[0],post({'do':'zzz'})[0])
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]
        IP="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"
        def dev(**k): 
            c=b.new_context(**{'viewport':{'width':393,'height':852},'color_scheme':'dark',**k}); g=c.new_page(); g.on('pageerror',lambda e:errs.append(str(e))); return g
        box=lambda g:g.inner_text('#syncbox').replace('\n',' ')
        A=dev(); A.goto(U); A.evaluate("Core.record(db.stats.rx,'K',true,'K',db.dev,stamp(),500);save()"); A.click('nav [data-v=set]'); A.wait_for_selector('[data-act=pairsetup]'); print('A first:',box(A)[:140]); A.locator('#synch').scroll_into_view_if_needed(); A.screenshot(path='@TMP@/P-new.png')
        A.click('[data-act=pairsetup]'); A.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); print('A after:',box(A)[:60],'| code saved',A.evaluate("db.set.syncCode.length"),oct(os.stat(R+'/data/sync-code.txt').st_mode)[-3:]); print('second setup:',post({'do':'setup'},{'Origin':'http://localhost:8099'}))
        A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); pin=A.inner_text('.pin'); A.evaluate("$('#synch').scrollIntoView()"); A.wait_for_timeout(1200); A.screenshot(path='@TMP@/P-add.png'); print('left',A.inner_text('#pairleft'))
        png=A.locator('.qr').screenshot(); im=cv2.imdecode(np.frombuffer(png,np.uint8),0); im=cv2.resize(im,None,fx=3,fy=3); url=cv2.QRCodeDetector().detectAndDecode(im)[0]; print('QR on screen reads:',url.replace(pin.replace(' ',''),'<number>'),'| matches',url.endswith(pin.replace(' ','')))
        # B types the number, first wrongly
        B=dev(); B.goto(U); B.evaluate("Core.record(db.stats.rx,'M',true,'M',db.dev,stamp(),500);save()"); B.click('nav [data-v=set]'); B.wait_for_selector('#pairpin'); B.evaluate("$('#synch').scrollIntoView()"); B.screenshot(path='@TMP@/P-join.png'); wrong='111111' if pin!='111 111' else '222222'
        B.fill('#pairpin','12'); B.keyboard.press('Enter'); print('B short:',B.inner_text('#syncbox [role=status]')); B.fill('#pairpin',wrong); B.keyboard.press('Enter'); B.wait_for_function("/not the number/.test($('#syncbox').innerText)"); print('B wrong:',B.inner_text('#syncbox [role=status]'))
        B.fill('#pairpin',pin); B.click('#pairform button'); B.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); print('B:',box(B)[:50],'| both results',B.evaluate("Object.keys(db.stats.rx).join('')")); A.wait_for_function("/Done/.test($('#syncbox').innerText)",timeout=9000); print('A sees:',A.inner_text('#syncbox p[role=status]'))
        print('number again:',post({'do':'join','pin':pin})[0])
        # C scans the QR on an iPhone in Safari
        A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); pin=A.inner_text('.pin').replace(' ',''); C=dev(user_agent=IP); C.goto(U+'#pair='+pin); C.wait_for_selector('#pairpin'); C.wait_for_timeout(200); print('C iPhone scan:',box(C)[:190].replace(pin[:3]+' '+pin[3:],'<number>'),'| hash cleared',C.evaluate("location.hash===''"),'| not connected yet',C.evaluate("!db.set.syncCode")); C.screenshot(path='@TMP@/P-iphone.png')
        C.click('#pairform button'); C.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); print('C connected')
        # D already syncs and scans
        B.goto(U+'#pair=123456'); B.wait_for_timeout(300); print('B scans again:',B.inner_text('#syncbox p[role=status]'))
        # five wrong tries cancel it
        A.wait_for_function("/Done/.test($('#syncbox').innerText)",timeout=9000); A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); pin=A.inner_text('.pin').replace(' ',''); w='%06d'%((int(pin)+1)%1000000); print('guesses:',[post({'do':'join','pin':w})[0] for _ in range(5)],'then the right one:',post({'do':'join','pin':pin})[0]); A.wait_for_function("/cancelled/.test($('#syncbox').innerText)",timeout=9000); print('A told:',A.inner_text('#syncbox p[role=status]'))
        # restart keeps the code; a deleted code lets you start again
        srv.terminate(); srv.wait(); srv=start(); A.evaluate("sync()"); A.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); print('after a restart A still syncs')
        srv.terminate(); srv.wait(); os.remove(R+'/data/sync-code.txt'); srv=start(); A.evaluate("sync()"); A.wait_for_selector('[data-act=pairanew]'); print('code deleted:',box(A)[:90]); A.click('[data-act=pairanew]'); A.wait_for_selector('[data-act=pairsetup]'); A.click('[data-act=pairsetup]'); A.wait_for_function("/Synced at/.test($('#syncbox').innerText)"); print('A set up again, results kept',A.evaluate("Object.keys(db.stats.rx).join('')"))
        srv.terminate(); srv.wait(); E=dev(service_workers='block'); 
        # by hand, server without pairing, file and GitHub copies
        open(R+'/server.py','w').write(open('@APP@/server.py').read().replace('self.route() == "/pair"','False')); srv=start(); E.goto(U); E.click('nav [data-v=set]'); E.wait_for_selector('.byhand[open]'); print('older server:',box(E)[:110]); E.fill('#s-syncCode',open(R+'/data/sync-code.txt').read().strip()); E.click('[data-act=usecode]'); E.wait_for_function("/This device syncs/.test($('#syncbox').innerText)"); print('code by hand:',box(E)[:45])
        F=dev(); F.goto('file://@APP@/index.html'); F.evaluate("tab='set';render()"); F.wait_for_selector('[data-act=pairagain]'); print('file copy:',box(F)[:100]); srv.terminate(); srv.wait(); shutil.copy('@APP@/server.py',R+'/server.py'); srv=start(); F.fill('#s-syncUrl',U); F.click('[data-act=pairagain]'); F.wait_for_selector('#pairpin'); print('file copy, address given: asks for a number')
        for w in (320,1280): A.goto(U); A.set_viewport_size({'width':w,'height':700}); A.click('nav [data-v=set]'); A.click('[data-act=pairadd]'); A.wait_for_selector('.pin'); print(w,'overflow',A.evaluate("document.documentElement.scrollWidth-innerWidth")); A.evaluate("$('#synch').scrollIntoView()"); A.screenshot(path=f'@TMP@/P-{w}.png'); A.evaluate("ACT.pairstop()")
        print('errors',errs); b.close()
finally: srv.terminate()
