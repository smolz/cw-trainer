# An open app offers a new version once it has been downloaded, and Reload switches to it
import os,re,shutil,subprocess
from playwright.sync_api import sync_playwright
R='@TMP@/upd'; shutil.rmtree(R,ignore_errors=True); shutil.copytree('@APP@',R); os.makedirs(R+'/data',exist_ok=True)
def put(v): s=open('@APP@/index.html',encoding='utf-8').read(); open(R+'/index.html','w',encoding='utf-8').write(re.sub(r"const APP_VERSION = '[^']+'",f"const APP_VERSION = '{v}'",s,count=1))
put('9.0.0'); srv=subprocess.Popen(['python3',R+'/server.py','--port','8098'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); srv.stdout.readline(); U='http://localhost:8098/'
try:
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome',args=['--autoplay-policy=no-user-gesture-required']); errs=[]; g=b.new_context(viewport={'width':393,'height':852},color_scheme='dark').new_page(); g.on('pageerror',lambda e:errs.append(str(e))); ver=lambda:g.evaluate('APP_VERSION')
        g.goto(U); g.wait_for_function("navigator.serviceWorker.controller",timeout=15000); g.wait_for_timeout(800); g.reload(); g.wait_for_timeout(2500); assert ver()=='9.0.0' and not g.locator('#update').count(); print('no new version: nothing shown')
        put('9.0.1'); g.reload(); g.wait_for_selector('#update',timeout=12000); assert ver()=='9.0.0'; print('new version:',g.inner_text('#update').replace('\n',' ')); g.screenshot(path='@TMP@/update.png')
        g.evaluate("startLesson('rx','all')"); assert not g.is_visible('#update'); g.evaluate("closeStage()"); assert g.is_visible('#update'); print('hidden during a lesson')
        g.evaluate("db.set.cw=23"); g.click('[data-act=update]'); g.wait_for_function("typeof APP_VERSION!=='undefined'&&APP_VERSION==='9.0.1'",timeout=12000); g.wait_for_timeout(1200); assert not g.locator('#update').count() and g.evaluate('db.set.cw')==23; print('Reload: now',ver(),'and settings kept')
        put('9.0.2'); g.evaluate("fetch('./').then(()=>0)"); g.wait_for_selector('#update',timeout=12000); g.click('[data-act=later]'); assert not g.locator('#update').count(); print('found while open; Later hides it')
        srv.terminate(); srv.wait(); g.reload(); g.wait_for_timeout(500); assert ver()=='9.0.2'; print('offline: opens the downloaded version',ver())
        print('errors',errs); b.close()
finally: srv.terminate()
