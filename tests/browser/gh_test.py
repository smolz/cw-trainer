import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','@APP@'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--host-resolver-rules=MAP example.github.io 127.0.0.1:8123,MAP cw.example.net 127.0.0.1:8123']); errs=[]
    for host in ('example.github.io','cw.example.net'):
        g=b.new_context().new_page(); g.on('pageerror',lambda e:errs.append(str(e))); reqs=[]; g.on('request',lambda r:reqs.append(r.url) if '/sync' in r.url or '/ai' in r.url else None)
        g.goto(f'http://{host}/index.html'); g.evaluate("db.set.syncCode='abc';save();tab='set';render()")
        print(host,'ownServer',g.evaluate("ownServer()"),'| panel:',g.inner_text('#syncbox').replace('\n',' ')[:110])
        g.click('[data-act=syncnow]'); g.wait_for_timeout(800); print('   sync now ->',g.inner_text('#syncstat'),'| requests to /sync:',len(reqs))
    print('errors',errs); b.close()
srv.terminate()
